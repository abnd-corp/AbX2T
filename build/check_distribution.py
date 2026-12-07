#!/usr/bin/env python3
"""Reject release ZIPs containing anything other than the single executable."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import BadZipFile, ZipFile


def inspect_distribution(archive, executable_name, assets=None):
    with ZipFile(archive) as zipped:
        names = zipped.namelist()
        if names != [executable_name]:
            raise ValueError(f"Release ZIP must contain only {executable_name}; found {names}")
        if zipped.testzip():
            raise ValueError("Release ZIP CRC check failed")
        executable_bytes = zipped.getinfo(executable_name).file_size
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum = archive.with_name(archive.name + ".sha256").read_text(encoding="utf-8-sig").strip()
    if checksum != f"{digest}  {archive.name}":
        raise ValueError("Release checksum or archive name does not match")
    report = {"archive": archive.name, "files": names, "archive_bytes": archive.stat().st_size,
              "executable_bytes": executable_bytes, "sha256": digest}
    if assets:
        with ZipFile(assets) as zipped:
            unexpected = []
            for name in zipped.namelist():
                parts = set(name.lower().split("/"))
                if parts & {"testdata", "test", "tests", "original", "converted", "results"}:
                    unexpected.append(name)
                if Path(name).suffix.lower() in {".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt", ".ods", ".odp", ".pdf"}:
                    unexpected.append(name)
            if unexpected:
                raise ValueError(f"Test documents found in embedded assets: {unexpected}")
            report["assets_bytes"] = assets.stat().st_size
            report["largest_compressed_assets"] = [
                {"name": item.filename, "compressed_bytes": item.compress_size}
                for item in sorted(zipped.infolist(), key=lambda item: item.compress_size, reverse=True)[:6]]
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--executable-name", required=True, choices=["Abx2t", "Abx2t.exe"])
    parser.add_argument("--assets", type=Path)
    args = parser.parse_args()
    try:
        report = inspect_distribution(args.archive, args.executable_name, args.assets)
    except (OSError, ValueError, BadZipFile) as error:
        parser.exit(1, f"Release contents check failed: {error}\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
