# ADR 0001: Square Go Booking Integration for Bentonville Barbershop Static Site

## Status

Accepted

## Context and Problem Statement

Bentonville Barbershop uses Square Go / Square Appointments as its booking platform. The project is a static HTML/CSS/JS marketing site with no backend. We need a low-friction way for customers to book appointments directly from the site without exposing credentials, violating Square's terms, or building unnecessary infrastructure.

The key constraint is that the site is **static** — it cannot securely hold OAuth tokens or make server-side Square API calls.

## Decision Drivers

- Minimal friction for customers to book an appointment.
- No backend required (static site constraint).
- No exposure of Square credentials or OAuth tokens in client-side code.
- Low maintenance and dependency on Square's officially supported channels.
- Mobile-friendly and responsive.
- Cost-effective (avoid hosting a proxy server).

## Considered Options

### Option A: Square Appointments iframe/widget embed (official)
Paste the generated iframe or widget code from Square Dashboard into the static page.

**Pros:**
- Officially supported by Square.
- Customer completes the entire booking flow without leaving the page.
- No authentication or backend required.

**Cons:**
- iframe height/width and scrolling can be tricky on mobile.
- Visual styling limited to what Square's widget allows.
- Dependent on Square's embed code remaining stable.

### Option B: Square Appointments booking button / deep-link (official)
Add a prominent button or link that opens the Square-hosted booking page in a new tab.

**Pros:**
- Easiest to implement and maintain.
- No iframe quirks; works perfectly on mobile.
- Full Square booking experience on a trusted domain.

**Cons:**
- Customer leaves the marketing site (though new tab mitigates this).
- Less visually integrated than an inline widget.

### Option C: Square Bookings API via a server-side proxy
Build a small backend that calls Square's authenticated Bookings API and serves data to the static site.

**Pros:**
- Fully custom booking UI and service catalog.
- Can fetch real availability.

**Cons:**
- Requires a backend, OAuth token management, hosting, and ongoing maintenance.
- Violates the static-site constraint.
- Adds cost and security risk (token storage, rate limits, CORS proxying).

### Option D: Reverse-engineer Square Go / Appointments internal endpoints
Attempt to call undocumented internal endpoints from the browser.

**Pros:**
- None worth considering.

**Cons:**
- Violates Square's Terms of Service.
- Fragile and likely to break without warning.
- No authentication means likely blocked by CORS or rate limits.
- Security and legal risk.

## Decision Outcome

**Chosen: Option B (booking button / deep-link) as the primary integration, with Option A (iframe embed) as an acceptable alternative if the barbershop prefers an inline booking experience.**

Rationale:
- The site is static, so any solution requiring OAuth or a backend is immediately disqualified.
- The booking button is the simplest, most reliable, and most maintainable path.
- It avoids iframe UX pitfalls (scrolling, mobile layout, accessibility).
- It keeps all payment/booking logic on Square's trusted domain.

## Consequences

### Good
- Zero backend infrastructure.
- No credential exposure.
- Fast to implement and update.
- Officially supported by Square.
- Excellent mobile experience.

### Bad
- Customer temporarily leaves the marketing domain.
- Cannot customize the booking UI beyond Square's hosted page.
- Deep-link URL must be copied from the Square Dashboard and updated if the slug changes.

### Neutral
- Booking analytics must be tracked via link-click events and Square's own reporting, not via server logs.

## STRIDE Security Analysis

| Threat | Component | Risk | Mitigation |
|--------|-----------|------|------------|
| Spoofing | Booking link | Medium — attacker could replace link with a phishing page. | Keep booking URL in a single, version-controlled config; validate link in tests; use HTTPS only; educate staff not to share unofficial links. |
| Tampering | Static HTML/iframe embed | Low — static files served from trusted host; iframe content is on Square's origin and cannot be tampered with by the marketing site. | Use integrity attributes if Square provides a JS SDK; otherwise rely on HTTPS and host security. |
| Repudiation | Booking transactions | Low — bookings happen on Square's domain; Square provides transaction logs and receipts. | Do not attempt to record bookings on the static site; rely on Square's audit trail. |
| Information Disclosure | Client-side code | Low — no API keys, OAuth tokens, or customer data stored in the site. | Fitness functions scan for Square API keys/secrets and `developer.squareup.com` API calls. |
| Denial of Service | Booking link / widget | Low — availability depends on Square's hosted service; marketing site itself cannot impact Square. | Provide fallback contact information (phone, walk-in) if the booking page is unreachable. |
| Elevation of Privilege | Static site | None — no authentication or authorization logic on the static site. | N/A |

## Fitness Functions

See `tests/architecture/test_square_go_integration.py`.

Automated checks ensure:
1. No Square OAuth tokens, API keys, or application secrets exist in static source files.
2. Booking links use HTTPS and point to known Square domains (`*.square.site`, `squarego.app`).
3. External booking links include `rel="noopener noreferrer"`.
4. iframe embeds (if used) declare `sandbox`, `allow="payment"`, and a descriptive `title`.
5. No direct client-side calls to `developer.squareup.com` are made from HTML/JS.

## Research References

- Square Go help: https://squareup.com/help/us/en/article/8025-get-started-with-square-go
- Square Go consumer site: https://squarego.app/
- Square Appointments online booking setup: https://squareup.com/help/us/en/article/5355-set-up-online-booking-with-square-appointments
- Invite customers to book online: https://squareup.com/help/us/en/article/5399-invite-customers-to-book-online
- Customize Square Online booking site: https://squareup.com/help/us/en/article/7243-customize-your-square-online-booking-site
- Bookings through Instagram/Facebook: https://squareup.com/help/us/en/article/7389-receive-appointment-bookings-through-instagram-facebook
- Reserve with Google: https://squareup.com/help/us/en/article/6567-set-up-reserve-with-google
- Square Developer — Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Developer — Bookings API Guide: https://developer.squareup.com/docs/bookings-api/what-it-is
- Square Seller Community — embed widget: https://community.squareup.com/t5/Appointments-Bookings/Embed-the-Appointments-Booking-Widget-on-your-Website/m-p/35243
