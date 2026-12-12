<div align="center">
  <img src="assets/hero-banner.svg" alt="Zoth Scene Foundry Banner" width="100%" />
</div>

<h1 align="center">Zoth Scene Foundry</h1>

<p align="center">Deterministic procedural ASCII, ordered Bayer dither, and pixel-art scene engine — 1,000 scenes, 6 palettes, one workstation.</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.1.0-blue?style=flat-square" alt="version 1.1.0" />
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="license MIT" />
  <img src="https://img.shields.io/badge/python-3.x-yellow?style=flat-square" alt="python 3" />
  <img src="https://img.shields.io/badge/node-exporter-black?style=flat-square" alt="node exporter" />
</p>

| Scenes | Contact sheets | Tube palettes | Local port |
| --- | --- | --- | --- |
| 1,000 (`ZS-0000`–`ZS-0999`) | 17 (`out/sheet-*.svg`) | 6 (`gold`–`obsidian`) | `127.0.0.1:8823` |

- **Studio dossier**: [https://zoth.nullai.tech/tools/zoth-scene-foundry](https://zoth.nullai.tech/tools/zoth-scene-foundry)
- **Repository**: [https://github.com/1nc0gn30/zoth-scene-foundry](https://github.com/1nc0gn30/zoth-scene-foundry)

## 30-Second Quickstart

```bash
git clone https://github.com/1nc0gn30/zoth-scene-foundry.git
cd zoth-scene-foundry
python3 server.py --port 8823
```

Open `http://127.0.0.1:8823` for the workstation, or `http://127.0.0.1:8823/gallery.html` for the 1,000-scene contact gallery.

```mermaid
flowchart LR
    U[Browser workstation] --> S["server.py :8823"]
    S --> P[public/index.html + gallery.html]
    S --> A["GET /api/status /api/scenes"]
    E["export-foundry.js (Node)"] --> O["out/scenes.jsonl + PNG + SVG sheets"]
    M["src/*.js field + dither + raster modules"] --> P
    M --> E
```

## Overview

Zoth Scene Foundry synthesizes 1,000 deterministic procedural ASCII, pixel-art, and 3D signed-distance-field (SDF) scenes (`ZS-0000` through `ZS-0999`) across 17 contact sheets. The scalar-field, ordered Bayer dither, integer-upscaled pixel rasterizer, and software 3D/raymarch modules (`src/*.js`) run without DOM dependencies, so Node.js (`export-foundry.js`) and the browser workstation (`public/index.html` + `gallery.html`) produce byte-identical output.

- **1,000 deterministic scenes**: parametric geometric fields, raymarched 3D SDF panels (125 scenes), ordered Bayer dithering, palette-snapped pixel-art PNG exports.
- **6 tube palettes**: `gold`, `amber`, `cyan`, `emerald`, `crimson`, `obsidian` (`aurum_gold`, `retro_amber`, `cyber_cyan`, `sovereign_emerald`, `ghost_crimson`).
- **Workstation + gallery**: interactive synthesis stage at `http://127.0.0.1:8823` and searchable contact gallery at `http://127.0.0.1:8823/gallery.html`.
- **Shareable scene links**: the `Copy Scene Link` control copies a `?tube=&seed=` URL that replays the exact palette and seed on open (allowlist-validated, 1–1000 clamped, one-shot apply).

## CLI & API

| Form | Command / route | Result |
| --- | --- | --- |
| CLI | `./bin/zoth-scene-foundry --help` | Flag list (ZothOS v3.4.0 CLI) |
| CLI | `./bin/zoth-scene-foundry --status --json` | Daemon + catalog telemetry as JSON |
| CLI | `./bin/zoth-scene-foundry --tubes` | 5 named palettes (`aurum_gold` … `ghost_crimson`) |
| CLI | `./bin/zoth-scene-foundry --scenes` | Cataloged scene count (1,000 across 17 sheets) |
| CLI | `./bin/zoth-scene-foundry --synthesize 42` | Bayer 8×8 dither matrix for integer seed (deterministic) |
| CLI | `./bin/zoth-scene-foundry-tui --json` | Braille sparkline TUI telemetry as JSON |
| CLI | `python3 server.py --status --json` | Server status payload and exit |
| Export | `node export-foundry.js out --limit 25 --scale 3` | JSONL, TXT, PNG, SVG sheets into `out/` |
| `GET` | `/health`, `/api/health` | Daemon health, version (`1.1.0`), active port |
| `GET` | `/api/status` | Scene count (`1000`), engine metadata, tube list |
| `GET` | `/api/scenes` | Indexed scene descriptor slice from `out/index.json` |

## Testing & Verification

```bash
# Suite (uses ephemeral port=0)
python3 -m pytest -q

# Telemetry checks
python3 server.py --status --json
./bin/zoth-scene-foundry --status --json
```

`verify-foundry.js` asserts the 1,000-scene invariants in a tab with the six `src` modules loaded (module presence, scene/field counts, catalog capacity).

<details>
<summary>Repository tree</summary>

```text
zoth-scene-foundry/
├── server.py                        # ThreadingHTTPServer & telemetry API on 127.0.0.1:8823
├── bin/
│   ├── zoth-scene-foundry           # CLI (--status, --json, --ui, --scenes, --tubes, --synthesize, --serve)
│   └── zoth-scene-foundry-tui       # Braille sparkline TUI & latency benchmark
├── src/
│   ├── zoth-fields.js               # Parametric 2D/3D scalar fields & SDF primitives
│   ├── zoth-ascii.js                # Glyph ramps & ordered Bayer dither quantizer
│   ├── zoth-pixel.js                # Palette-snapped pixel-art rasterizer
│   ├── zoth-three-soft.js           # Zero-DOM software 3D projection stage
│   ├── zoth-three-ascii.js          # Three.js AsciiEffect / 3D ASCII mesh adapter
│   └── zoth-foundry.js              # Deterministic 1,000-scene catalog orchestrator
├── export-foundry.js                # Headless Node batch exporter (JSONL, TXT, PNG, SVG sheets)
├── verify-foundry.js                # In-browser 1,000-scene invariant assertion script
├── public/                          # Browser workstation & gallery assets
└── tests/
    ├── test_zoth_scene_foundry.py   # Pytest suite for HTTP endpoints and CLI synthesis
    └── test_scene_links.py          # Shareable ?tube=&seed= link contract tests
```

</details>

## Support

Zoth Scene Foundry is free and open-source with no paywalls or feature gates. Optional support: [Buy Us a Coffee (Stripe)](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X) · Solana tip address: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Neal Frazier Tech (`@1nc0gn30`) & [NullAI Platform](https://nullai.tech).
