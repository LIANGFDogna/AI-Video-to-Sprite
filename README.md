# AI Video to Sprite

[English](README.md) | [简体中文](README.zh-CN.md)

[![Windows CI](https://github.com/LIANGFDogna/AI-Video-to-Sprite/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/LIANGFDogna/AI-Video-to-Sprite/actions/workflows/ci.yml)
![Platform](https://img.shields.io/badge/platform-Windows%20x64-0078D6)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)

**AI Video to Sprite** is a Windows desktop application for turning green-screen character videos or prepared image sequences into editable game-animation frames, sprite sheets, and Godot-friendly JSON metadata.

It is an editing and processing tool, not an AI video-generation service. It runs locally and does not require an API key or a cloud account.

> Source version: `0.4.0` (from `pyproject.toml`). A formal GitHub Release has not been published yet.

## Screenshots

The following images are existing application screenshots stored in this repository.

| Main workspace | Animation preview |
|---|---|
| ![Main application workspace](docs/ui-preview.png) | ![Animation preview](docs/animation-preview.png) |

| Character reference | Motion curves |
|---|---|
| ![Character reference editor](docs/character-preview.png) | ![Motion curves editor](docs/motion-curves.png) |

More UI captures: [new project](docs/new-project.png), [sequence import](docs/sequence-import.png), [sequence preview](docs/sequence-preview.png), [sprite sheet](docs/sequence-sprite.png), [RGBA16 import](docs/rgba16-import.png), and [folder picker](docs/folder-picker.png).

## Features

- **Video and chroma key:** decode video frames, remove a green-screen background, and preserve RGBA output.
- **Motion tracking:** Shi–Tomasi features, Lucas–Kanade optical flow, RANSAC-based motion estimation, confidence reporting, and manual correction.
- **Root Motion:** separate character movement from the visual animation while retaining motion data for game-side use.
- **Prepared image sequences:** import PNG, WebP, TIFF/TIF, BMP, and JPEG frames with natural filename sorting. RGB/RGBA 8-bit and supported 16-bit PNG/TIFF inputs are handled explicitly. Sequence import and export do not require FFmpeg.
- **Consistent character alignment:** project/character reference coordinates, shared ground and root alignment, and per-animation transforms.
- **Non-destructive timeline editing:** frame selection, duplication, deletion, reordering, multiple tracks, retiming, easing curves, undo, and redo.
- **Project library:** organize Characters, Groups, Sources, Animations, and Sprite Sheets; export grouped animation assets.
- **Sprite Sheet tools:** build sheets from processed animations and slice imported sheets into editable frame sequences.
- **Game export:** export PNG frames, sprite sheets, animation metadata, and optional Root Motion JSON for Godot-oriented workflows.

Preview and export use the same final-frame provider so that the displayed result and exported frames share the same rendering path.

## Current limitations

- The project is validated on **Windows x64 with Python 3.12**. Other operating systems are not currently claimed as supported.
- Godot export currently provides PNG and JSON metadata. It does **not** generate native `.tres` resources.
- Variable-frame-rate source video is represented using the application's documented average-FPS behavior; do not assume frame-accurate VFR timing.
- Tracking and chroma-key results still need visual review on difficult footage, including occlusion, green clothing, fast deformation, and complex effects.
- The repository contains several historical `.aivsprite` snapshots whose referenced MP4 source files are not included. The self-contained image-sequence example is `examples/sequence_idle/`.

## Requirements

- Windows x64
- Python 3.12
- FFmpeg and FFprobe available on `PATH` for video workflows
- No FFmpeg installation is needed for prepared image-sequence workflows

If FFmpeg is installed outside `PATH`, set `AIVSPRITE_FFMPEG` and `AIVSPRITE_FFPROBE` to the executable paths.

## Quick start

Open PowerShell in the cloned repository:

```powershell
py -3.12 -m venv .venv
.\setup.ps1
.\run.bat
```

The setup script installs the pinned dependencies from `requirements-lock.txt` and installs the application in editable mode.

### Try the included image-sequence example

The repository includes a 22-frame RGBA sequence and its project file:

```powershell
.\.venv\Scripts\python.exe -m app.main examples/sequence_idle.aivsprite
```

The sequence workflow does not need FFmpeg. In the application, inspect the animation preview, edit frames if needed, build a Sprite Sheet, and export the result.

### Generate a synthetic green-screen video demo

With FFmpeg and FFprobe installed, run:

```powershell
.\.venv\Scripts\python.exe scripts/prepare_demo.py
.\.venv\Scripts\python.exe -m app.main examples/demo.aivsprite
```

This script generates a small synthetic demo clip and a matching project file. It writes to `examples/demo_green_screen.mp4` and `examples/demo.aivsprite`; use a clean clone or back up any files at those paths before running it.

For the full walkthrough, see [Getting Started](docs/GETTING_STARTED.md).

## Run tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m scripts.check_i18n
.\.venv\Scripts\python.exe -m app.main --smoke-test
```

The historical validation record is in [VALIDATION.md](VALIDATION.md). Its pass counts and machine-specific results are historical records, not a claim that the current commit has just been tested in this environment.

## Build a Windows package

Build into a new directory that does not already exist:

```powershell
.\build.ps1 -DistPath release-candidate
```

The build script creates a packaged application and runs its available smoke checks. Optional video-fixture checks are skipped when their source MP4 files are absent. Review the generated validation receipt before using the local publish script.

```powershell
.\scripts\publish_release.ps1 -SourceRoot release-candidate
```

The publish script updates the local `dist` application after verifying the build receipt and executable hash. It is not a GitHub Release publisher.

## Documentation

- [Getting Started](docs/GETTING_STARTED.md)
- [Architecture](ARCHITECTURE.md)
- [Validation history](VALIDATION.md)
- [UI and path audit](UI_AUDIT.md)
- [Roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)
- [Release checklist](docs/RELEASE_CHECKLIST.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Asset licensing and provenance](ASSET_LICENSES.md)

## License

Original AI Video to Sprite source-code files are released under the [MIT License](LICENSE). The MIT grant is limited to original source-code files authored for this project. Documentation, screenshots, artwork, fonts, videos, sample image sequences, example project/media files, and other non-code assets are **not** covered unless a separate license or permission notice explicitly says otherwise. Third-party dependencies and bundled components remain subject to their own licenses. See [Asset Licensing and Provenance](ASSET_LICENSES.md) before reusing or redistributing non-code materials.
