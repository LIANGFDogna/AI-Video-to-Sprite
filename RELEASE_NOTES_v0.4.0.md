# AI Video to Sprite v0.4.0

AI Video to Sprite is a Windows desktop application for turning video or prepared image sequences into editable sprite animations and Sprite Sheets.

## Highlights

- Chroma-key video processing with frame extraction, alpha-edge controls, tracking, motion analysis, and alignment tools.
- Direct keyed-frame-to-Sprite workflow for preserving original frame positions when Root/Motion processing is not wanted.
- Prepared image-sequence import, including natural filename sorting and supported RGB/RGBA 8-bit and 16-bit PNG/TIFF inputs.
- Project canvas normalization and reusable Character Reference / Character Profile alignment.
- Character and Group workspaces, multi-animation projects, non-destructive frame editing, and timeline operations.
- Animation preview with frame stepping, onion skin, motion trails, loop-seam inspection, and export review.
- Sprite Sheet PNG export and Godot-oriented JSON metadata for frame regions, timing, alignment, and optional Root Motion.

## Windows package

- Platform: Windows x64.
- Build environment: Python 3.12.
- The downloadable ZIP contains the packaged application, examples, documentation, source-code license, asset license, third-party notices, and collected dependency license files.
- Verify the SHA-256 checksum using the accompanying .sha256 file before extracting.

## Requirements and limitations

- Video workflows require FFmpeg and FFprobe available on the system or configured through AIVSPRITE_FFMPEG and AIVSPRITE_FFPROBE. Prepared image-sequence import/export does not require FFmpeg.
- The Godot-oriented export currently provides PNG and JSON files; it does not generate native Godot .tres resources.
- Some historical example projects refer to source MP4 files that are not included in the repository. The sequence_idle image-sequence example is self-contained.
- Tracking and alignment use image-processing heuristics. Complex occlusion, deformation, and unusual footage can still require manual correction and visual review.

## Licensing

- Original project source code: MIT License.
- Original screenshots, documentation visuals, example project files, and sample image sequences: CC BY 4.0 International.
- Third-party dependencies and bundled components: their own licenses and notices, included in the package where collected.

See README.md, README.zh-CN.md, ASSET_LICENSES.md, and THIRD_PARTY_NOTICES.md.
