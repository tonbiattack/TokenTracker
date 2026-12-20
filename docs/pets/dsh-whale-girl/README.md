# DSH クジラ娘 (unofficial pet)

A small original blue-whale girl with a laptop, made for the existing TokenTracker desktop pet. It uses the v1 8-column × 9-row sprite atlas (192 × 208 px per frame, 1536 × 1872 px total) and the existing ambient/working/celebration/error animations. It does not require a new renderer, new permissions, a new service or a different desktop window. This is an unofficial fan mascot, not an official DeepSeek asset.

## Import on Windows
1. Download [dsh-whale-girl.codex-pet.zip](./dsh-whale-girl.codex-pet.zip) (do not unzip).
2. In TokenTracker's pet settings, import the local pet package and select **DSH クジラ娘**.
3. Enable the existing desktop pet display if hidden.

![Idle, working and celebration poses](preview.png)

The existing pet state logic is unchanged: this character responds to TokenTracker's existing activity signals, not exclusively to DSH sessions.

## Regenerate
Run `python generate.py` with Pillow installed. The generated ZIP contains only `pet.json` and `spritesheet.webp` at the root. The artwork is drawn from scratch and uses no third-party assets.
