"""Replace <!-- SHOT: ... --> placeholders with images from _tools/shots.json.
Usage: python _tools/apply_shots.py   (then python _tools/nnp_docs.py build)
Entries: {"page.html": {"file.png": {"src": "img/file.png", "alt": "...", "max": 620} | "DROP"}}
Unlisted placeholders are reported and left in place.
"""
import html, json, os, re, sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(SITE, "products", "neuralnet-pro", "docs")
shots = json.load(open(os.path.join(SITE, "_tools", "shots.json"), encoding="utf-8"))
RE = re.compile(r"[ \t]*<!-- SHOT:\s*([^|]+?)\s*\|.*?(?:\|\s*(\d+)\s*)?-->[ \t]*\n?")

placed = dropped = left = 0
missing_files = []
for dp, _, fs in os.walk(DOCS):
    for fn in fs:
        if not fn.endswith(".html"): continue
        f = os.path.join(dp, fn); page = os.path.relpath(f, DOCS).replace("\\", "/")
        s = open(f, encoding="utf-8").read()
        if "<!-- SHOT:" not in s: continue
        entries = shots.get(page, {})
        def sub(m):
            global placed, dropped, left
            name = m.group(1).strip(); e = entries.get(name)
            if e is None:
                left += 1; print("LEFT", page, name); return m.group(0)
            if e == "DROP":
                dropped += 1; return ""
            src = e["src"]; mx = int(e.get("max") or m.group(2) or 620)
            if not os.path.exists(os.path.normpath(os.path.join(dp, src))):
                missing_files.append(f"{page}: {src}")
                left += 1; return m.group(0)
            placed += 1
            return (f'<img src="{src}" alt="{html.escape(e["alt"], quote=True)}" '
                    f'style="cursor:zoom-in;display:block;width:100%;max-width:{mx}px;height:auto;border-radius:4px;margin:10px 0 0">\n')
        s2 = RE.sub(sub, s)
        if s2 != s: open(f, "w", encoding="utf-8", newline="\n").write(s2)
print(f"placed {placed}, dropped {dropped}, left {left}")
for m in missing_files: print("MISSING FILE", m)
sys.exit(1 if missing_files else 0)
