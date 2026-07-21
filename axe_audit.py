#!/usr/bin/env python3
"""Run axe-core accessibility checks via Playwright."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json

AXE_JS = Path('/tmp/axe-run/node_modules/axe-core/axe.min.js').read_text()
PAGES = [
    'index.html', 'services.html', 'team.html', 'reviews.html',
    'merch.html', 'booking.html', 'location.html', 'privacy.html', '404.html'
]


def run_axe():
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1280, 'height': 800})
        for name in PAGES:
            page.goto(f'http://localhost:8765/{name}')
            page.wait_for_timeout(500)
            page.evaluate(AXE_JS)
            res = page.evaluate("""() => {
                return new Promise((resolve, reject) => {
                    axe.run((err, results) => {
                        if (err) reject(err);
                        else resolve({
                            violations: results.violations.map(v => ({
                                id: v.id,
                                impact: v.impact,
                                description: v.description,
                                nodes: v.nodes.length
                            })),
                            incomplete: results.incomplete.map(i => i.id)
                        });
                    });
                });
            }""")
            results[name] = res
        browser.close()
    return results


if __name__ == '__main__':
    results = run_axe()
    print(json.dumps(results, indent=2))
