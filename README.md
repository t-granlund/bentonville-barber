# Bentonville Barber Company — Website Mock-up

A local, self-contained static website redesign mock-up for **Bentonville Barber Company** at 113 W Central Ave, Bentonville, AR. Built to be opened directly from this folder in any browser.

## How to view

Open `index.html` directly:

```bash
open "/Users/tygranlund/dev/Bentonville Barbershop website mock-up/index.html"
```

Or serve locally:

```bash
cd "/Users/tygranlund/dev/Bentonville Barbershop website mock-up"
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.

## What's inside

- `index.html` — homepage with hero video, about, services, team, reviews, merch, booking CTA, hours, location
- `services.html` — full service menu with prices and durations
- `team.html` — all six barbers with real action portraits
- `reviews.html` — customer review showcase over the shop's brick wall
- `merch.html` — hats, shirts, and gear mock-up
- `booking.html` — booking options and deep-link to Square
- `location.html` — address, parking, hours, interior photo, and map
- `privacy.html` / `404.html` — legal/error pages
- `css/` — design tokens, reset, components, page styles
- `js/main.js` — mobile nav, current-page highlight, reduced-motion video handling
- `assets/images/photos/` — real shop photos from `Photos-and-video/`
- `assets/images/team/` — real barber action portraits
- `assets/images/video/` — short interior loop + poster frame
- `assets/images/merch/` — branded SVG merch placeholders
- `dolt/` — version-controlled content/goals/judges/assets database
- `tests/architecture/` — Square integration fitness functions
- `tests/qa/` — Playwright rendering, structure, and axe-core accessibility tests

## Design approach

The look and feel were rebuilt around the real photos and video:

- Warm, heritage palette inspired by exposed brick, leather chairs, and patterned capes
- Dark hero with an ambient interior video loop
- Real barber portraits on team cards
- Brick wall texture behind reviews
- Clean, readable typography using system fonts

## SEO & performance

- **Open Graph + Twitter Card meta tags** on every page for rich social sharing previews
- **JSON-LD structured data** (HairSalon schema) on every page — name, address, hours, geo, aggregate rating
- **Canonical link tags** to prevent duplicate-content issues
- **`sitemap.xml`** and **`robots.txt`** for crawl coverage
- **`loading="lazy"`** on all below-the-fold images to defer offscreen loads
- SVG icons on the booking page (calendar, phone, walk-in) — no icon font needed

## Booking integration

Booking links point to the official Square Appointments page. No Square API keys or client-side API calls are used.

## Accessibility

- Semantic HTML5 and heading hierarchy
- Skip-to-content link
- Keyboard focus indicators
- `aria-label` / `role="img"` on icon-only and star elements
- Mobile menu hidden from AT when collapsed via `visibility:hidden`
- Reduced-motion users get a paused video fallback

## Running QA

```bash
uv run --with pytest --with playwright pytest tests/qa tests/architecture -v
```

This runs 97 checks across 9 pages and 5 breakpoints, plus axe-core WCAG 2 AA scans.

## Notes

- iPhone source photos in `Photos-and-video/` are MPO (Multi-Picture Object) containers. The Vision LLM rejects the `image/mpo` MIME type, so `convert_mpo_photos.py` produces plain-JPEG copies in `Photos-and-video/converted/` for image analysis. `process_assets.py` already handles MPOs when generating web assets.
- Team photo-to-name assignments are best-guess for the mock-up; confirm with the shop before going live.
- Merch images are placeholders until official product photography is available.
- The Square booking URL is live and will open in a new tab.
- JSON-LD geo coordinates are approximate (downtown Bentonville square); update with exact coordinates before launch.
