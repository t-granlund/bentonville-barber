# Team Photo Verification Checklist

**Status:** ⏳ PENDING SHOP CONFIRMATION  
**Date created:** 2026-07-15  
**Purpose:** Confirm barber photo-to-name assignments before the site goes live.

---

## How photos were assigned

The shop provided a batch of action portraits (`Photos-and-video/IMG_6837.jpg` through `IMG_6883.jpg`). Names were assigned based on the order barbers appear on the shop's website and Google Business profile. **These are best-guess assignments and must be confirmed.**

## Assignments to verify

| Photo file | Assigned to | Role | Confidence | Notes |
|---|---|---|---|---|
| `IMG_6861.jpg` → `victor.jpg` | **Victor Rubio** | Owner / Master Barber | High | Listed as owner on Google Business |
| `IMG_6862.jpg` → `drew.jpg` | **Drew** | Barber | Medium | Identified from social media posts |
| `IMG_6873.jpg` → `daniel.jpg` | **Daniel D** | Barber | Medium | Known for mullets/texture per reviews |
| `IMG_6882.jpg` → `john.jpg` | **John** (@barberjohnboy) | Barber | Low | Instagram handle mentioned in reviews |
| `IMG_6883.jpg` → `jonny.jpg` | **Jonny** | Barber | Low | Name from staff listing |
| `IMG_6837.jpg` → `ernie.jpg` | **Ernie Herrera** | Barber | Low | Name from staff listing |

## How to verify

1. Open `team.html` in a browser:
   ```bash
   open team.html
   ```
2. Look at each barber card and confirm the photo matches the name.
3. If any are wrong, note the correction below and re-run:
   ```bash
   python3 process_assets.py
   python3 generate_pages.py
   ```

## Correction log

| Date | Barber | Issue | Fix |
|---|---|---|---|
| — | — | — | — |

---

**Do not deploy to production until this checklist is signed off.**
