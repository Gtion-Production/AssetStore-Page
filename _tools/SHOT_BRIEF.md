# Screenshot brief (NeuralNet Pro docs)

You take the Editor screenshots for the NeuralNet Pro docs from the live Unity Editor (project `D:\Work\Gtion\ProjectSekai`, reachable with the `unity` CLI; run commands from that folder). You are the only agent driving Unity. Read `D:\Work\Gtion\ProjectSekai\AGENTS.md` sections "Verification", "Compiling C# changes", "Unity agent workflow" first, and `D:\Work\Gtion\AssetStore-Page\.claude\skills\write-product-docs\SKILL.md` ("Screenshots from the live Unity editor").

## What to capture
Pages contain placeholders `<!-- SHOT: <file>.png | <what to show> | <max-width> -->`. List them with:
`grep -rn "<!-- SHOT:" --include=*.html D:/Work/Gtion/AssetStore-Page/products/neuralnet-pro/docs`
Read the surrounding paragraph of each page so the picture matches the text. **Do not edit any .html file** (writers are still editing them).

## Output
- Save each image as PNG into the `img/` folder next to the page that uses it (e.g. `docs/components/img/brain-setup.png`). If two pages use the same picture, copy the file into each folder.
- Write `D:\Work\Gtion\AssetStore-Page\_tools\shots.json`: `{ "<page path relative to docs/>": { "<placeholder file name>": {"src": "img/<file>.png", "alt": "<descriptive alt text>", "max": <max-width int>} or "DROP" } }`. Use "DROP" only when the picture cannot be made faithfully (state impossible to reach, or it would show something the text does not say). Aim to capture at least 80% of placeholders.
- Keep images small: crop to the part that matters, PNG, no wider than 1800 px. Mask local paths, user names, emails (e.g. paint over with the background color). Never show personal data.

## Tools that already exist (project commands)
- `unity command inspector_shot --path <Assets/...> --output <abs png> [--width 440] [--height 560]`: draws an asset's inspector (e.g. `.onnx`, `.gnn3`, `.gntc`, material) into a temporary window and saves it.
- `unity command inspector_shot --object "<hierarchy path or name>" --component NeuralBrainComponent --output <abs png> --width 460 --height 2400 --path x`: same for a component on a scene GameObject in the open scene (path arg is required but ignored when --object is given). Use a tall height and crop afterwards.
- `unity command window_shot --type <EditorWindowTypeName> --output <abs png> [--width W --height H] [--frames 30]`: opens/focuses an EditorWindow and saves what it draws (TrainingMonitorWindow, NeuralNetWelcomeWindow, HfModelWindow or the NTC baker window: find the type names in `Assets/Lib/Gtion/NeuralNetPro/Editor` and `Feature/Neural Texture Compression/Editor`).
- `unity command capture_game_view --save_path <path>` for the Game view (Play mode), `editor_play` / `editor_stop`, scene open via the manage-scene skill or `unity command` scene commands, `eval` / `eval_file` for state changes (expanding foldouts, selecting a trainer, typing into a sample UI by calling its methods).
- Commands return before the file exists; poll for the file (short loop), do not sleep long. Captures go first to a scratch folder `C:\Users\Firdi\AppData\Local\Temp\claude\s\130405468881\scratchpad\shots\`, then crop/copy into `img/` with Python + Pillow (installed).
- Inspector foldout state is stored by the NeuralNet Pro editor (look in `Editor/NeuralBrainEditor*.cs`, `InspectorUi.cs` for the SessionState/EditorPrefs keys) so you can open or close sections by setting those keys before a shot. Capture once with the sections you need open and crop several pictures out of one tall capture when possible.
- The editor uses Fast Enter Play Mode. Samples that train show nothing interesting at second 1: wait in Play mode (poll state) until the screen shows what the placeholder asks, within reason (max ~2 minutes per sample). For samples that need user input (drawing, speaking, typing), drive their scripts with eval if there is a public method; otherwise capture the start state and adjust the alt text to match, or DROP.

## Rules
- **Never save scenes or assets you changed for a shot.** Reopen scenes without saving (discard) and revert any asset edits. Leave the Editor in Edit mode with the scene it had open at the start, and close windows you opened (except ones that were open before).
- If the Editor crashes or closes, reopen it yourself (Unity Hub / `unity` CLI, project `D:\Work\Gtion\ProjectSekai`) and wait until `unity command hotreload_status` answers; then continue.
- Stop retrying a single shot after 3 failures; DROP it and move on.
- Microphone: do not try to record audio; capture speech samples in their idle/start state and say so in the alt text.
- After capturing, view every final image yourself (Read the PNG) to confirm it shows what the alt text says.

## Report
Counts (captured / dropped), the shots.json path, any shot whose content differs from the placeholder description (so the text may need a tweak), and anything left changed in the Editor.
