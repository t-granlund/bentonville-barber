#!/usr/bin/env python3
"""Flatten MPO (Multi-Picture Object) iPhone photos into plain JPEGs.

The Vision LLM provider used by Code Puppy rejects the `image/mpo` MIME type.
Every `.jpg` currently in `Photos-and-video/` is an MPO container, so this script
produces plain-JPEG copies in `Photos-and-video/converted/` that can be loaded for
image analysis without hitting the 400 error.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'Photos-and-video'
OUT = SRC / 'converted'
OUT.mkdir(parents=True, exist_ok=True)


def open_first_frame(src_path: Path) -> Image.Image:
    """Open an image and return the first frame as RGB.

    MPO containers report multiple frames; the first frame is the usable photo.
    """
    im = Image.open(src_path)
    if im.format == 'MPO':
        im.seek(0)
    return im.convert('RGB')


def convert(src: Path) -> Path:
    dest = OUT / src.name
    im = open_first_frame(src)
    im.save(dest, 'JPEG', quality=95, optimize=True)
    return dest


def main() -> None:
    jpgs = sorted(p for p in SRC.iterdir() if p.is_file() and p.suffix.lower() in {'.jpg', '.jpeg'})
    if not jpgs:
        print(f'No JPEGs found in {SRC}')
        return

    converted = []
    for src in jpgs:
        dest = convert(src)
        converted.append(dest)
        print(f'{src.name} -> {dest}')

    print(f'\nConverted {len(converted)} image(s) to {OUT}')


if __name__ == '__main__':
    main()
