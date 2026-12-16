# Release Checklist

This checklist is for maintainers preparing a public source or binary release. Completing a checklist item requires evidence; a planned step is not a completed step.

## 1. Ownership and licensing

- [x] Maintainer confirmed authority to license the original project source code.
- [x] Maintainer confirmed authorship and redistribution rights for the original screenshots, example projects, and sample image sequence; non-code assets are separately licensed under CC BY 4.0.
- [ ] Review the exact generated wheel-license inventory and actual PyInstaller bundle; confirm Qt/LGPL relinking and source obligations, OpenCV/FFmpeg notices, and PyInstaller's bootloader exception.
- [x] Add the MIT License for original project source-code files only.
- [x] Add a versioned dependency-license inventory; full wheel notices and the final frozen-package inventory remain required before binary release.
- [ ] Redact the machine-specific test path visible in three existing screenshots (`docs/folder-picker.png`, `docs/new-project.png`, `docs/sequence-import.png`) before the next screenshot refresh; no credential or client asset was identified in the reviewed asset list.
- [ ] Redact local absolute paths visible in `docs/folder-picker.png`, `docs/new-project.png`, and `docs/sequence-import.png` before packaging or reusing them as release screenshots.

## 2. Source and tests

- [ ] Review the diff against the previous release.
- [ ] Run `python -m pytest -q` on the supported Windows/Python environment.
- [ ] Run `python -m scripts.check_i18n`.
- [ ] Run `python -m app.main --smoke-test`.
- [ ] Review the historical `VALIDATION.md` entries and do not present them as tests of the new commit.
- [ ] Verify all sample project references resolve. Optional video projects must not be described as self-contained when their MP4 files are absent.

## 3. Package validation

- [ ] Build into a new, empty candidate directory using `build.ps1 -DistPath <candidate>`.
- [ ] Confirm the generated `release-validation.json` reports success.
- [ ] Verify the packaged EXE SHA-256 matches the validation receipt.
- [ ] Launch the packaged EXE and open the included sequence example.
- [ ] Check that no user project, source media, cache, export, or settings directory is overwritten.
- [ ] Inspect the package contents, verify THIRD_PARTY_LICENSES/ and THIRD_PARTY_LICENSE_INVENTORY.md, and include only assets with confirmed redistribution rights.

## 4. GitHub Release

- [ ] Update the project version and release notes.
- [ ] Review the final source diff and CI results.
- [ ] Create and verify the version tag.
- [ ] Attach only the validated Windows package and required notices.
- [ ] Publish the GitHub Release only after maintainer approval.

## Current known release blockers

- The original source-code MIT license is in place; non-code asset provenance and redistribution rights remain under review.
- The provenance and redistribution rights of screenshots, example projects, and sample media have not yet been fully confirmed.
- Several historical `.aivsprite` files reference MP4 source files that are intentionally absent from the repository.
- No formal GitHub Release has been published.
