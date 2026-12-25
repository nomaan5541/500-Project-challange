#!/usr/bin/env python3
"""Verify repository structure, gallery synchronization, and licensing hygiene."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "README.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "index.html",
]

FORBIDDEN_FILENAMES = re.compile(r"^(util\d*\.json|\.env(\..*)?)$", re.IGNORECASE)
PROPRIETARY_MARKERS = [
    "*** DO NOT DEPLOY THIS FILE ***",
    "https://gsap.com/standard-license",
    "https://greensock.com/club",
]


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required repository file: {rel}")

    project_dirs = sorted(
        p.name for p in ROOT.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name != "scripts"
    )

    for d in project_dirs:
        if not (ROOT / d / "index.html").is_file():
            errors.append(f"Project folder missing index.html: {d}")

    # Check index.html PROJECTS array matches directories on disk
    index_html = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r"const PROJECTS\s*=\s*(\[.*?\]);", index_html, re.DOTALL)
    if not m:
        errors.append("Could not parse PROJECTS array in index.html")
    else:
        try:
            projects = json.loads(m.group(1))
            listed = sorted(item["folder"] for item in projects)
            if listed != project_dirs:
                missing_in_index = sorted(set(project_dirs) - set(listed))
                extra_in_index = sorted(set(listed) - set(project_dirs))
                if missing_in_index:
                    errors.append(f"Folders missing from index.html: {missing_in_index}")
                if extra_in_index:
                    errors.append(f"Folders in index.html missing on disk: {extra_in_index}")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid PROJECTS JSON in index.html: {exc}")

    # Check README.md table includes every directory on disk
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_folders = sorted(set(re.findall(r"^\|\s*[^|]+\s*\|\s*`([^`]+)`\s*\|", readme, re.MULTILINE)))
    if readme_folders != project_dirs:
        missing_in_readme = sorted(set(project_dirs) - set(readme_folders))
        extra_in_readme = sorted(set(readme_folders) - set(project_dirs))
        if missing_in_readme:
            errors.append(f"Folders missing from README.md: {missing_in_readme}")
        if extra_in_readme:
            errors.append(f"Folders in README.md missing on disk: {extra_in_readme}")

    # Check for forbidden leftover files or proprietary GSAP trial markers
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in filenames:
            fp = Path(dirpath) / fn
            rel = fp.relative_to(ROOT)
            if FORBIDDEN_FILENAMES.match(fn):
                errors.append(f"Forbidden leftover/secret file found: {rel}")
            if fn.lower().endswith((".js", ".css", ".html")):
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                for marker in PROPRIETARY_MARKERS:
                    if marker in txt:
                        errors.append(f"Proprietary/trial marker '{marker}' found in {rel}")

    if errors:
        print("Repository verification FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Repository verification PASSED ({len(project_dirs)} projects verified).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
