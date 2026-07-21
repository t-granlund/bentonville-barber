"""Accessibility QA using axe-core injected via Playwright."""
from __future__ import annotations

from pathlib import Path

import pytest

PAGES = [
    "index.html",
    "services.html",
    "team.html",
    "reviews.html",
    "merch.html",
    "booking.html",
    "location.html",
    "privacy.html",
    "404.html",
]
AXE_JS = Path('/tmp/axe-run/node_modules/axe-core/axe.min.js').read_text()

pytest.importorskip("playwright")
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        yield p.chromium.launch()


@pytest.fixture
def page(browser):
    p = browser.new_page(viewport={"width": 1280, "height": 800})
    yield p
    p.close()


@pytest.mark.parametrize("page_name", PAGES)
def test_axe_zero_violations(page, server_url: str, page_name: str) -> None:
    page.goto(f"{server_url}/{page_name}")
    page.wait_for_timeout(500)
    page.evaluate(AXE_JS)
    result = page.evaluate(
        """() => {
            return new Promise((resolve, reject) => {
                axe.run({ runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag2aaa','wcag21a','wcag21aa','wcag21aaa'] } }, (err, results) => {
                    if (err) reject(err);
                    else resolve({
                        violations: results.violations.map(v => v.id),
                        incomplete: results.incomplete.map(i => i.id)
                    });
                });
            });
        }"""
    )
    violations = result["violations"]
    assert not violations, f"{page_name} axe violations: {violations}"
