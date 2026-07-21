# Project-Specific Recommendations — Barbershop Static Site

## Current project context
- Static HTML/CSS site with existing custom properties in `css/variables.css` and BEM-style classes in `css/components.css`.
- Existing brand palette: warm cream, brick, mustard, charcoal/ink.
- Existing components: `.btn`, `.card`, `.trust-bar`, `.nav`, `.team-card`, `.review-card`.

## Recommended action items (prioritized)

### P0 — Must do before launch
1. **Adopt M3 token naming in `css/variables.css`.**
   - Map current brand colors to M3 system tokens:
     - `--color-brick` → `--md-sys-color-primary`
     - `--color-mustard` → `--md-sys-color-secondary`
     - `--color-cream` / `--color-cream-warm` → `--md-sys-color-surface`, `--md-sys-color-surface-container-low`, etc.
     - `--color-ink` → `--md-sys-color-on-surface`
   - Keep existing semantic aliases as fallbacks if needed, but primary reference should be M3 tokens.

2. **Refactor buttons to M3 variants.**
   - Rename existing `.btn--primary` → `.md-button--filled`
   - Add `.md-button--outlined` and `.md-button--text` for secondary actions.
   - Ensure minimum height of 40px, padding inline 24px, corner radius `9999px`.
   - Add CSS-only state layers and focus rings.

3. **Add `aria-label` to all icon-only controls.**
   - `.nav__toggle` currently has no accessible name. Add `aria-label="Open navigation menu"`.
   - Any social/footer icon links must also have accessible names.

4. **Ensure target size for mobile nav toggle.**
   - Current `.nav__toggle` padding is `var(--space-sm)` (0.5rem). Verify the rendered hit area is at least 24×24px; 48×48px is recommended.

5. **Fix focus indicators.**
   - Many existing focus styles only change `background-color`/`color`. Add a visible outline or box-shadow ring for keyboard focus.
   - Use `--md-sys-color-secondary` with 3px thickness and 2px offset.

### P1 — Strongly recommended
6. **Convert service-duration and trust-bar badges to M3 assist chips.**
   - Replace `.card__duration` and `.trust-bar__value`/`.trust-bar__label` spans with `.md-chip.md-chip--assist`.
   - Height 32px, corner radius `--md-sys-shape-corner-small` (8px).
   - Use `schedule` or `star` Material Symbols icons where appropriate.

7. **Convert cards to M3 elevated/filled/outlined cards.**
   - `.card` → `.md-card.md-card--elevated` or `.md-card--filled`.
   - Corner radius `--md-sys-shape-corner-medium` (12px).
   - Use `surface-container-*` backgrounds, not opaque `rgba()` tints.

8. **Update top app bar.**
   - Refactor `.header` / `.nav` to `.md-app-bar.md-app-bar--small`.
   - Height 64px, background `--md-sys-color-surface`, on-scroll background `--md-sys-color-surface-container` with elevation level2.
   - Use a 24px Material Symbols menu icon for the hamburger.

9. **Subset Material Symbols.**
   - Identify every icon used across the site and load only those via `icon_names=`. Add `&display=block`.

### P2 — Polish / future-proofing
10. **Add dark theme support.**
    - Define a `[data-theme="dark"]` or `@media (prefers-color-scheme: dark)` block that reassigns `--md-sys-color-*` values.

11. **Audit with axe / Lighthouse / manual keyboard navigation.**
    - Check contrast for text over hero images and team-card gradients.
    - Verify focus order through the modal drawer.
    - Confirm all interactive elements are reachable and visibly focused.

12. **Respect reduced motion.**
    - Wrap card lift, button hover transforms, and state-layer transitions in `@media (prefers-reduced-motion: no-preference)`.

## Mapping of existing classes to M3 classes (suggested)

| Existing class | Suggested M3-aligned class | Notes |
|---|---|---|
| `.btn` | `.md-button` | Base button |
| `.btn--primary` | `.md-button--filled` | Primary CTA |
| `.btn--secondary` | `.md-button--outlined` | Dark variant → outlined |
| `.btn--ghost` | `.md-button--text` | Ghost → text button |
| `.card` | `.md-card.md-card--elevated` | Default card |
| `.card__duration` | `.md-chip.md-chip--assist` | Service duration tag |
| `.trust-bar__value` + `.trust-bar__label` | `.md-chip.md-chip--assist` | Trust metrics |
| `.header` / `.nav` | `.md-app-bar.md-app-bar--small` | Sticky header |
| `.nav__toggle` | `.md-icon-button` (icon-button in app bar) | Hamburger |
| `.nav__links` (mobile) | `.md-nav-drawer__list` | Modal drawer |

## File update plan
1. `css/variables.css` — add M3 token custom properties; keep brand aliases for one release.
2. `css/components.css` — refactor buttons, cards, chips, app bar, drawer to M3 patterns.
3. All `.html` files — update class names and add icon markup / `aria-label`s.
4. Add Material Symbols and Roboto `<link>` tags to `<head>` of every page (or a shared include).
