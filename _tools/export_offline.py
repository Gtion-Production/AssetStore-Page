"""Export a product's docs as an offline copy for its Unity package.

    python _tools/export_offline.py neuralnet-pro "D:/Work/Gtion/ProjectSekai/Assets/Lib/Gtion/NeuralNetPro/Documentation/Website"

The copy opens from disk (double-click index.html). Every relative link is resolved against the site:
pages inside products/<product>/docs/ stay relative, files under assets/ are copied next to the pages,
and everything else (home page, product page, other products) becomes an absolute https://gtion.net/ link.
The destination folder is replaced; Unity .meta files inside it are kept for files that still exist.
"""
import os, posixpath, re, shutil, sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ONLINE = "https://gtion.net/"
ATTR = re.compile(r'(\b(?:href|src)=")([^"]*)(")')


def main(product, dest):
    docs = f"products/{product}/docs"
    src_root = os.path.join(SITE, docs)
    if not os.path.isdir(src_root):
        sys.exit(f"no docs at {src_root}")
    dest = os.path.abspath(dest)
    if os.path.isdir(dest):  # clear old files but keep .meta (GUIDs), pruned below
        for d, _, fs in os.walk(dest):
            for f in fs:
                if not f.endswith(".meta"):
                    os.remove(os.path.join(d, f))
    assets, pages, others = set(), 0, 0

    def fix(site_dir, url):
        if not url or url.startswith(("#", "http:", "https:", "mailto:", "data:", "//")):
            return url
        path, frag = (url.split("#", 1) + [""])[:2]
        target = posixpath.normpath(posixpath.join(site_dir, path)) if path else None
        if target is None:
            return url
        tail = ("#" + frag) if frag else ""
        local_dir = posixpath.relpath(site_dir, docs)  # page folder inside the copy
        if target == docs or target.startswith(docs + "/"):
            return posixpath.relpath(posixpath.relpath(target, docs), local_dir) + tail if path else url
        if target.startswith("assets/"):
            assets.add(target)
            return posixpath.relpath(target, local_dir) + tail
        return ONLINE + target + tail

    for d, _, fs in os.walk(src_root):
        rel = os.path.relpath(d, src_root).replace("\\", "/")
        site_dir = docs if rel == "." else f"{docs}/{rel}"
        out_dir = os.path.join(dest, rel)
        os.makedirs(out_dir, exist_ok=True)
        for f in fs:
            s, o = os.path.join(d, f), os.path.join(out_dir, f)
            if f.endswith(".html"):
                html = open(s, encoding="utf-8").read()
                html = ATTR.sub(lambda m: m.group(1) + fix(site_dir, m.group(2)) + m.group(3), html)
                open(o, "w", encoding="utf-8", newline="\n").write(html)
                pages += 1
            else:
                shutil.copyfile(s, o)
                others += 1
    for a in sorted(assets):
        o = os.path.join(dest, *a.split("/"))
        os.makedirs(os.path.dirname(o), exist_ok=True)
        shutil.copyfile(os.path.join(SITE, *a.split("/")), o)
    # drop .meta files and folders whose asset is gone
    for d, ds, fs in os.walk(dest, topdown=False):
        for f in fs:
            if f.endswith(".meta") and not os.path.exists(os.path.join(d, f[:-5])):
                os.remove(os.path.join(d, f))
        if not os.listdir(d) and d != dest:
            os.rmdir(d)
    print(f"{pages} pages, {others} images/files, {len(assets)} shared assets -> {dest}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
