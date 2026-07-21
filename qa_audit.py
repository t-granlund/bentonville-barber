#!/usr/bin/env python3
"""Run a QA audit on the static site using Playwright."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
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
BREAKPOINTS = [(320, 700), (390, 844), (768, 1024), (1024, 768), (1280, 800)]


def run_audit():
    issues = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for page_name in PAGES:
            url = f"http://localhost:8765/{page_name}"
            for w, h in BREAKPOINTS:
                page = browser.new_page(viewport={"width": w, "height": h})
                console_errors = []
                page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
                page.on("pageerror", lambda err: console_errors.append(str(err)))
                page.goto(url)
                page.wait_for_timeout(700)

                # Horizontal overflow
                scroll_width = page.evaluate("() => document.documentElement.scrollWidth")
                overflow = scroll_width > w
                if overflow:
                    issues.append(f"{page_name} @ {w}x{h}: horizontal overflow ({scroll_width}px > {w}px)")

                # Console errors
                if console_errors:
                    for err in console_errors[:3]:
                        issues.append(f"{page_name} @ {w}x{h}: console error - {err}")

                # Heading hierarchy
                headings = page.evaluate("""() => Array.from(document.querySelectorAll('h1,h2,h3,h4,h5,h6')).map(h => ({level: parseInt(h.tagName[1]), text: h.textContent.trim().slice(0,40)}))""")
                h1s = [h for h in headings if h["level"] == 1]
                if len(h1s) != 1:
                    issues.append(f"{page_name}: found {len(h1s)} h1 elements")
                for i in range(1, len(headings)):
                    if headings[i]["level"] > headings[i - 1]["level"] + 1:
                        issues.append(f"{page_name}: heading skip from h{headings[i-1]['level']} to h{headings[i]['level']}")

                # Missing alt text on informative images
                imgs = page.query_selector_all("img")
                for img in imgs:
                    alt = img.get_attribute("alt")
                    src = img.get_attribute("src") or ""
                    if alt is None and not src.endswith("favicon-32.png") and "favicon.png" not in src:
                        issues.append(f"{page_name}: img missing alt text ({src})")

                # SVGs missing accessible name
                svgs = page.query_selector_all("svg")
                for svg in svgs:
                    if not (svg.get_attribute("aria-label") or svg.get_attribute("aria-labelledby") or svg.query_selector("title")):
                        # inline decorative icons with aria-hidden are OK
                        if svg.get_attribute("aria-hidden") != "true":
                            issues.append(f"{page_name}: svg missing accessible name")

                # Duplicate IDs
                ids = page.evaluate("() => Array.from(document.querySelectorAll('[id]')).map(el => el.id)")
                seen = set()
                for el_id in ids:
                    if el_id in seen:
                        issues.append(f"{page_name}: duplicate id '{el_id}'")
                    seen.add(el_id)

                # Main landmark
                has_main = page.query_selector("main") is not None
                if not has_main:
                    issues.append(f"{page_name}: missing <main> landmark")

                # External links with target blank must have rel noopener noreferrer
                external_links = page.query_selector_all('a[target="_blank"]')
                for link in external_links:
                    rel = link.get_attribute("rel") or ""
                    href = link.get_attribute("href") or ""
                    if "noopener" not in rel or "noreferrer" not in rel:
                        issues.append(f"{page_name}: external link missing rel='noopener noreferrer' ({href})")

                # Local hrefs exist
                local_refs = page.evaluate("""() => Array.from(document.querySelectorAll('a, link, script, img, video, source')).map(el => el.href || el.src || '').filter(u => u && !u.startsWith('http') && !u.startsWith('mailto:') && !u.startsWith('tel:') && !u.startsWith('#'))""")
                for ref in set(local_refs):
                    if ref.startswith("/"):
                        ref = ref[1:]
                    target = ROOT / ref
                    if not target.exists():
                        issues.append(f"{page_name}: missing local reference '{ref}'")

                page.close()
        browser.close()
    return issues


if __name__ == "__main__":
    issues = run_audit()
    print(json.dumps(issues, indent=2))
    print(f"\nTotal issues: {len(issues)}")
