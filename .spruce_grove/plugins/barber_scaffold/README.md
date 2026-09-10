# barber_scaffold (Spruce Grove project plugin)

**What you are being asked to trust** — read this before accepting at `/plugins`.

This plugin adds one command, `/barber-scaffold`, that generates a fresh
marketing-site starter for Bentonville Barber Company into a **new folder
called `site-out/` inside this repository** — nothing else.

### Exactly what it does

- Reads the granlund-grove design tokens from `~/.spruce_grove/lib/grove_site_core/`
  (a local library folder maintained by your developer, same machine, no download).
- Writes two small static HTML files (`index.html`, `checklist.html`) plus nothing else.
- You open `site-out/index.html` in a browser to preview.

### Exactly what it never does

- No network access. It cannot download, upload, or phone home.
- It never touches your existing pages (`index.html`, `booking.html`, etc.) —
  generated files live only in `site-out/`, which is listed in `.gitignore`.
- No credentials, cookies, or analytics. No hidden files.
- Re-running it just refreshes `site-out/`; delete the folder and everything
  it ever made is gone.

### If anything feels wrong

At the terminal run `/plugins revoke barber_scaffold` and the plugin is gone —
untrusted in one step, no developer required.

_Shipped by grove cohort tooling (bead SPRUCE-GROVE-OS-5al.3). The trust hash is
a fingerprint of this folder; any change to any file here makes Spruce Grove ask
for your permission again — by design._
