---
name: product-copy
description: Use when writing marketing wording for a Gtion product: docs hero summary, landing page intro, Asset Store description, tagline, feature cards or stat tiles.
---

# Product copy (Gtion products)

Marketing copy sells the product in a few lines. It is not documentation. `write-product-docs` covers doc pages (plain, explanatory); this skill covers the parts that pitch: the docs home hero, `products/<name>/index.html` intro, Asset Store description, taglines, feature cards and stat tiles.

## Summary, not tutorial

The reader wants to know **what it is and what it gives them**, not how to use it.

- No setup steps ("put a brain on an object", "open the window, click...").
- No explanations in brackets ("ONNX (a standard file format...)"). The audience is Unity developers; name things by their real terms.
- No "how it works" internals unless that is the selling point.

## Structure for a hero summary

Two short paragraphs, usually:

1. **Pitch line.** Product name + what it brings + the benefit. One or two sentences. Example: "NeuralNet Pro brings neural networks to Unity 6. Put the power of AI in your game and build your own AI, trained and run right inside Unity."
2. **Capability line.** The headline features by their real names, then integrations. Example: "Supports Supervised, Unsupervised and Reinforcement Learning, and works as a wrapper for open-source models from Hugging Face."

Asset Store descriptions add: a feature list (one line per feature, feature name first), then requirements (Unity version, render pipeline, dependencies).

## Voice

- Confident and short. Active voice, present tense. Sentence fragments are fine in lists and capability lines ("Supports ...").
- Lead with the benefit to the developer and their game, then the feature.
- Use the industry terms buyers search for (Reinforcement Learning, ONNX, Burst, URP, vector graphics, Hugging Face).
- Specific beats vague: a real number or named feature beats "powerful", "fast", "easy".
- True claims only. Check numbers and feature names against the docs or code before using them (benchmark pages, CHANGELOG, README). Do not promise what the product does not do.

## House rules

- Product names: "NeuralNet Pro", "Vectoria" (never VectorPainter). Publisher: "Gtion Production".
- Never point users to Unity ML-Agents, not even as a "works alongside" line.
- No em dashes. No emojis. No exclamation marks.
- Buttons stay rectangles (`.btn` / `.btn outline`), never pills.

## Workflow

1. Read the product's current hero, product page and README to collect the real feature list.
2. If the user gave an outline (even rough, "blablabla"), keep their structure and order; polish the wording only.
3. Offer **2-3 options per line** in chat (short, punchy / more descriptive), with one marked as your pick. Do not ask the user to correct a single draft line by line.
4. Apply the chosen wording to every copy of the text. The NeuralNet Pro docs exist twice: `AssetStore-Page/products/neuralnet-pro/docs/` and `ProjectSekai/Assets/Lib/Gtion/NeuralNetPro/Documentation/Website/`. Edit the site copy, then regenerate the package copy with `python _tools/export_offline.py neuralnet-pro "D:/Work/Gtion/ProjectSekai/Assets/Lib/Gtion/NeuralNetPro/Documentation/Website"` (it rewrites paths; do not copy files by hand).
5. Check the text fits its box (hero column, card) in a browser when the length changed a lot.
