# Brief for NeuralNet Pro docs reviewers

You are a first-time reader of the NeuralNet Pro documentation: a Unity developer who knows C# but is new to machine learning. **Do not edit any file.** Read the pages you are given in order (only the text inside `<article class="doc-body">`), as HTML files under `D:\Work\Gtion\AssetStore-Page\products\neuralnet-pro\docs\`.

Report, most important first:
1. **Confusing wording**: sentences you had to read twice, terms used before they are explained (ML terms like epoch, learning rate, epsilon, discount factor, loss, gradient, policy must be explained in plain words where first used on the page, or linked to the glossary), jumps in logic, missing "why".
2. **Contradictions**: between pages, or between a page and the code. Spot-check 5-10 concrete claims per page (inspector labels, defaults, method names, menu paths) against the source in `D:\Work\Gtion\ProjectSekai\Assets\Lib\Gtion\NeuralNetPro\` (use scoped Grep; never grep the whole ProjectSekai folder).
3. **Analogies** (trainer pages must have an `Analogy` section): missing, misleading, or implying behavior the code does not have.
4. **Code snippets** that would not compile against the current API (grep the names).
5. **Repetition** that should be one sentence plus a link, and pages that are too long for what they say.
6. **House rules**: em or en dash characters, emojis, marketing words, classes or inline styles not in `assets/css/product.css`.

For each finding: page, the exact quoted text (short), the problem, a concrete fix. Skip praise. Keep the report under 60 findings; drop trivia. Ignore broken glossary links (the glossary page is written separately) and `<!-- SHOT -->` placeholders.
