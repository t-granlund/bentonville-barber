#!/usr/bin/env python3
"""Audit generated HTML for Material 3 migration completeness."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

LEGACY_CLASSES = [
    "btn--primary",
    "btn--secondary",
    "btn--ghost",
    "section--warm",
    "section--dark",
    "section--oat",
    "nav__toggle",
    "nav__links",
    "card__duration",
    "card__price",
    "review-card__stars",
]
LEGACY_HEADER_CLASS = 'class="header"'


def _has_robot(head: str) -> bool:
    return "fonts.googleapis.com" in head and "family=Roboto" in head


def _has_material_symbols(head: str) -> bool:
    return "fonts.googleapis.com" in head and "Material+Symbols+Outlined" in head


def _find_legacy_patterns(text: str) -> list[str]:
    found: list[str] = []
    for cls in LEGACY_CLASSES:
        # Match class attribute segments, CSS selectors, or standalone class names.
        if re.search(rf'(^|\s|"|\'){re.escape(cls)}(\s|$|"|\')', text):
            found.append(cls)
    if LEGACY_HEADER_CLASS in text:
        found.append('class="header"')
    return found


def main() -> int:
    html_files = sorted(ROOT.rglob("*.html"))
    if not html_files:
        print("No HTML files found.")
        return 1

    issues_by_file: dict[Path, list[str]] = {}
    overall_ok = True

    for path in html_files:
        text = path.read_text(encoding="utf-8")
        head_match = re.search(r"<head[^>]*>(.*?)</head>", text, re.IGNORECASE | re.DOTALL)
        head = head_match.group(1) if head_match else ""

        file_issues: list[str] = []

        if not _has_robot(head):
            file_issues.append("Missing Roboto font")
        if not _has_material_symbols(head):
            file_issues.append("Missing Material Symbols Outlined font")

        legacy = _find_legacy_patterns(text)
        if legacy:
            file_issues.append(f"Legacy patterns: {', '.join(legacy)}")

        if file_issues:
            issues_by_file[path.relative_to(ROOT)] = file_issues
            overall_ok = False

    for path, issues in issues_by_file.items():
        print(f"{path}")
        for issue in issues:
            print(f"  - {issue}")

    total = len(html_files)
    clean = total - len(issues_by_file)
    print(f"\nSummary: {clean}/{total} HTML files are clean.")

    if overall_ok:
        print("All HTML files load both fonts and contain no legacy patterns.")
        return 0
    print("Migration incomplete — see issues above.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
