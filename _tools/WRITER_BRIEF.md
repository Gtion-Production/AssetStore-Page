# Brief for NeuralNet Pro docs writers

You write pages of the NeuralNet Pro 2.0.0 documentation on the Gtion site. Readers are Unity developers, many new to machine learning. **The top priority is wording that does not confuse a newcomer.**

## Where things are
- Site root: `D:\Work\Gtion\AssetStore-Page`. Docs: `products/neuralnet-pro/docs/`. Page list and order: `NAV` in `_tools/nnp_docs.py`.
- Every page already exists as a skeleton. **Edit only the text between `<article class="doc-body">` and `<div class="pager">`.** Header, sidebar, crumbs, pager and `<head>` are generated; after editing run `python _tools/nnp_docs.py build <your folder prefixes>` from the site root, e.g. `build samples/` (only your pages are rewritten, so you never overwrite another writer's file) (it keeps your body, rewrites the rest and runs the link check). Do not edit `_tools/nnp_docs.py`, CSS, JS or pages outside your assignment. If you need a page added, renamed or removed, say so in your report instead.
- Read first: `.claude/skills/write-product-docs/SKILL.md` (house rules), `design.md` (look), and Vectoria pages such as `products/vectoria/docs/image/choosing-a-resolver.html` as examples of tone and markup.
- Package source: `D:\Work\Gtion\ProjectSekai\Assets\Lib\Gtion\NeuralNetPro\` (Runtime, Core, Engine, Editor, Feature, Sample, `CHANGELOG.md`, sample `README.md`s). Use Grep/Read with a scoped path; never grep the whole ProjectSekai folder (Library is huge).
- Old guide (reference only, retired): `D:\Work\Gtion\ProjectSekai\Assets\Lib\Documentation\index.html`. Each old page is `<section class="page" id="p-<name>">`. Images in `Docs/`. It may be out of date: the code wins.
- Saved benchmarks: `D:\Work\Gtion\ProjectSekai\AIMemory\NeuralNetPro\InferenceBenchmarks.md`, `GpuInferenceBenchmarks.md`, `GpuTrainingBenchmarks.md`, and `Assets\Lib\Documentation\TrainingBenchmark.md`.
- Background notes (gotchas, design decisions): `C:\Users\Firdi\.claude\projects\D--Work-Gtion-ProjectSekai\memory\*.md` (neuralnetpro-*, ppo-*, racing-*, ntc-*). Treat as hints; verify in code.

## Facts
- Facts come from the code. Inspector labels, menu paths, field names, defaults, tooltips and enum values must be copied exactly from source (`[Tooltip]`, `[Header]`, `GUIContent`, `ObjectNames.NicifyVariableName` of the field name, custom editors in `Editor/`). If you cannot verify something, leave it out and list it in your report.
- Current 2.0.0 API only. No notes about 1.x calls. Grep every class, method and property you put in a code snippet.
- Do not oversell. No marketing words ("blazing", "powerful", "seamless").
- Do not run the Unity CLI or touch the Unity Editor (other writers run at the same time). Screenshots are taken later by someone else.

## Wording
- Plain words, short sentences, active voice, US spelling. One idea per paragraph.
- Say what a thing is before how to use it, and why a step matters.
- One name per thing, the exact name the Inspector or API uses. Code names in `<code>`; UI labels in `<b>`; menu paths as `<code>Tools &rsaquo; NeuralNet Pro &rsaquo; ...</code>`.
- No em dash or en dash characters (no `—`, `–`, `&mdash;`). Use commas, colons, parentheses or a new sentence. No emojis.
- **Newcomer terms** (Epoch, Learning Rate, Ignorance Rate, Epsilon, Discount Factor, Batch, Loss, Gradient, Overfitting, Normalization, Policy, Reward, Episode, and similar): on each page, explain the term in plain words where it first appears and say what raising or lowering it does in practice (with the Inspector default when there is one). Add an analogy only when the plain explanation is not enough. Link the term to the glossary: `getting-started/glossary.html#<slug>` (relative path from your page). Slugs are lowercase with hyphens, e.g. `#learning-rate`, `#epoch`, `#discount-factor`. List every slug you link in your report.
- **Every trainer page** (and each learning architecture explanation) has `<h2 id="analogy">Analogy</h2>` right after the plain "what it does" section: one everyday picture of how that trainer learns. It must match what the code really does; do not imply behavior the trainer lacks.

## Markup (only existing classes from `assets/css/product.css`)
- Body order: `<h1>` (same text as the nav title), `<p class="lead muted">` one-sentence summary, short intro, `<h2>` sections (give an `id` to any heading another page might link to), optional `<div class="note">`.
- Allowed: `p`, `ul/ol/li`, `table/tr/th/td`, `pre><code`, `code`, `b`, `.note`, `.features` + `a.feature` cards (index pages), `figure/figcaption`, inline links as `<a href="..."><u>Text</u></a>`. No `<style>`, no inline colors or fonts, no new classes.
- Code blocks: HTML-escape `<`, `>` and `&` inside `<pre><code>`. Keep snippets short and complete enough to paste.
- Images: diagrams from the old guide (not inspector shots) may be copied into your section's `img/` folder with a descriptive file name. Tag: `<img src="img/x.png" alt="..." style="cursor:zoom-in;display:block;width:100%;max-width:Npx;height:auto;border-radius:4px;margin:10px 0 0">`.
- **Screenshots**: where a picture of the Editor would help (inspector, window, scene), put a placeholder comment exactly like `<!-- SHOT: <file-name>.png | <what to show: window/component, which section expanded, which sample scene, play or edit mode> | <max-width> -->` on its own line where the image should go. Do not invent image files.
- Index pages stay short: what the section covers, a `.features` card grid or list linking the child pages, and when to read which.

## Report (your final message)
1. Pages written. 2. Every `SHOT` placeholder (file name, page, description). 3. Glossary slugs you linked, each with a one-line plain definition. 4. Claims you could not verify or left out. 5. Requested nav changes, if any. Keep it compact.

## Glossary slugs
The glossary page (`getting-started/glossary.html`) will define these anchors. Link to them freely: neural-network, neuron, weight, layer, hidden-layer, activation-function, input, output, normalization, inference, training, supervised-learning, unsupervised-learning, reinforcement-learning, dataset, sample, label, batch, batch-steps, epoch, round, learning-rate, loss, gradient, backpropagation, optimizer, overfitting, agent, brain, episode, reward, policy, value, advantage, discount-factor, exploration, epsilon, ignorance-rate, entropy, clip, replay-buffer, onnx, tensor, token, embedding, attention, gru, autoencoder, latent.
A term not in this list: still explain it on your page, and report the slug and a one-line definition so it can be added.
