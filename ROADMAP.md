# Roadmap

This roadmap describes the current source snapshot and possible next steps. It is not a promise of delivery dates.

## Implemented in the current 0.4.x codebase

The current source and validation records cover:

- Video decoding and chroma-key processing.
- Motion tracking, manual Root correction, motion extraction, and ground handling.
- Project canvas normalization and prepared image-sequence import, including supported 8-bit and 16-bit inputs.
- Keyed-video and already-aligned sequence passthrough paths.
- Character reference coordinates, per-animation transforms, Character templates, and Group-based project organization.
- Non-destructive frame editing, timeline retiming, curves, multi-track composition, and undo/redo.
- Sprite Sheet construction and slicing into editable frames.
- PNG frame export and Godot-oriented JSON metadata export.

See [README.md](README.md), [ARCHITECTURE.md](ARCHITECTURE.md), and [VALIDATION.md](VALIDATION.md) for scope and historical evidence.

## Candidate next steps

1. **Godot integration:** evaluate native `.tres` / SpriteFrames generation while keeping the existing PNG + JSON export stable.
2. **Timing fidelity:** improve variable-frame-rate source handling and preserve per-frame source timestamps rather than relying on average FPS.
3. **Tracking robustness:** expand regression fixtures for occlusion, fast deformation, green clothing, camera movement, and difficult AI-generated footage; evaluate bidirectional tracking.
4. **Release engineering:** improve reproducible packaging, dependency notices, optional sample-fixture handling, and signed Windows distribution.
5. **Automation:** consider an update mechanism only after versioning, rollback, and user-data preservation requirements are specified.

## Explicit non-goals for the current release

- Generating character videos with an AI model.
- Uploading user footage to a cloud service.
- Claiming semantic human segmentation from the current geometric ground-detection heuristics.
- Generating native Godot `.tres` resources before that feature is implemented and tested.
