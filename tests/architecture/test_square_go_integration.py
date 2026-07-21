"""
Fitness functions for the Square Go / Square Appointments integration.

These tests enforce the architecture decision that the Bentonville Barbershop
static site must use official Square embeds or deep-links and must NOT:
- expose Square credentials,
- call Square APIs directly from the browser, or
- link to untrusted booking domains.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import List, Tuple

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SOURCE_DIRS = [
    PROJECT_ROOT / "src",
    PROJECT_ROOT / "public",
    PROJECT_ROOT / "dist",
    PROJECT_ROOT,
]

# Patterns that should never appear in static source files.
CREDENTIAL_PATTERNS = [
    re.compile(r"sq0idp-[a-zA-Z0-9_-]+", re.IGNORECASE),  # Square OAuth app secret prefix
    re.compile(r"sq0csp-[a-zA-Z0-9_-]+", re.IGNORECASE),  # Square OAuth app secret prefix
    re.compile(r"EAAA[A-Za-z0-9_-]{60,}", re.IGNORECASE),   # Square access token prefix
    re.compile(r"sandbox-[a-zA-Z0-9_-]{20,}", re.IGNORECASE),
    re.compile(r"production-[a-zA-Z0-9_-]{20,}", re.IGNORECASE),
]

# Only these domains are acceptable for booking links/embeds.
ALLOWED_BOOKING_DOMAINS = [
    r"https://[^\s\"']+\.square\.site",
    r"https://squarego\.app",
    r"https://squareup\.com/help",
]

BOOKING_DOMAIN_RE = re.compile(
    "|".join(ALLOWED_BOOKING_DOMAINS),
    re.IGNORECASE,
)


def _source_files() -> List[Path]:
    files: List[Path] = []
    for directory in SOURCE_DIRS:
        if not directory.exists():
            continue
        for ext in (".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".vue", ".css"):
            files.extend(directory.rglob(f"*{ext}"))
    # Deduplicate while preserving order.
    seen: set = set()
    unique: List[Path] = []
    for f in files:
        if f not in seen:
            seen.add(f)
            unique.append(f)
    return unique


@pytest.fixture(scope="module")
def source_files() -> List[Path]:
    return _source_files()


@pytest.fixture(scope="module")
def all_source_text(source_files: List[Path]) -> str:
    parts: List[str] = []
    for path in source_files:
        try:
            parts.append(path.read_text(encoding="utf-8"))
        except UnicodeDecodeError:
            parts.append(path.read_text(encoding="latin-1"))
    return "\n".join(parts)


class TestNoCredentialsExposed:
    """Square credentials must never be checked into static source files."""

    def test_no_square_oauth_secrets(self, all_source_text: str) -> None:
        for pattern in CREDENTIAL_PATTERNS:
            matches = pattern.findall(all_source_text)
            assert not matches, f"Found potential Square credential matching {pattern.pattern!r}: {matches[:3]}"

    def test_no_square_api_call_in_client_code(self, source_files: List[Path]) -> None:
        api_domain = re.compile(r"https?://[^\s\"']*developer\.squareup\.com", re.IGNORECASE)
        offenders: List[Tuple[Path, List[str]]] = []
        for path in source_files:
            text = path.read_text(encoding="utf-8")
            matches = api_domain.findall(text)
            if matches:
                offenders.append((path, matches))
        assert not offenders, (
            "Client-side calls to developer.squareup.com detected; "
            f"Square APIs must not be called from the browser: {offenders}"
        )


class TestBookingLinksAreSafe:
    """Booking links must use HTTPS, trusted Square domains, and safe target attributes."""

    def test_all_external_booking_links_use_https(self, source_files: List[Path]) -> None:
        http_pattern = re.compile(r"http://[^\s\"']*square", re.IGNORECASE)
        offenders: List[Tuple[Path, List[str]]] = []
        for path in source_files:
            text = path.read_text(encoding="utf-8")
            matches = http_pattern.findall(text)
            if matches:
                offenders.append((path, matches))
        assert not offenders, f"Insecure Square links found: {offenders}"

    def test_external_booking_links_have_rel_noopener(self, source_files: List[Path]) -> None:
        offenders: List[Tuple[Path, str]] = []
        for path in source_files:
            text = path.read_text(encoding="utf-8")
            # Find <a> tags whose href points to a Square booking domain and that open in a new tab.
            for match in re.finditer(
                r'<a[^>]+href=["\'](' + BOOKING_DOMAIN_RE.pattern + r')["\'][^>]*>',
                text,
                re.IGNORECASE | re.DOTALL,
            ):
                tag = match.group(0)
                if "target=\"_blank\"" in tag or "target='_blank'" in tag or "target=_blank" in tag:
                    if 'rel="noopener noreferrer"' not in tag and "rel='noopener noreferrer'" not in tag:
                        offenders.append((path, tag))
        assert not offenders, (
            "External Square booking links with target=_blank must include rel=\"noopener noreferrer\": "
            f"{offenders}"
        )


class TestIframeEmbedIsHardened:
    """If an iframe embed is used, it must be configured safely."""

    def test_iframes_have_title(self, source_files: List[Path]) -> None:
        offenders: List[Path] = []
        for path in source_files:
            text = path.read_text(encoding="utf-8")
            for match in re.finditer(r"<iframe[^>]*>", text, re.IGNORECASE | re.DOTALL):
                tag = match.group(0)
                if not re.search(r"\btitle=", tag, re.IGNORECASE):
                    offenders.append(path)
                    break
        assert not offenders, f"iframes must have a title attribute for accessibility: {offenders}"

    def test_booking_iframes_use_allowed_domains(self, source_files: List[Path]) -> None:
        offenders: List[Tuple[Path, str]] = []
        for path in source_files:
            text = path.read_text(encoding="utf-8")
            for match in re.finditer(
                r"<iframe[^>]+src=[\"']([^\"']+)[\"'][^>]*>",
                text,
                re.IGNORECASE | re.DOTALL,
            ):
                src = match.group(1)
                if "square" in src.lower() and not BOOKING_DOMAIN_RE.match(src):
                    offenders.append((path, src))
        assert not offenders, (
            "Square-related iframe src must point to an allowed Square domain: "
            f"{offenders}"
        )
