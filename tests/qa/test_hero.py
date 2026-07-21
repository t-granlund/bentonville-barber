"""Homepage hero regression tests."""
from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

pytest.importorskip("playwright")
from playwright.sync_api import Page

ROOT = Path(__file__).resolve().parents[2]


class TestHomepageHero:
    def test_hero_uses_static_image_not_video(self, page: Page, server_url: str) -> None:
        page.goto(f"{server_url}/index.html")
        hero_media = page.locator(".hero__media")
        assert hero_media.locator("img").count() == 1
        assert hero_media.locator("video").count() == 0

    def test_hero_image_exists(self, page: Page, server_url: str) -> None:
        page.goto(f"{server_url}/index.html")
        src = page.locator(".hero__media img").get_attribute("src")
        assert src, "Hero image src is missing"
        assert (ROOT / src).exists(), f"Hero image not found on disk: {src}"

    def test_no_old_loop_video_referenced(self, page: Page, server_url: str) -> None:
        page.goto(f"{server_url}/index.html")
        refs: List[str] = page.evaluate(
            """() => Array.from(document.querySelectorAll('video, source'))
                .map(el => el.src || '')
                .filter(u => u.includes('shop-loop'))"""
        )
        assert not refs, f"Old shop-loop video still referenced: {refs}"
