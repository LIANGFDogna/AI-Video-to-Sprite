# Getting Started

This guide covers a local Windows source checkout. The project is currently validated on Windows x64 with Python 3.12.

## 1. Install and launch

Install Python 3.12, then open PowerShell in the repository:

```powershell
py -3.12 -m venv .venv
.\setup.ps1
.\run.bat
```

`setup.ps1` installs the pinned packages from `requirements-lock.txt` and installs the project in editable mode. Keep the repository's full directory structure; do not copy only the Python entry point.

## 2. Choose an input type

### Prepared image sequence

Use this path when you already have transparent character frames.

1. Choose **Import Image Sequence**.
2. Select one animation folder containing static image frames.
3. Review the detected frame count, dimensions, alpha channel, and bit depth.
4. Confirm the import mode. Already-aligned sequences can go directly to Sprite Sheet construction.
5. Preview the animation, edit frames if required, then export.

Supported static formats documented by the project are PNG, WebP, TIFF/TIF, BMP, and JPEG. RGB/RGBA 8-bit and supported 16-bit PNG/TIFF inputs are handled. Natural sorting keeps names such as `frame_2` before `frame_10`.

The included example is:

```powershell
.\.venv\Scripts\python.exe -m app.main examples/sequence_idle.aivsprite
```

Image-sequence import and export do not require FFmpeg.

### Green-screen video

For video input, install FFmpeg and FFprobe and make both executables available on `PATH`. If they are installed elsewhere, configure:

- `AIVSPRITE_FFMPEG`
- `AIVSPRITE_FFPROBE`

Import a video, adjust chroma-key settings, process the frames, and inspect the resulting alpha edges. Depending on the footage, you may need to correct the tracking seed, ROI, ground region, or motion settings manually.

To generate the repository's small synthetic green-screen sample:

```powershell
.\.venv\Scripts\python.exe scripts/prepare_demo.py
.\.venv\Scripts\python.exe -m app.main examples/demo.aivsprite
```

This writes a demo MP4 and project file under `examples/`. Run it in a clean clone or back up existing files at those paths first.

## 3. Organize character animations

A project can organize assets as:

```text
Project
└── Character
    └── Group
        ├── Source
        ├── Animation
        └── Sprite Sheet
```

Character templates provide starting Group structures. A Character Reference can define shared alignment coordinates for that character's animations. Moving a Group between Characters may require reviewing alignment; the application does not silently re-align the animation.

## 4. Edit and preview

The frame editor supports non-destructive frame operations and timeline editing. Preview overlays such as axes, ground lines, onion skin, and motion trails are for inspection; they are not baked into exported PNG frames.

Preview and export use the same final-frame provider. Always review the final animation, especially loop seams and warnings, before using the output in a game.

## 5. Export

The current Godot-oriented export creates:

- a Sprite Sheet PNG;
- individual frame PNGs;
- `animation.json` with frame regions, timing, and available alignment metadata;
- optional `root_motion.json`.

It does not currently create native Godot `.tres` resources. Import the PNG/JSON outputs into your own Godot workflow.

## 6. Run validation

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m scripts.check_i18n
.\.venv\Scripts\python.exe -m app.main --smoke-test
```

For packaged Windows validation, use a new output directory:

```powershell
.\build.ps1 -DistPath release-candidate
```

See [VALIDATION.md](../VALIDATION.md) for historical test evidence and [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md) before preparing a public release.
