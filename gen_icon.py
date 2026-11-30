#!/usr/bin/env python3
"""Generate app icon from source image — crop, square, rounded corners, all iOS sizes."""
from PIL import Image, ImageDraw
import os

SRC = 'icon_source.png'
OUT = 'AppIcon.appiconset'
SIZES = [1024, 180, 167, 152, 120, 87, 80, 76, 60, 58, 40, 29, 20]

def make_icon(src_path):
    img = Image.open(src_path).convert('RGBA')
    w, h = img.size

    # Crop to square — center on character (slightly right of center)
    sq = min(w, h)
    cx = int(w * 0.55)
    left = max(0, cx - sq // 2)
    if left + sq > w:
        left = w - sq
    top = 0
    img = img.crop((left, top, left + sq, top + sq))

    for s in SIZES:
        print(f'{s}x{s}...', flush=True)
        icon = img.resize((s, s), Image.LANCZOS)

        # Rounded corner mask (iOS standard ~22%)
        corner = int(s * 0.22)
        mask = Image.new('L', (s, s), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, s-1, s-1], radius=corner, fill=255)

        final = Image.new('RGBA', (s, s), (0, 0, 0, 0))
        final.paste(icon, mask=mask)
        final.save(os.path.join(OUT, f'icon-{s}.png'))

    print('Done!')

make_icon(SRC)
