"""NeuralNet Pro docs: page skeleton, sidebar / crumbs / pager rewrite, link check.

Usage (from the site root):
  python _tools/nnp_docs.py build [prefix ...]  # only pages whose docs path starts with a prefix; none = all. Create missing pages, rewrite chrome of every page (body kept)
  python _tools/nnp_docs.py check   # link + anchor check, h1 vs nav title, TODO count
Only the text between <article class="doc-body"> and <div class="pager"> belongs to the writer.
Folder names starting with "_" are skipped by GitHub Pages (Jekyll), so this script is not served.
"""
import html, os, re, sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(SITE, "products", "neuralnet-pro", "docs")
EXP = "Experimental"

# (path relative to docs/, nav title, children, badge)
def P(path, title, *children, badge=None):
    return (path, title, list(children), badge)

NAV = [
    P("index.html", "Overview"),
    P("getting-started/index.html", "Getting Started",
      P("getting-started/installation.html", "Installation"),
      P("getting-started/quick-start.html", "Quick Start"),
      P("getting-started/core-concepts.html", "Core Concepts"),
      P("getting-started/glossary.html", "Glossary")),
    P("benchmark/index.html", "Benchmark",
      P("benchmark/execution-modes.html", "Execution Modes"),
      P("benchmark/inference.html", "Inference Speed"),
      P("benchmark/training.html", "Training Speed"),
      P("benchmark/compare.html", "Compare")),
    P("components/index.html", "Unity Components",
      P("components/neural-brain.html", "NeuralBrain Inspector"),
      P("components/brain-as-function.html", "NeuralBrain as Function"),
      P("components/neural-brain-component.html", "NeuralBrain in Code"),
      P("components/agent.html", "Agent"),
      P("components/agent-sl.html", "AgentSL"),
      P("components/agent-rl.html", "AgentRL")),
    P("neural-network/index.html", "Neural Network",
      P("neural-network/learning/index.html", "Learning",
        P("neural-network/learning/supervised/index.html", "Supervised Learning",
          P("neural-network/learning/supervised/imitation-trainer.html", "Imitation Trainer"),
          P("neural-network/learning/supervised/datasets.html", "Training from a Dataset"),
          P("neural-network/learning/supervised/supervised-trainer.html", "Supervised Trainer"),
          P("neural-network/learning/supervised/dataset-round-trainer.html", "Dataset Round Trainer")),
        P("neural-network/learning/unsupervised/index.html", "Unsupervised Learning",
          P("neural-network/learning/unsupervised/autoencoder-trainer.html", "Autoencoder Trainer")),
        P("neural-network/learning/reinforcement/index.html", "Reinforcement Learning",
          P("neural-network/learning/reinforcement/policy-gradient.html", "Policy Gradient Trainer"),
          P("neural-network/learning/reinforcement/a2c.html", "A2C Trainer"),
          P("neural-network/learning/reinforcement/ppo.html", "PPO Trainer"),
          P("neural-network/learning/reinforcement/replay-buffer.html", "Replay Buffer Trainer"),
          P("neural-network/learning/reinforcement/experience-replay.html", "Experience Replay Trainer"),
          P("neural-network/learning/reinforcement/exploration.html", "Exploration and Learning Settings"),
          P("neural-network/learning/reinforcement/memory.html", "Memory in Reinforcement Learning"))),
      P("neural-network/io/index.html", "Neural I/O",
        P("neural-network/io/neural-input.html", "Neural Input"),
        P("neural-network/io/input-images.html", "Image Input"),
        P("neural-network/io/input-rays.html", "Ray Sensor Input"),
        P("neural-network/io/input-sensors.html", "Sensor Inputs"),
        P("neural-network/io/input-text-audio.html", "Text and Audio Input"),
        P("neural-network/io/hidden-layer.html", "Hidden Layer"),
        P("neural-network/io/neural-output.html", "Neural Output")),
      P("neural-network/layers/index.html", "Neural Layer",
        P("neural-network/layers/hidden-layers.html", "Hidden Layers"),
        P("neural-network/layers/sequence-layers.html", "Sequence and Memory Layers"),
        P("neural-network/layers/attention-layers.html", "Attention Layers"),
        P("neural-network/layers/custom-layer.html", "Creating a Custom Layer"),
        P("neural-network/layers/activation-functions.html", "Activation Functions"))),
    P("training/index.html", "Training",
      P("training/method.html", "Method",
        P("training/backpropagation.html", "Backpropagation"),
        P("training/hebbian.html", "Hebbian"),
        P("training/forward-forward.html", "Forward-Forward"),
        P("training/evolutionary.html", "Evolutionary")),
      P("training/low-level.html", "Low-Level Training"),
      P("training/general-settings.html", "General Settings",
        P("training/execution.html", "Training Execution Mode")),
      P("training/training-monitor.html", "Training Monitor")),
    P("training/models.html", "Model Files"),
    P("advanced-inference/index.html", "Advanced Inference",
      P("advanced-inference/inference-engine.html", "Unity Inference Engine"),
      P("advanced-inference/onnx-models.html", "ONNX Models"),
      P("advanced-inference/hugging-face.html", "Hugging Face"),
      P("advanced-inference/built-in-models.html", "Built-in Models")),
    P("neural-texture/index.html", "Neural Texture Compression",
      P("neural-texture/bake.html", "Baking a Neural Texture"),
      P("neural-texture/rendering.html", "Showing a Neural Texture"), badge=EXP),
    P("common-problems/index.html", "Common Problems"),
    P("samples/index.html", "Samples",
      P("samples/supervised.html", "Supervised",
        P("samples/logic-operation.html", "Logic Operation"),
        P("samples/diabetes.html", "Diabetes Prediction"),
        P("samples/shape-recognition.html", "Shape Recognition"),
        P("samples/number-recognition.html", "Number Recognition"),
        P("samples/speech-similarity.html", "Speech Similarity"),
        P("samples/attention.html", "Attention")),
      P("samples/unsupervised.html", "Unsupervised",
        P("samples/autoencoder.html", "Autoencoder"),
        P("samples/image-autoencoder.html", "Image Autoencoder")),
      P("samples/reinforcement.html", "Reinforcement",
        P("samples/path-finding.html", "Path Finding"),
        P("samples/balancing.html", "Balancing"),
        P("samples/ping-pong.html", "Ping Pong"),
        P("samples/racing-2d.html", "Racing 2D")),
      P("samples/other.html", "Other",
        P("samples/custom-layer.html", "Custom Layer"),
        P("samples/whisper-speech.html", "Whisper Speech"),
        P("samples/neural-texture.html", "Neural Texture", badge=EXP))),
    P("reference/index.html", "Reference",
      P("reference/api.html", "API Cheat Sheet"),
      P("reference/assemblies.html", "Assemblies"),
      P("reference/ai-agents.html", "AI Agents"),
      P("reference/faq.html", "FAQ"),
      P("reference/changelog.html", "Changelog")),
]

ORDER, PARENT, NODE = [], {}, {}
def walk(nodes, parent=None):
    for n in nodes:
        ORDER.append(n[0]); PARENT[n[0]] = parent; NODE[n[0]] = n
        walk(n[2], n[0])
walk(NAV)

def rel(frm, to):
    """href from page `frm` to page `to` (both docs-relative)."""
    return os.path.relpath(to, os.path.dirname(frm) or ".").replace("\\", "/")

def ancestors(p):
    out = []
    while PARENT[p]:
        p = PARENT[p]; out.append(p)
    return out

def badge(n):
    return f' <span class="badge">{n[3]}</span>' if n[3] else ""

def tree(cur, nodes, depth=0):
    anc = set(ancestors(cur)); out = []
    for n in nodes:
        cls = "cur" if n[0] == cur else ("anc" if n[0] in anc else "")
        a = f'<a class="{cls} d{depth}" href="{rel(cur, n[0])}">{n[1]}{badge(n)}</a>'
        if n[2]:
            op = " open" if (n[0] == cur or n[0] in anc) else ""
            out.append(f'<details class="grp" data-k="{n[0][:-5]}"{op}><summary>{a}</summary>{tree(cur, n[2], depth + 1)}</details>')
        else:
            out.append(a)
    return "".join(out)

FOLD = """<script>
(function () {
  var K = "neuralnet-docs-folds", saved = {};
  try { saved = JSON.parse(sessionStorage.getItem(K) || "{}"); } catch (e) {}
  var ds = document.querySelectorAll(".toc.tree details.grp");
  ds.forEach(function (d) {
    var k = d.getAttribute("data-k"), forced = d.querySelector("a.cur, a.anc");
    if (!forced && k in saved) d.open = saved[k];
    d.addEventListener("toggle", function () {
      saved[k] = d.open;
      try { sessionStorage.setItem(K, JSON.stringify(saved)); } catch (e) {}
    });
  });
})();
</script>"""

def page(p, body):
    R = "../" * (p.count("/") + 3)  # to site root
    title = NODE[p][1]
    m = re.search(r'<p class="lead[^"]*">([\s\S]*?)</p>', body)
    desc = html.escape(html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()) if m else "NeuralNet Pro documentation."
    crumbs = [f'<a href="{R}index.html#products">Products</a>', f'<a href="{R}products/neuralnet-pro/index.html">NeuralNet Pro</a>']
    if p != "index.html":
        crumbs.append(f'<a href="{rel(p, "index.html")}">Documentation</a>')
        for a in reversed(ancestors(p)):
            crumbs.append(f'<a href="{rel(p, a)}">{NODE[a][1]}</a>')
        crumbs.append(title)
    else:
        crumbs.append("Documentation")
    i = ORDER.index(p)
    prev = f'<a href="{rel(p, ORDER[i-1])}"><small>Previous</small>{NODE[ORDER[i-1]][1]}</a>' if i > 0 else "<span></span>"
    nxt = f'<a class="next" href="{rel(p, ORDER[i+1])}"><small>Next</small>{NODE[ORDER[i+1]][1]}</a>' if i + 1 < len(ORDER) else ""
    full_title = "NeuralNet Pro Documentation" if p == "index.html" else f"{title} &ndash; NeuralNet Pro Documentation"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<link rel="icon" type="image/png" href="{R}assets/logo/favicon.png">
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;700&family=Poppins:wght@600;700&display=optional" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/css/product.css">
<script src="{R}assets/js/docs-nav.js" defer></script>
</head>
<body>
<header>
  <div class="container">
    <a class="logo" href="{R}index.html" aria-label="GTION Game Studio"><img src="{R}assets/logo/gtion-logo.png" alt="GTION Game Studio"></a>
    <nav>
      <a href="{R}index.html#home">Home</a>
      <a href="{R}index.html#about">About</a>
      <a class="active" href="{R}index.html#products">Products</a>
      <a href="{R}index.html#news">News</a>
      <a href="{R}index.html#contact">Contact Us</a>
    </nav>
  </div>
</header>
<main>
  <section>
    <div class="container wide">
      <div class="crumbs">{" / ".join(crumbs)}</div>
      <div class="docs">
        <aside class="toc tree" aria-label="Documentation">
          <b>Documentation</b>
          {tree(p, NAV)}
          {FOLD}
        </aside>
        <article class="doc-body">
{body.strip()}
          <div class="pager">{prev}{nxt}</div>
        </article>
      </div>
    </div>
  </section>
</main>
<footer>
  <div class="container">
    <span>&copy; 2026 Gtion Production</span>
    <span><a href="https://discord.gg/cDRUHZj9ks">Discord</a> &nbsp;&middot;&nbsp; <a href="#">Privacy Policy</a> &nbsp;&middot;&nbsp; <a href="#">Terms</a></span>
  </div>
</footer>
<script src="{R}assets/js/mobile-nav.js"></script>
</body>
</html>
"""

BODY_RE = re.compile(r'<article class="doc-body">\n?([\s\S]*?)\s*<div class="pager">')

def body_of(path):
    s = open(path, encoding="utf-8").read()
    m = BODY_RE.search(s)
    if not m: raise SystemExit(f"no body markers in {path}")
    return m.group(1)

def build(prefixes=()):
    made = 0
    for p in ORDER:
        if prefixes and not any(p.startswith(x) for x in prefixes): continue
        f = os.path.join(DOCS, p)
        if os.path.exists(f):
            body = body_of(f)
        else:
            n = NODE[p]
            body = f'<h1>{n[1]}</h1>\n<p class="lead muted">TODO lead.</p>\n<!-- TODO: write this page -->'
            if n[3]:
                body += f'\n<div class="note"><b>{n[3]}.</b> TODO experimental note.</div>'
            made += 1
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, "w", encoding="utf-8", newline="\n").write(page(p, body))
    print(f"{len(ORDER)} pages written ({made} new)")

def check():
    bad, todo, warn = [], 0, []
    roots = [os.path.join(SITE, "products", "neuralnet-pro")]
    ids_cache = {}
    def ids(f):
        if f not in ids_cache:
            ids_cache[f] = set(re.findall(r'\sid="([^"]+)"', open(f, encoding="utf-8").read()))
        return ids_cache[f]
    for root in roots:
        for dp, _, fs in os.walk(root):
            for fn in fs:
                if not fn.endswith(".html"): continue
                f = os.path.join(dp, fn); s = open(f, encoding="utf-8").read()
                todo += s.count("TODO")
                for attr, url in re.findall(r'\s(href|src)="([^"]+)"', s):
                    if re.match(r"^(https?:|mailto:|data:|//)", url) or url == "#": continue
                    path, _, frag = url.partition("#")
                    target = f if not path else os.path.normpath(os.path.join(dp, path))
                    if not os.path.exists(target):
                        bad.append(f"{os.path.relpath(f, SITE)}: missing {url}")
                    elif frag and target.endswith(".html") and frag not in ids(target):
                        bad.append(f"{os.path.relpath(f, SITE)}: no #{frag} in {path or fn}")
                for ch in ("—", "–"):
                    if ch in s: warn.append(f"{os.path.relpath(f, SITE)}: dash character U+{ord(ch):04X}")
                if "&mdash;" in s: warn.append(f"{os.path.relpath(f, SITE)}: &mdash;")
    for p in ORDER:
        f = os.path.join(DOCS, p)
        if not os.path.exists(f): continue
        m = re.search(r"<h1>(.*?)</h1>", body_of(f))
        h1 = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else None
        if h1 is None: warn.append(f"{p}: no h1")
    for b in bad: print("BROKEN", b)
    for w in warn: print("WARN", w)
    print(f"broken links: {len(bad)}, warnings: {len(warn)}, TODO markers: {todo}")
    return 1 if bad else 0

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "build": build(tuple(sys.argv[2:]))
    sys.exit(check())
