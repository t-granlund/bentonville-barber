#!/usr/bin/env python3
"""Process Photos-and-video into web-optimized assets for the Bentonville Barber Company mock-up."""
from PIL import Image
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'Photos-and-video'
OUT = ROOT / 'assets' / 'images'

# Create output directories
(OUT / 'photos').mkdir(parents=True, exist_ok=True)
(OUT / 'team').mkdir(parents=True, exist_ok=True)
(OUT / 'video').mkdir(parents=True, exist_ok=True)


def open_rgb(src_path):
    """Open an image and convert it to plain RGB, handling MPO containers."""
    im = Image.open(src_path)
    # MPO files expose multiple frames; use the first frame as the photo.
    if im.format == 'MPO':
        im.seek(0)
    return im.convert('RGB')


def save_webp_or_jpg(im, dest, max_size=1400, quality=85):
    """Resize if larger than max_size on longest edge and save optimized JPG."""
    im = im.convert('RGB')
    w, h = im.size
    if max(w, h) > max_size:
        scale = max_size / max(w, h)
        im = im.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
    im.save(dest, 'JPEG', quality=quality, optimize=True)
    return dest


def crop_landscape(im, top=0.1, bottom=0.75):
    w, h = im.size
    y1 = int(h * top)
    y2 = int(h * bottom)
    # maintain 16:9-ish from width
    target_h = int(w * 9 / 16)
    if y2 - y1 > target_h:
        y2 = y1 + target_h
    return im.crop((0, y1, w, y2))


def crop_square(im, top=0.1, bottom=0.9):
    w, h = im.size
    y1 = int(h * top)
    y2 = int(h * bottom)
    side = min(w, y2 - y1)
    x1 = (w - side) // 2
    y1 = y1 + (y2 - y1 - side) // 2
    return im.crop((x1, y1, x1 + side, y1 + side))


def crop_portrait(im, top=0.05, bottom=0.95):
    """Center-crop a 3:4 portrait from the image."""
    w, h = im.size
    y1 = int(h * top)
    y2 = int(h * bottom)
    usable_h = y2 - y1
    target_h = int(w * 4 / 3)
    if usable_h > target_h:
        y1 = y1 + (usable_h - target_h) // 2
        y2 = y1 + target_h
    elif usable_h < target_h:
        # not tall enough; crop width to 3:4 ratio
        target_w = int(usable_h * 3 / 4)
        x1 = (w - target_w) // 2
        return im.crop((x1, y1, x1 + target_w, y2))
    return im.crop((0, y1, w, y2))


# --- Hero background: interior shot with chairs ---
hero_src = open_rgb(SRC / 'Inside-Shop-Chairs.jpg')
hero = crop_landscape(hero_src, top=0.05, bottom=0.70)
save_webp_or_jpg(hero, OUT / 'photos' / 'hero-bg.jpg', max_size=1920)

# --- Hero fallback poster from inside lounge ---
save_webp_or_jpg(open_rgb(SRC / 'Inside-Lounge-2.jpg'), OUT / 'video' / 'hero-poster.jpg', max_size=1200)

# --- Hero loop video is no longer used; the homepage hero is a static image.
#     The experience section below still uses shop-vibe.mp4.
#     (No-op: keep this comment so future maintainers know the hero video was retired.)

# --- About images ---
save_webp_or_jpg(open_rgb(SRC / 'Inside-Lobby.jpg'), OUT / 'photos' / 'about-lounge.jpg', max_size=1200)
save_webp_or_jpg(open_rgb(SRC / 'Inside-Single-Chair.jpg'), OUT / 'photos' / 'about-couch.jpg', max_size=1200)

# --- Services feature: barber at work ---
save_webp_or_jpg(open_rgb(SRC / 'Inside-Chair-with-barber-cape.jpg'), OUT / 'photos' / 'services-cape.jpg', max_size=1200)

# --- Reviews background: brick / sign texture ---
rev = open_rgb(SRC / 'Interior-Shop-Sign.jpg')
save_webp_or_jpg(rev, OUT / 'photos' / 'reviews-wall.jpg', max_size=1600)

# --- Location interior ---
loc = open_rgb(SRC / 'Inside-Shop-Chairs.jpg')
loc_landscape = crop_landscape(loc, top=0.15, bottom=0.65)
save_webp_or_jpg(loc_landscape, OUT / 'photos' / 'location-interior.jpg', max_size=1600)

# --- Team portraits (center portrait crops) ---
# We received labeled action portraits for Daniel, Drew, John, Jonny and Victor.
# Ernie keeps the previous asset because no labeled photo was supplied.
team_assignments = [
    ('victor.jpg', 'Victor-1.jpg'),
    ('drew.jpg', 'Drew.jpg'),
    ('daniel.jpg', 'Daniel-1.jpg'),
    ('john.jpg', 'John-1.jpg'),
    ('jonny.jpg', 'Jonny-1.jpg'),
    # Ernie intentionally omitted; existing file preserved.
]
for out_name, src_name in team_assignments:
    im = open_rgb(SRC / src_name)
    sq = crop_square(im, top=0.08, bottom=0.92)
    save_webp_or_jpg(sq, OUT / 'team' / out_name, max_size=600)

# --- Extra action gallery images for the redesigned site ---
(OUT / 'photos' / 'gallery').mkdir(parents=True, exist_ok=True)

gallery_images = [
    ('daniel-action.jpg', 'Daniel-2.jpg'),
    ('drew-action.jpg', 'Drew.jpg'),
    ('john-action.jpg', 'John-1.jpg'),
    ('jonny-action.jpg', 'Jonny-1.jpg'),
    ('victor-action.jpg', 'Victor-1.jpg'),
    ('shop-chairs.jpg', 'Inside-Shop-Chairs.jpg'),
    ('single-chair.jpg', 'Inside-Single-Chair.jpg'),
    ('lobby.jpg', 'Inside-Lobby.jpg'),
    ('lounge.jpg', 'Inside-Lounge-2.jpg'),
    ('sign-wall.jpg', 'Interior-Shop-Sign.jpg'),
    ('cape-detail.jpg', 'Inside-Chair-with-barber-cape.jpg'),
]
for out_name, src_name in gallery_images:
    save_webp_or_jpg(open_rgb(SRC / src_name), OUT / 'photos' / 'gallery' / out_name, max_size=1200)

print('Asset processing complete.')
