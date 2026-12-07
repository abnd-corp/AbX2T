#!/usr/bin/env python3
"""Check local Markdown link targets without issuing network requests."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

REPO = Path(__file__).resolve().parent.parent


def main():
    files = [REPO / "README.md", *sorted((REPO / "docs").glob("*.md")),
             REPO / "testdata/README.md", REPO / "testdata/ATTRIBUTIONS.md"]
    errors = []
    checked = 0
    # References to generated outputs are deliberately outside this source-doc check.
    generated = (REPO / "testdata/converted", REPO / "testdata/results")
    for file in files:
        text = re.sub(r"```.*?```", "", file.read_text(encoding="utf-8"), flags=re.S)
        for raw in re.findall(r"\]\(([^)]+)\)", text):
            raw = raw.strip()
            target = raw[1:raw.index(">")] if raw.startswith("<") else raw.split()[0]
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            path = (file.parent / unquote(url.path)).resolve()
            if any(path.is_relative_to(folder) for folder in generated):
                continue
            checked += 1
            if not path.exists():
                errors.append(f"{file.relative_to(REPO)}: {target}")
    if errors:
        print("Missing local Markdown targets:\n" + "\n".join(errors))
        return 1
    print(f"{checked} local Markdown targets checked; URL fragments and remote links not checked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
