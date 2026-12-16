# Asset licensing and provenance

## Scope

The repository's MIT license applies only to original source-code files authored for AI Video to Sprite. It does not grant permission to reuse non-code assets. Unless a file or directory contains its own explicit license or permission notice, treat it as copyrighted by its respective rights holder and do not redistribute it separately.

## Asset groups requiring a provenance review

| Asset group | Examples | Current status |
|---|---|---|
| Application screenshots | `docs/*.png` | Provenance and permission to redistribute have not been independently recorded. `folder-picker.png`, `new-project.png`, and `sequence-import.png` visibly contain the local test path `E:\\AI Video to Sprite\\.test-output\\...`; sanitize before using them in a formal release package. These existing files are already present on the public `main` branch, so this candidate-branch note does not remove the copies already there. |
| Example projects | `examples/*.aivsprite` | Project-file provenance and included content need review |
| Sample image sequences | `examples/sequence_idle/` | Image authorship and redistribution permission need confirmation |
| Icons and application artwork | App icons, logos, UI artwork | Review source and license before redistributing separately |
| Fonts | Any bundled font files | Review font license and embedding/redistribution terms |
| Video and audio fixtures | Any included media files | Confirm ownership, model/provider terms, and redistribution rights |
| Third-party code and binaries | Vendored libraries or packaged dependencies | Governed by their own licenses and notices |

## Rules for contributors and release maintainers

- Do not assume that an asset is MIT-licensed because it appears in this repository.
- Do not add client footage, private images, generated media with unclear provider terms, or files copied from another project without documented permission.
- Keep third-party notices with the corresponding redistributed components.
- Before attaching a binary release, generate and review a third-party notices inventory for the components actually bundled in that package.
- When an asset receives an explicit license, add a nearby notice identifying the asset, rights holder, license, and source.

## Release gate

The source-code MIT license is in place. A public binary release that bundles screenshots, sample media, fonts, icons, or other third-party materials must wait until the relevant redistribution rights and notices have been checked.
