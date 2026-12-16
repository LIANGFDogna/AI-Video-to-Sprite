# Third-party notices and dependency inventory

This file records the direct runtime and build/test dependencies declared by the current source snapshot. It is an inventory, not a substitute for the complete license texts and notices that must accompany a binary distribution.

## Runtime dependencies

| Component | Locked version | Published license information | Notes |
|---|---:|---|---|
| PySide6 | 6.11.2 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Qt for Python bindings. The corresponding Addons, Essentials, and shiboken6 wheels use the same license expression. Review Qt module and plugin contents in the actual frozen package. |
| PySide6_Addons | 6.11.2 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Qt for Python add-on modules. |
| PySide6_Essentials | 6.11.2 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Qt for Python essential modules. |
| shiboken6 | 6.11.2 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Qt for Python binding support library. |
| opencv-python-headless | 4.14.0.94 | Apache-2.0 metadata for the Python wheel project | OpenCV itself is Apache-2.0. The wheel also contains third-party binaries, including FFmpeg components identified by the upstream project as LGPL-2.1, plus other components listed in the wheel's `LICENSE-3RD-PARTY.txt`. Preserve and review that upstream notice from the exact installed wheel. |
| numpy | 2.5.3 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | PyPI's wheel metadata includes multiple license expressions; platform wheels may include additional vendored-library notices. |
| Pillow | 12.3.0 | MIT-CMU | Preserve the license and notices distributed with the exact wheel. |

## Build and test dependencies

These packages are used for development, testing, or packaging and are not declared as application runtime dependencies. Include their notices in a binary package only if their code or binaries are actually redistributed in that package.

| Component | Locked version | Published license information | Role |
|---|---:|---|---|
| PyInstaller | 6.22.2 | GPLv2-or-later with a special exception for distributing applications built with PyInstaller | Build tool and executable bootloader. Review the exact exception text and bootloader notice. |
| pytest | 9.1.1 | MIT | Test runner. |
| setuptools | 84.0.0 | MIT | Build backend. |
| colorama | 0.4.6 | BSD-3-Clause | Test/development dependency. |
| iniconfig | 2.3.0 | MIT | Test/development dependency. |
| packaging | 26.3 | Apache-2.0 OR BSD-2-Clause | Test/build dependency. |
| pluggy | 1.6.0 | MIT | Test dependency. |
| Pygments | 2.21.0 | BSD-2-Clause | Test/development dependency. |
| pyinstaller-hooks-contrib | 2026.7 | Apache-2.0 OR GPL-2.0 | PyInstaller build hooks; review the license choice and any included hook code for the actual distribution. |
| altgraph | 0.17.5 | MIT | PyInstaller build dependency. |
| pefile | 2024.8.26 | MIT | PyInstaller build dependency. |
| pywin32-ctypes | 0.2.3 | BSD-3-Clause | PyInstaller build dependency. |

## External FFmpeg executable

Video workflows can use an external FFmpeg/FFprobe executable found on `PATH` or configured through `AIVSPRITE_FFMPEG` and `AIVSPRITE_FFPROBE`. The project does not currently bundle that external executable. The license of an independently installed FFmpeg build depends on its build configuration; do not assume all FFmpeg builds have identical licensing.

This external executable is distinct from the FFmpeg components bundled inside the OpenCV Python wheel.

## Required binary-release checks

Before publishing a frozen Windows package:

1. Inspect the actual PyInstaller output and enumerate every bundled DLL, Qt plugin, Python package, and non-code asset.
2. Extract and retain the license files and third-party notices shipped in the exact installed wheels, especially Qt for Python, OpenCV, and NumPy.
3. Include the applicable full license texts, notices, and any required relinking/replacement information for LGPL components.
4. Review PyInstaller's bootloader exception and the license terms for any bundled component.
5. Record the exact package versions and hashes used for the build.
6. Do not publish the binary until a maintainer has reviewed the complete inventory and distribution obligations.

## Upstream metadata and license references

- [PySide6 6.11.2 on PyPI](https://pypi.org/project/PySide6/6.11.2/)
- [shiboken6 6.11.2 on PyPI](https://pypi.org/project/shiboken6/6.11.2/)
- [opencv-python-headless 4.14.0.94 on PyPI](https://pypi.org/project/opencv-python-headless/4.14.0.94/)
- [opencv-python project licensing notes](https://pypi.org/project/opencv-python/4.14.0.94/)
- [NumPy 2.5.3 on PyPI](https://pypi.org/project/numpy/2.5.3/)
- [Pillow 12.3.0 on PyPI](https://pypi.org/project/pillow/12.3.0/)
- [PyInstaller 6.22.2 on PyPI](https://pypi.org/project/pyinstaller/6.22.2/)

## Files included in a Windows binary package

The Windows packaging script runs scripts/collect_third_party_licenses.py against the exact build environment. It copies license/copyright/notice files exposed by installed Python distributions into THIRD_PARTY_LICENSES/<package-version>/ and writes THIRD_PARTY_LICENSE_INVENTORY.md beside the application. Review that generated inventory and the actual PyInstaller bundle before distribution; collection does not replace legal review or any LGPL relinking/source obligations.

License metadata is version-specific. Re-check the exact installed artifacts before each binary release.
