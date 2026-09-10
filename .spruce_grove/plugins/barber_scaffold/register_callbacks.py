"""barber_scaffold -- Bentonville Barber Co. grove-styled site starter (/barber-scaffold).

Project-tier grove cohort plugin (bead SPRUCE-GROVE-OS-5al.3). Reads NO network,
writes ONLY ./site-out/ under the working directory. Profile data lives here;
the renderer is the shared grove_site_core library (~/.spruce_grove/lib) --
that is the reuse contract the creative-cohort scaffold (5al.5) rides on too.

Trust-ceremony copy lives in this folder's README.md; the /plugins prompt
shows the fingerprint of this directory before the command is live.
"""

from __future__ import annotations

import sys
from pathlib import Path

from rich.console import Console
from rich.panel import Panel

from spruce_grove.callbacks import register_callback

_LIB = Path.home() / ".spruce_grove" / "lib"
if str(_LIB) not in sys.path:
    sys.path.insert(0, str(_LIB))

_OUTDIR = Path.cwd() / "site-out"

PROFILE = {
    "brand_name": "Bentonville Barber Company",
    "tagline": "hometown cuts on central avenue",
    "hero_copy": (
        "A chair, a straight razor, and zero appointments wasted. Bentonville's "
        "shop built on the ethos of the town -- honest work for honest people. "
        "Walk out sharper than you walked in."
    ),
    "services": [
        {"title": "Classic Cut", "desc": "Consultation, precision scissor work, hot-lather neck shave, styled finish."},
        {"title": "Skin Fade", "desc": "Zero-gap blend with clipper-over-comb detail work. Crisp for two weeks, not two days."},
        {"title": "Beard Sculpt", "desc": "Shape, line-up, hot towel, and conditioning oil. The beard you meant to grow."},
        {"title": "Hot Towel Shave", "desc": "The old-world straight-razor ritual: pre-shave oil, lather, two passes, cold finish."},
        {"title": "Kids Cut", "desc": "Patient barbers, booster seats, and a lollipop economy that has never once failed."},
    ],
    "sections": [
        {
            "title": "The Shop",
            "cards": [
                {"title": "The Ethos", "desc": "Started by barbers who refuse to be nickeled-and-dimed -- or to nickel-and-dime you. Community first, always."},
                {"title": "The Crew", "desc": "Victor, Drew, and Evan. Chair bios and photos ship with the content pack (FPO placeholders until then)."},
            ],
        },
        {
            "title": "Merch",
            "cards": [
                {"title": "Pomades & Oils", "desc": "House-tested product shelf. What we sell is what we use in the chair, full stop."},
                {"title": "Shop Apparel", "desc": "Tees and hats with the vintage crest. Mock-up pricing; final shelf list pending."},
            ],
        },
    ],
    # Explicit placeholder until the real Square Appointments link is confirmed.
    "booking_url": "https://book.squareup.com/appointments/REPLACE-WITH-LIVE-LINK",
    "booking_label": "Book a chair",
    "checklist": [
        {"item": "Replace booking placeholder URL with the live Square Appointments deep link.", "source": "Square Appointments dashboard, share-link page"},
        {"item": "Re-run the Square go-integration fitness test against the live link.", "source": "tests/architecture/test_square_go_integration.py"},
        {"item": "Swap FPO team photos for real crew shots.", "source": "owner camera roll / shot day schedule"},
        {"item": "Confirm hours and holiday schedule in the footer before launch.", "source": "shop counter, Victor sign-off"},
        {"item": "Final price list sign-off for all five core services.", "source": "Victor & Drew"},
        {"item": "Accessibility pass once final photos land (contrast + alt text).", "source": "axe_audit.py already in this repo"},
        {"item": "Claim and verify the Google Business Profile before walk-in season.", "source": "https://www.google.com/business/"},
    ],
    "footer_note": "Hometown pride, NWA grown. Scaffolding by the grove -- leave it better than we found it.",
}

_COMMANDS = {"barber-scaffold", "bbc-scaffold"}


def _missing_core(console: Console) -> None:
    console.print(
        Panel(
            "The shared scaffolder library was not found at\n"
            f"[cyan]{_LIB / 'grove_site_core'}[/cyan]\n\n"
            "Ask your developer to install grove_site_core (user-tier, same machine).",
            title="barber-scaffold: missing dependency",
            border_style="red",
        )
    )


def _barber_scaffold(command: str, name: str):
    """Handle /barber-scaffold; pass anything else through (plugin contract)."""
    if name not in _COMMANDS:
        return None

    console = Console()
    try:
        from grove_site_core.builder import build_site
    except ImportError:
        _missing_core(console)
        return True

    report = build_site(PROFILE, _OUTDIR)
    files = "\n".join(f"[#98B79E]{p.name}[/#98B79E]" for p in report["written"])
    console.print(
        Panel(
            f"Generated a fresh grove-styled site starter:\n{files}\n\n"
            f"[dim]Location: {report['outdir']}\n"
            "Preview: open site-out/index.html in your browser.\n"
            "Gates:  open site-out/checklist.html before launch day.[/dim]",
            title="[#D2A069]Bentonville Barber Company[/#D2A069]",
            subtitle="site-out/ only \N{DOT OPERATOR} no network \N{DOT OPERATOR} existing pages untouched",
            border_style="#588F5E",
            padding=(1, 2),
        )
    )
    return True


def _barber_help():
    return [("/barber-scaffold", "Generate the Bentonville Barber Co. grove-styled site starter into ./site-out")]


register_callback("custom_command", _barber_scaffold)
register_callback("custom_command_help", _barber_help)
