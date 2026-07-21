"""Cross-page rendering and structural QA via Playwright."""
from __future__ import annotations

import urllib.parse
from pathlib import Path
from typing import List

import pytest

PAGES = [
    "index.html",
    "services.html",
    "team.html",
    "gallery.html",
    "reviews.html",
    "merch.html",
    "booking.html",
    "location.html",
    "privacy.html",
    "404.html",
]
BREAKPOINTS = [(320, 700), (390, 844), (768, 1024), (1024, 768), (1280, 800)]
ROOT = Path(__file__).resolve().parents[2]


pytest.importorskip("playwright")
from playwright.sync_api import Page


class TestRendering:
    @pytest.mark.parametrize("page_name", PAGES)
    @pytest.mark.parametrize("width,height", BREAKPOINTS)
    def test_no_horizontal_overflow(self, page: Page, server_url: str, page_name: str, width: int, height: int) -> None:
        page.set_viewport_size({"width": width, "height": height})
        page.goto(f"{server_url}/{page_name}")
        page.wait_for_timeout(400)
        scroll_width = page.evaluate("() => document.documentElement.scrollWidth")
        assert scroll_width <= width, f"{page_name} @ {width}x{height}: overflow {scroll_width}px > {width}px"

    @pytest.mark.parametrize("page_name", PAGES)
    def test_no_console_errors(self, page: Page, server_url: str, page_name: str) -> None:
        errors: List[str] = []
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.set_viewport_size({"width": 1280, "height": 800})
        page.goto(f"{server_url}/{page_name}")
        page.wait_for_timeout(400)
        assert not errors, f"{page_name} console errors: {errors}"

    @pytest.mark.parametrize("page_name", PAGES)
    def test_heading_hierarchy(self, page: Page, server_url: str, page_name: str) -> None:
        page.goto(f"{server_url}/{page_name}")
        headings = page.evaluate(
            """() => Array.from(document.querySelectorAll('h1,h2,h3,h4,h5,h6')).map(h => parseInt(h.tagName[1]))"""
        )
        h1s = [h for h in headings if h == 1]
        assert len(h1s) == 1, f"{page_name}: expected 1 h1, got {len(h1s)}"
        for i in range(1, len(headings)):
            assert headings[i] <= headings[i - 1] + 1, (
                f"{page_name}: heading skip h{headings[i-1]} -> h{headings[i]}"
            )

    @pytest.mark.parametrize("page_name", PAGES)
    def test_local_references_exist(self, page: Page, server_url: str, page_name: str) -> None:
        page.goto(f"{server_url}/{page_name}")
        refs = page.evaluate(
            """() => Array.from(document.querySelectorAll('a, link, script, img, video, source'))
                .map(el => el.href || el.src || '')
                .filter(u => u && !u.startsWith('http') && !u.startsWith('mailto:') && !u.startsWith('tel:') && !u.includes('#'))"""
        )
        missing = []
        for ref in set(refs):
            parsed = urllib.parse.urlparse(ref)
            path = parsed.path.lstrip("/")
            if not (ROOT / path).exists():
                missing.append(path)
        assert not missing, f"{page_name}: missing local refs {missing}"

    @pytest.mark.parametrize("page_name", PAGES)
    def test_external_links_safe(self, page: Page, server_url: str, page_name: str) -> None:
        page.goto(f"{server_url}/{page_name}")
        links = page.query_selector_all('a[target="_blank"]')
        for link in links:
            rel = link.get_attribute("rel") or ""
            assert "noopener" in rel and "noreferrer" in rel, (
                f"{page_name}: external link missing rel=noopener noreferrer"
            )


class TestMobileNav:
    def test_toggle_opens_menu(self, page: Page, server_url: str) -> None:
        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(f"{server_url}/index.html")
        toggle = page.locator(".js-nav-toggle")
        if not toggle.is_visible():
            pytest.skip("Hamburger not shown at desktop viewport")
        menu = page.locator(".js-nav-menu")
        toggle.click()
        classes = menu.get_attribute("class") or ""
        assert "is-open" in classes
