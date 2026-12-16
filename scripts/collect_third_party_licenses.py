"""Collect license and notice files from the exact installed Python environment.

This is a packaging aid, not a legal compliance determination. It copies files
from installed distributions and records their declared license metadata.
"""
from __future__ import annotations

import argparse
import re
import shutil
from importlib import metadata
from pathlib import Path, PurePosixPath


LICENSE_BASENAME = re.compile(
    r"^(license|licence|copying|notice|copyright)(?:[._-].*)?$",
    re.IGNORECASE,
)


def safe_name(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-._") or "package"


def collect(destination: Path) -> int:
    destination.mkdir(parents=True, exist_ok=True)
    license_root = destination / "THIRD_PARTY_LICENSES"
    license_root.mkdir(parents=True, exist_ok=True)

    rows: list[tuple[str, str, str, list[str]]] = []
    total_files = 0
    distributions = sorted(
        metadata.distributions(),
        key=lambda item: (
            (item.metadata.get("Name") or "").casefold(),
            item.version,
        ),
    )

    for dist in distributions:
        name = dist.metadata.get("Name") or "unknown-package"
        version = dist.version or "unknown"
        expression = dist.metadata.get("License-Expression")
        if not expression:
            expression = dist.metadata.get("License") or "Not declared in wheel metadata"
            # Some wheels embed the complete license text in the License metadata field.
            # Keep the inventory compact; the full license text is copied separately below.
            expression = " ".join(expression.split())
            if len(expression) > 160:
                expression = expression[:157] + "..."
        expression = expression.replace("|", "\\|")
        package_dir = license_root / f"{safe_name(name)}-{safe_name(version)}"
        copied: list[str] = []

        for item in dist.files or ():
            relative = PurePosixPath(str(item).replace("\\", "/"))
            if ".." in relative.parts:
                continue
            basename = relative.name
            under_license_dir = any(
                part.casefold() in {"license", "licenses"}
                for part in relative.parts[:-1]
            )
            if not under_license_dir and not LICENSE_BASENAME.match(basename):
                continue
            source = Path(dist.locate_file(item))
            if not source.is_file():
                continue
            target = package_dir.joinpath(*relative.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            copied.append(target.relative_to(destination).as_posix())
            total_files += 1

        rows.append((name, version, expression, copied))

    lines = [
        "# Third-party license file inventory",
        "",
        "Generated from the exact Python environment used for this Windows package build.",
        "This inventory is not legal advice and does not replace review of the complete frozen bundle.",
        "",
        "| Distribution | Version | Declared license metadata | Collected files |",
        "|---|---:|---|---|",
    ]
    for name, version, expression, files in rows:
        file_list = "<br>".join(files) if files else "No license file discovered"
        lines.append(f"| {name} | {version} | {expression} | {file_list} |")

    inventory = destination / "THIRD_PARTY_LICENSE_INVENTORY.md"
    inventory.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Distributions inspected: {len(rows)}")
    print(f"License/notice files copied: {total_files}")
    print(f"Inventory: {inventory}")
    if total_files == 0:
        raise RuntimeError("No third-party license files were collected.")
    return total_files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()
    collect(args.destination.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
