"""Light/dark mode and theme-toggle tests."""
from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("playwright")
from playwright.sync_api import Page, expect

ROOT = Path(__file__).resolve().parents[2]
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


def _rgb_is_dark(rgb: str) -> bool:
    """Rough check that an rgb() string is closer to black than white."""
    values = [int(v) for v in rgb.strip("rgb() ").split(",")]
    luminance = 0.299 * values[0] + 0.587 * values[1] + 0.114 * values[2]
    return luminance < 128


class TestThemeInfrastructure:
    def test_css_has_dark_mode_tokens(self) -> None:
        css = (ROOT / "css" / "variables.css").read_text()
        assert "html[data-theme=\"dark\"]" in css, "Manual dark data attribute not defined"
        assert "prefers-color-scheme: dark" in css, "System dark media query not defined"

    def test_theme_script_exists(self) -> None:
        assert (ROOT / "js" / "theme-toggle.js").exists()

    @pytest.mark.parametrize("page_name", PAGES)
    def test_theme_toggle_present(self, page: Page, server_url: str, page_name: str) -> None:
        page.goto(f"{server_url}/{page_name}")
        toggle = page.locator(".js-theme-toggle")
        expect(toggle).to_be_visible()
        script = page.locator('script[src="js/theme-toggle.js"]')
        assert script.count() == 1, f"theme-toggle.js not loaded on {page_name}"


class TestThemeSwitching:
    def test_system_dark_mode_changes_background(self, page: Page, server_url: str) -> None:
        page.emulate_media(color_scheme="light")
        page.goto(f"{server_url}/index.html")
        page.wait_for_timeout(300)
        light_bg = page.evaluate("() => getComputedStyle(document.body).backgroundColor")

        page.emulate_media(color_scheme="dark")
        page.goto(f"{server_url}/index.html")
        page.wait_for_timeout(300)
        dark_bg = page.evaluate("() => getComputedStyle(document.body).backgroundColor")

        assert light_bg != dark_bg, "Body background did not change between light and dark mode"
        assert _rgb_is_dark(dark_bg), "Dark mode body background is not dark"
        assert not _rgb_is_dark(light_bg), "Light mode body background is not light"

    def test_toggle_button_switches_theme(self, page: Page, server_url: str) -> None:
        page.emulate_media(color_scheme="light")
        page.goto(f"{server_url}/index.html")
        page.wait_for_timeout(300)
        bg_before = page.evaluate("() => getComputedStyle(document.body).backgroundColor")

        page.locator(".js-theme-toggle").click()
        page.wait_for_timeout(300)
        bg_after = page.evaluate("() => getComputedStyle(document.body).backgroundColor")

        assert bg_before != bg_after, "Toggle did not change background color"
        assert _rgb_is_dark(bg_after), "Toggle did not switch to a dark background"

        # toggling again should return to the light palette
        page.locator(".js-theme-toggle").click()
        page.wait_for_timeout(300)
        bg_final = page.evaluate("() => getComputedStyle(document.body).backgroundColor")
        assert bg_final == bg_before, "Second toggle did not restore original background"
