# Multi-Dimensional Analysis

## 1. Security
- **Icon font loading:** Loading Material Symbols from `fonts.googleapis.com` is a third-party dependency. Use `&display=block` and subset `icon_names` to minimize exposure and prevent ligature flash.
- **No JS ripple:** Using pure CSS state layers removes the risk of malicious or buggy ripple scripts and reduces attack surface.
- **Modal drawer:** Static HTML/CSS drawers require JS for open/close behavior; ensure focus is managed and `aria-modal="true"` is set to prevent screen-reader users from escaping the modal unexpectedly.

## 2. Cost
- **Free assets:** Material 3 tokens, Material Symbols, and Roboto are all free under Apache 2.0 / OFL.
- **Font payload:** Full Material Symbols font is ~295 KB; subsetting to only needed icons drops payload to ~1-2 KB. Roboto at 400/500/700 is modest; Roboto Flex variable font can be larger but offers optical-size flexibility.
- **Maintenance cost:** Mapping to official system tokens reduces future redesign cost because updates propagate through CSS variables.

## 3. Implementation complexity
- **Low for static HTML/CSS:** Tokens map cleanly to CSS custom properties. No build step is required.
- **State layers:** Implementable with `::before` pseudo-elements and `opacity` transitions. No JavaScript needed.
- **Class naming overhead:** Author-defined BEM-like classes (`.md-button--filled`, `.md-card--elevated`) must be maintained manually because Material Web does not ship CSS class libraries for M3.
- **Drawer behavior:** Still requires a small amount of JavaScript for toggling `hidden`/`aria-expanded` and focus trapping.

## 4. Stability
- **Material 3 is mature but evolving:** The M3 Expressive update (May 2025) deprecated navigation drawers and legacy medium/large top app bars in favor of flexible app bars and expanded navigation rails.
- **Token versioning:** Material Web tokens are versioned (currently 34.0.21). Pin a version or pull from `latest` and review diffs periodically.
- **Roboto is stable:** Roboto has been a staple Google font for years; variable weights are well supported.

## 5. Optimization
- **Subsetting icons:** Use `icon_names=` to load only the glyphs used on the site.
- **Layered shadows:** Two `box-shadow` declarations per elevation level are more expensive than one; limit elevated elements above the fold and use `will-change: transform` sparingly.
- **Typography:** Use `rem`-based font sizes and relative line heights for accessibility and scaling.
- **Reduced motion:** Wrap transitions in `@media (prefers-reduced-motion: no-preference)`.

## 6. Compatibility
- **Browser support:** Material 3 relies on CSS custom properties, modern layout, and `@media` queries. All evergreen browsers are supported. IE11 is not supported (Material 3 dropped it).
- **Font loading:** `display=swap` or `display=block` improves perceived performance; `display=block` is recommended for icons to avoid showing ligatures before the font loads.
- **Forced colors / Windows High Contrast:** Material Web buttons add a `CanvasText` border in forced-colors mode. Static implementations should test this scenario.

## 7. Maintenance
- **Token drift:** If Google updates a token default value, custom properties make it easy to update globally.
- **Class naming consistency:** Document the mapping between M3 component tokens and your CSS classes (this reference serves that purpose).
- **Accessibility regression:** Manual audits are essential; automated tools miss color-contrast issues over images, icon-only control labels, and focus-indicator visibility.
