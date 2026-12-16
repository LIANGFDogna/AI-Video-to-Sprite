# Contributing

Thank you for considering a contribution to AI Video to Sprite.

## Before opening an issue or pull request

- Search existing issues and discussions for the same problem.
- Describe the application version, Windows version, Python version (for source runs), and the exact steps to reproduce the issue.
- Attach a small synthetic fixture where possible. Do not upload private footage, client media, credentials, or files you do not have permission to share.
- For feature proposals, explain the workflow and expected output rather than only describing a UI control.

## Development environment

The currently validated development environment is Windows x64 with Python 3.12.

```powershell
py -3.12 -m venv .venv
.\setup.ps1
```

## Tests

Run the full test suite and translation checks before submitting:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m scripts.check_i18n
.\.venv\Scripts\python.exe -m app.main --smoke-test
```

Qt UI tests should use isolated settings and temporary output directories. Do not run tests against a user's real project, cache, media folder, or application settings.

## Code and data expectations

- Keep the source-media files immutable. Derived frames, previews, caches, and exports must remain distinguishable from source inputs.
- Preserve backward compatibility for existing `.aivsprite` projects unless a migration is explicitly designed and tested.
- Keep preview and export behavior consistent; add pixel-level comparisons when changing rendering or export paths.
- Add regression tests for cache invalidation, cancellation, project save/reopen, and path handling when those behaviors are affected.
- UI text must be added to both supported translation files. Run `scripts.check_i18n` to verify key and placeholder coverage.
- Do not add generated build folders, caches, private footage, credentials, or large binary assets to a pull request.
- Any third-party code, image, font, video, or sample asset must have documented provenance and redistribution permission.

## Pull requests

- Use a focused branch and keep changes scoped to one concern.
- Explain the behavior change, tests run, and any known limitations.
- Include screenshots for UI changes when they come from a real application run.
- Do not describe a test as passing unless it was actually executed and its result is available.
