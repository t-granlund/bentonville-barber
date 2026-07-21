# Bentonville Barber Company — Static Website Mock-up Plan

**Project folder:** `/Users/tygranlund/dev/Bentonville Barbershop website mock-up`  
**Goal:** Build a best-in-class, brand-immersive static website mock-up that opens directly from the folder in any browser and can be shown today at a haircut appointment. No backend, no build step, no API credentials.

---

## 1. Scope

### In scope
- Single-page marketing site (`index.html`) plus lightweight supporting pages.
- Brand expression: vintage crest, black/gold/earth-tone palette, local Bentonville/NWA pride.
- Sections: hero, trust bar, about/welcome, services, team, reviews, merch showcase, booking CTA, location/hours, footer.
- Booking integration via official Square Appointments deep-link (primary) and optional iframe embed on a dedicated page.
- Self-contained assets: logo, FPO team/shop/merch images, static map.
- WCAG 2.2 AA accessibility, mobile-first responsive layout, fast load.
- Fitness-function tests already in `tests/architecture/test_square_go_integration.py`.
- A local Dolt content database (`dolt/`) for goals, judges, content, and assets.

### Out of scope
- Server backend, CMS, or database at runtime.
- Square API integration (no OAuth, no server calls).
- E-commerce checkout for merch (mock-up only).
- Real-time availability or staff scheduling.
- Form backend (use `mailto:` or placeholder; if a real form is needed, use a no-code form service and document it).

---

## 2. Sitemap

| Page | Purpose |
|------|---------|
| `index.html` | Home: all primary sections, main booking CTA. |
| `services.html` | Detailed service menu with prices, durations, and add-ons. |
| `team.html` | Barber profiles and vibe cards. |
| `reviews.html` | Expanded customer review showcase. |
| `booking.html` | Dedicated booking page: prominent deep-link + optional Square iframe. |
| `location.html` | Address, static map, hours, parking directions, nearby landmarks. |
| `privacy.html` | Privacy policy placeholder for Square/tracking compliance. |
| `404.html` | Friendly error page with link back home. |

---

## 3. File Structure

```
/Users/tygranlund/dev/Bentonville Barbershop website mock-up/
├── index.html
├── services.html
├── team.html
├── reviews.html
├── booking.html
├── location.html
├── privacy.html
├── 404.html
├── css/
│   ├── variables.css          # design tokens
│   ├── base.css               # reset, typography, utilities
│   ├── components.css         # nav, cards, buttons, hero, footer
│   └── pages.css              # page-specific tweaks
├── js/
│   ├── main.js                # nav, scroll, mobile menu, year
│   ├── reviews.js             # review data render + carousel
│   └── booking.js             # booking CTA tracking (no API calls)
├── assets/
│   ├── images/
│   │   ├── logo.png           # self-hosted crest logo
│   │   ├── shop-exterior.jpg  # FPO
│   │   ├── team/
│   │   │   ├── victor.jpg     # FPO
│   │   │   ├── drew.jpg       # FPO
│   │   │   ├── daniel.jpg     # FPO
│   │   │   ├── john.jpg       # FPO
│   │   │   ├── jonny.jpg      # FPO
│   │   │   └── ernie.jpg      # FPO
│   │   ├── merch/
│   │   │   ├── hat.jpg        # FPO
│   │   │   └── shirt.jpg      # FPO
│   │   └── location/
│   │       └── downtown-map.png  # static map screenshot
│   └── fonts/                 # system fonts only for same-day demo
├── tests/
│   └── architecture/
│       └── test_square_go_integration.py
├── dolt/
│   ├── schema.sql
│   ├── seed.sql
│   └── README.md
├── docs/
│   └── adr/
│       └── 0001-square-go-booking-integration.md
└── PLAN.md
```

---

## 4. Design Tokens

### Colors
| Token | Hex | Usage |
|-------|-----|-------|
| `--color-ink` | `#1F1A17` | Primary text, dark backgrounds. |
| `--color-charcoal` | `#141414` | Deep black sections. |
| `--color-bentonville-brick` | `#A44A3F` | Accent/heritage red. |
| `--color-ozark-forest` | `#2A4B3A` | Accent/nature green. |
| `--color-forge-amber` | `#C18A3A` | Primary CTA, link emphasis. |
| `--color-classic-gold` | `#C19B5F` | Logo gold, premium highlights. |
| `--color-cream` | `#FAF6F0` | Page background. |
| `--color-oat` | `#EFEBE3` | Card backgrounds. |
| `--color-stone` | `#8A817C` | Muted text, borders. |
| `--color-white` | `#FFFFFF` | Light text on dark. |

### Typography
| Token | Value | Usage |
|-------|-------|-------|
| `--font-display` | `Cormorant Garamond, Georgia, serif` | Headings, logo wordmark. |
| `--font-body` | `Inter, system-ui, sans-serif` | Body, buttons, nav. |
| `--text-h1` | `clamp(2.5rem, 6vw, 4.5rem)` | Hero headline. |
| `--text-h2` | `clamp(2rem, 4vw, 3rem)` | Section titles. |
| `--text-body` | `1rem / 1.6` | Paragraphs. |
| `--text-small` | `0.875rem` | Captions, meta. |

### Spacing & Effects
| Token | Value |
|-------|-------|
| `--space-xs` | `0.25rem` |
| `--space-sm` | `0.5rem` |
| `--space-md` | `1rem` |
| `--space-lg` | `1.5rem` |
| `--space-xl` | `2rem` |
| `--space-2xl` | `3rem` |
| `--space-3xl` | `4rem` |
| `--radius-sm` | `4px` |
| `--radius-md` | `8px` |
| `--radius-lg` | `16px` |
| `--shadow-sm` | `0 2px 8px rgba(31, 26, 23, 0.08)` |
| `--shadow-md` | `0 8px 24px rgba(31, 26, 23, 0.12)` |

---

## 5. Content Sections

### Header / Nav
- Sticky, transparent-to-solid on scroll.
- Logo crest + wordmark.
- Links: Home, Services, Team, Reviews, Merch, Booking, Location.
- Primary CTA: "Book Now" button (always visible on mobile).
- Skip-to-content link for accessibility.

### Hero
- Full-width background image or textured black/gold gradient.
- Headline: "Heritage Cuts. Downtown Bentonville."
- Subhead: "Premium barbering at 113 W Central Ave — walk-ins welcome, appointments recommended."
- Trust bar: "4.9★ 175 Google Reviews" + "6 Barbers" + "Mon–Sat".
- CTA: "Book an Appointment" + "View Services".

### About / Welcome
- Relocated April 2026 to 2nd floor downtown space.
- Close to Walton 5&10 and Crystal Bridges.
- Parking behind the building.
- Tone: hometown barbershop, local vibes, professional service.

### Services
- Cards with service name, price, duration, short description.
- Categories: Cuts, Beards, Kids, Add-ons.
- Link to full `services.html`.

### Team
- Photo placeholder + name + role/vibe tag.
- Staff: Victor Rubio, Drew, Daniel D, John (@barberjohnboy), Jonny, Ernie Herrera.
- Link to `team.html`.

### Reviews
- 4.9/5 star summary.
- 3–6 rotating review cards with real quotes.
- Link to `reviews.html`.

### Merch
- "Coming soon" / showcase hats and shirts.
- CTA: "Ask your barber" or placeholder newsletter form.

### Booking CTA
- Big section with "Book Now" deep-link.
- Optional iframe embed preview (configurable).
- Reassurance: "Book through Square — secure & trusted."

### Location / Hours
- Address, phone `(479) 268-4022`, email `viccutsllc@gmail.com`.
- Hours table.
- Parking note, nearby landmarks.
- Static map image.

### Footer
- Logo, social links (Instagram @bentonvillebarbercompany, Facebook).
- Quick links, hours, contact.
- Copyright, privacy link.

---

## 6. Data / Content Sources

| Content | Source | Local Storage |
|---------|--------|---------------|
| Business info, hours, phone, email | Web-puppy business report | `dolt/content` table, hard-coded in HTML |
| Logo | `https://www.bentonvillebarbercompany.com/uploads/.../BENTONVILLE_1680141085.png` | `assets/images/logo.png` |
| Services & pricing | Web-puppy business report | `dolt/content` table, hard-coded in HTML/JSON |
| Staff names | Web-puppy business report | `dolt/content` table, `team.html` |
| Review quotes & rating | Web-puppy Google reviews summary | `dolt/content` table, `reviews.js` |
| Location/parking/landmarks | Web-puppy business report + public knowledge | `location.html` |
| Merch images | None official; use FPO placeholders | `assets/images/merch/` |
| Map | Static screenshot / public map embed without API key | `assets/images/location/downtown-map.png` |

---

## 7. Booking Integration Approach

**Decision:** Use the official Square Appointments deep-link as the primary booking path. Iframe embed is an acceptable alternative on `booking.html` if preferred.

### Deep-link (primary)
- URL: `https://www.bentonvillebarbercompany.com/s/appointments` (existing Square Online booking page).
- CTA buttons across site link to this URL.
- All links open in a new tab with `target="_blank" rel="noopener noreferrer"`.
- Pros: simplest, mobile-friendly, no iframe issues, official Square domain.
- Cons: customer leaves marketing domain briefly.

### Iframe embed (optional on `booking.html`)
- Use only an iframe generated from Square Dashboard.
- Required attributes: `title`, `loading="lazy"`, `sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-payment"`, `allow="payment"`.
- Ensure mobile scroll behavior is tested.

### No-API rule
- Do **not** call `developer.squareup.com` from the browser.
- Do **not** embed Square OAuth tokens, application secrets, or access tokens.
- See ADR 0001 and `tests/architecture/test_square_go_integration.py`.

---

## 8. Security Rules

1. **No credentials in source.** Square OAuth secrets (`sq0idp-*`, `sq0csp-*`, `EAAA*`, `sandbox-*`) are forbidden in HTML/JS/CSS.
2. **No client-side Square API calls.** Never call `developer.squareup.com` from JavaScript.
3. **HTTPS only.** All external links use `https://`.
4. **Safe external links.** Any `target="_blank"` link gets `rel="noopener noreferrer"`.
5. **Hardened iframes.** If used, iframes must have `title`, descriptive `sandbox`, and `allow` attributes.
6. **No secrets in commits.** Dolt repo and Git repo should exclude credentials.
7. **Forms.** No real backend; any contact form is a placeholder or uses a documented third-party service.

---

## 9. Accessibility Checklist

- [ ] Semantic HTML5: `header`, `nav`, `main`, `section`, `article`, `footer`.
- [ ] Skip-to-content link visible on focus.
- [ ] Color contrast ≥ 4.5:1 for body text, ≥ 3:1 for large text/UI components.
- [ ] Focus indicators visible on all interactive elements.
- [ ] Keyboard navigable menu and carousels.
- [ ] Alt text on all informative images; decorative images marked `alt=""`.
- [ ] `aria-label` on icon-only buttons/links.
- [ ] Form inputs have associated `<label>` elements.
- [ ] Touch targets ≥ 44×44px (minimum 24×24px).
- [ ] Respect `prefers-reduced-motion` for animations.
- [ ] Logical heading hierarchy (h1 → h2 → h3).
- [ ] Language declared: `<html lang="en">`.

---

## 10. Phased Execution Steps

### Phase 1 — Foundation (≈30 min)
1. Create folder structure (`css/`, `js/`, `assets/images/...`).
2. Download logo and save to `assets/images/logo.png`.
3. Create `css/variables.css`, `css/base.css`, `css/components.css`.
4. Build `index.html` semantic shell with skip link, sticky nav, and empty sections.

### Phase 2 — Core Content (≈60 min)
1. Hero with trust bar and CTAs.
2. About / welcome section.
3. Service cards populated from research pricing.
4. Team profile cards (FPO photos).
5. Reviews carousel with real quotes.
6. Merch showcase with FPO products.

### Phase 3 — Booking & Local (≈30 min)
1. Booking CTA section and `booking.html`.
2. `location.html` with hours, contact, parking, static map.
3. Footer with social/contact links.
4. `privacy.html` placeholder.
5. `404.html`.

### Phase 4 — Polish & QA (≈30 min)
1. Responsive pass (mobile-first, breakpoints at 640px, 768px, 1024px).
2. Accessibility pass against checklist.
3. Run `pytest tests/architecture/test_square_go_integration.py`.
4. Open `index.html` directly from folder in Chrome/Safari/Firefox.
5. Smoke-test booking deep-link and mobile nav.

**Total estimated time:** ≈2.5 hours for a same-day demo-ready static mock-up.
