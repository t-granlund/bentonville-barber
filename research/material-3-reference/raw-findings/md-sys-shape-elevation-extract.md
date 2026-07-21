# Extract: Material 3 Shape & Elevation Tokens

**Sources:**
- Shape: https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-sys-shape.scss
- Elevation levels: https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-sys-elevation.scss
- Shadow math: https://raw.githubusercontent.com/material-components/material-web/main/elevation/internal/_elevation.scss

**Retrieved:** 2026-07-20  
**Design system:** Google Material 3 — Version: 34.0.21

## Shape tokens

```scss
$corner-value-extra-extra-large: 48px;
$corner-value-extra-large: 28px;
$corner-value-extra-large-increased: 32px;
$corner-value-extra-small: 4px;
$corner-value-large: 16px;
$corner-value-large-increased: 20px;
$corner-value-medium: 12px;
$corner-value-none: 0px;
$corner-value-small: 8px;

$corner-extra-extra-large: 48px;
$corner-extra-large: 28px;
$corner-extra-large-increased: 32px;
$corner-extra-large-top: 28px 28px 0px 0px;
$corner-extra-small: 4px;
$corner-extra-small-top: 4px 4px 0px 0px;
$corner-full: 9999px;        // Badges, buttons, icon buttons, sliders, switches, search bar
$corner-large: 16px;
$corner-large-increased: 20px;
$corner-large-end: 0px 16px 16px 0px;
$corner-large-start: 16px 0px 0px 16px;
$corner-large-top: 16px 16px 0px 0px;
$corner-medium: 12px;
$corner-none: 0px;
$corner-small: 8px;
```

## Elevation tokens

```scss
$level0: 0px;
$level1: 1px;
$level2: 3px;
$level3: 6px;
$level4: 8px;
$level5: 12px;
```

## Derived shadow values (from elevation internal styles)

```scss
// Key box shadow (.shadow::before) @ 0.30 opacity
// level0: 0px 0px 0px 0px
// level1: 0px 1px 2px 0px
// level2: 0px 1px 2px 0px
// level3: 0px 1px 3px 0px
// level4: 0px 2px 3px 0px
// level5: 0px 4px 4px 0px

// Ambient box shadow (.shadow::after) @ 0.15 opacity
// level0: 0px 0px 0px 0px
// level1: 0px 1px 3px 1px
// level2: 0px 2px 6px 2px
// level3: 0px 4px 8px 3px
// level4: 0px 6px 10px 4px
// level5: 0px 8px 12px 6px
```

## Practical CSS

```css
--md-sys-elevation-level1:
  0px 1px 2px 0px rgba(var(--md-sys-color-shadow-rgb), 0.30),
  0px 1px 3px 1px rgba(var(--md-sys-color-shadow-rgb), 0.15);
```
