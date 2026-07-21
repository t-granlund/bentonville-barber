# Extract: Material 3 Component Token Highlights

**Retrieved:** 2026-07-20  
**Design system:** Google Material 3 — Version: 34.0.21

## Buttons

**Sources:**
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-button.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-button-filled.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-button-tonal.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-button-outlined.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-button-text.scss

### Shared button tokens

```scss
$container-height: 40px;
$icon-size: 20px;
$icon-label-space: 8px;
$leading-space: 24px;
$trailing-space: 24px;
$container-shape-round: md-sys-shape.$corner-full;
$container-shape-square: md-sys-shape.$corner-medium;
```

### Variant container colors

| Variant | Container color | Label/icon color | Outline |
|---|---|---|---|
| Filled | `--md-sys-color-primary` | `--md-sys-color-on-primary` | none |
| Tonal | `--md-sys-color-secondary-container` | `--md-sys-color-on-secondary-container` | none |
| Outlined | transparent | `--md-sys-color-on-surface-variant` | 1px `--md-sys-color-outline-variant` |
| Text | transparent | `--md-sys-color-primary` | none |
| Elevated | `--md-sys-color-surface-container-low` | `--md-sys-color-primary` | none |

## Cards

**Sources:**
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-elevated-card.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-filled-card.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-outlined-card.scss

### Variant tokens

| Variant | Container color | Elevation | Shape | Outline |
|---|---|---|---|---|
| Elevated | `--md-sys-color-surface-container-low` | level1 | medium | none |
| Filled | `--md-sys-color-surface-container-highest` | level0 | medium | none |
| Outlined | `--md-sys-color-surface` | level0 | medium | 1px `--md-sys-color-outline-variant` |

## Assist chips

**Source:** https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-assist-chip.scss

```scss
$container-height: 32px;
$container-shape: md-sys-shape.$corner-small; // 8px
$flat-outline-width: 1px;
$flat-outline-color: md-sys-color.$outline-variant;
$flat-container-color: transparent;
$elevated-container-color: md-sys-color.$surface-container-low;
$elevated-container-elevation: md-sys-elevation.$level1;
$label-text-font: md-sys-typescale.$label-large-font;
$label-text-size: md-sys-typescale.$label-large-size;
$label-text-weight: md-sys-typescale.$label-large-weight;
$with-icon-icon-size: 18px;
$with-icon-icon-color: md-sys-color.$primary;
```

## App bars

**Sources:**
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-app-bar.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-app-bar-small.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-app-bar-medium.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-comp-app-bar-large.scss

```scss
// Common
$icon-size: 24px;
$container-color: md-sys-color.$surface;
$container-elevation: md-sys-elevation.$level0;
$container-shape: md-sys-shape.$corner-none;
$on-scroll-container-color: md-sys-color.$surface-container;
$on-scroll-container-elevation: md-sys-elevation.$level2;

// Heights
$small-container-height: 64px;
$medium-container-height: 112px;
$large-container-height: 152px;
```
