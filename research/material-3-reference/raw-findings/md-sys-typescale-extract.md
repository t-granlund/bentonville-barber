# Extract: Material 3 Typescale Tokens

**Source:** https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-sys-typescale.scss  
**Retrieved:** 2026-07-20  
**Design system:** Google Material 3 — Version: 34.0.21

## Display styles

```scss
$display-large-size: 3.5625rem;      // 57px
$display-large-line-height: 4rem;
$display-large-weight: md-ref-typeface.$weight-regular; // 400
$display-large-tracking: -0.015625rem;
$display-large-font: md-ref-typeface.$brand;

$display-medium-size: 2.8125rem;     // 45px
$display-medium-line-height: 3.25rem;
$display-medium-weight: 400;
$display-medium-tracking: 0rem;
$display-medium-font: md-ref-typeface.$brand;

$display-small-size: 2.25rem;        // 36px
$display-small-line-height: 2.75rem;
$display-small-weight: 400;
$display-small-tracking: 0rem;
$display-small-font: md-ref-typeface.$brand;
```

## Headline styles

```scss
$headline-large-size: 2rem;          // 32px
$headline-large-line-height: 2.5rem;
$headline-large-weight: 400;
$headline-large-tracking: 0rem;
$headline-large-font: md-ref-typeface.$brand;

$headline-medium-size: 1.75rem;      // 28px
$headline-medium-line-height: 2.25rem;
$headline-medium-weight: 400;
$headline-medium-tracking: 0rem;
$headline-medium-font: md-ref-typeface.$brand;

$headline-small-size: 1.5rem;        // 24px
$headline-small-line-height: 2rem;
$headline-small-weight: 400;
$headline-small-tracking: 0rem;
$headline-small-font: md-ref-typeface.$brand;
```

## Title styles

```scss
$title-large-size: 1.375rem;         // 22px
$title-large-line-height: 1.75rem;
$title-large-weight: 400;
$title-large-tracking: 0rem;
$title-large-font: md-ref-typeface.$brand;

$title-medium-size: 1rem;            // 16px
$title-medium-line-height: 1.5rem;
$title-medium-weight: 500;
$title-medium-tracking: 0.009375rem;
$title-medium-font: md-ref-typeface.$plain;

$title-small-size: 0.875rem;          // 14px
$title-small-line-height: 1.25rem;
$title-small-weight: 500;
$title-small-tracking: 0.00625rem;
$title-small-font: md-ref-typeface.$plain;
```

## Body styles

```scss
$body-large-size: 1rem;               // 16px
$body-large-line-height: 1.5rem;
$body-large-weight: 400;
$body-large-tracking: 0.03125rem;
$body-large-font: md-ref-typeface.$plain;

$body-medium-size: 0.875rem;          // 14px
$body-medium-line-height: 1.25rem;
$body-medium-weight: 400;
$body-medium-tracking: 0.015625rem;
$body-medium-font: md-ref-typeface.$plain;

$body-small-size: 0.75rem;            // 12px
$body-small-line-height: 1rem;
$body-small-weight: 400;
$body-small-tracking: 0.025rem;
$body-small-font: md-ref-typeface.$plain;
```

## Label styles

```scss
$label-large-size: 0.875rem;          // 14px
$label-large-line-height: 1.25rem;
$label-large-weight: 500;
$label-large-tracking: 0.00625rem;
$label-large-font: md-ref-typeface.$plain;

$label-medium-size: 0.75rem;          // 12px
$label-medium-line-height: 1rem;
$label-medium-weight: 500;
$label-medium-tracking: 0.03125rem;
$label-medium-font: md-ref-typeface.$plain;

$label-small-size: 0.6875rem;         // 11px
$label-small-line-height: 1rem;
$label-small-weight: 500;
$label-small-tracking: 0.03125rem;
$label-small-font: md-ref-typeface.$plain;
```

## Notes
- `--md-sys-typescale-<style>-<property>` is the suggested CSS custom property pattern.
- Brand typeface is used for display/headline/title-large; plain typeface for body/label/title-medium/small.
