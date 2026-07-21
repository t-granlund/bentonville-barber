# Extract: Material Symbols, Roboto, and WCAG Guidance

## Material Symbols Outlined

**Source:** https://developers.google.com/fonts/docs/material_symbols

### Static font link (default all icons)

```html
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined" rel="stylesheet" />
```

### Subset link (recommended production)

```html
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined&icon_names=home,palette,settings&display=block" rel="stylesheet" />
```

The `&display=block` parameter prevents a flash of unstyled text content (FOUC) showing ligatures before the font loads.

### CSS class

```css
.material-symbols-outlined {
  font-family: 'Material Symbols Outlined';
  font-weight: normal;
  font-style: normal;
  font-size: 24px;
  display: inline-block;
  line-height: 1;
  text-transform: none;
  letter-spacing: normal;
  word-wrap: normal;
  white-space: nowrap;
  direction: ltr;
}
```

### HTML usage

```html
<span class="material-symbols-outlined">arrow_forward</span>
```

Icons are rendered by ligature; use snake_case of the icon name.

## Roboto

**Source:** https://fonts.google.com/specimen/Roboto

Roboto is the canonical typeface for Material 3. Recommended weights for M3: 400, 500, 700.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,400;0,500;0,700;1,400;1,500;1,700&display=swap" rel="stylesheet">
```

## WCAG 2.2 AA highlights

**Sources:**
- SC 2.4.7 Focus Visible — https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html
- SC 2.5.8 Target Size Minimum — https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html

### Target Size Minimum (Level AA)
- Target size for pointer inputs must be at least **24 × 24 CSS pixels**.
- Smaller targets are allowed if a 24 CSS pixel diameter circle centered on the target does not intersect another target.
- The requirement is independent of zoom; authors cannot rely on users zooming in.

### Focus Visible (Level AA)
- Any keyboard-operable UI must have a mode where the keyboard focus indicator is visible.
- The indicator must not be time-limited; it must remain while the element has focus.
- While AA does not specify size/contrast, best practice (and Material 3) is a clearly visible ring.

### Contrast reminders
- SC 1.4.3: normal text 4.5:1, large text 3:1.
- SC 1.4.11: non-text content (icons, borders, UI components) 3:1 against adjacent colors.
