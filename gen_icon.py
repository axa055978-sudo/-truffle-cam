#!/usr/bin/env python3
"""Anime chibi app icon — Saudi character in thobe+shimagh holding truffle."""
from PIL import Image, ImageDraw
import os

def generate_icon(size):
    s = size
    corner = int(s * 0.22)
    mask = Image.new('L', (s, s), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,s-1,s-1], radius=corner, fill=255)

    # --- BG: dark desert gradient ---
    bg = Image.new('RGBA', (s, s))
    for y in range(s):
        t = y/s
        bg.paste(Image.new('RGBA', (s, 1), (int(34-14*t), int(28-12*t), int(20-9*t), 255)), (0, y))

    # center glow
    gl = Image.new('RGBA', (s, s), (0,0,0,0))
    gd = ImageDraw.Draw(gl)
    cx, cy = s//2, int(s*0.40)
    for i in range(int(s*0.44), 0, -1):
        a = int((1-(i/(s*0.44))**2)*38)
        gd.ellipse([cx-i, cy-i, cx+i, cy+i], fill=(200, 149, 106, a))
    bg = Image.alpha_composite(bg, gl)

    # --- Coordinates ---
    hx = s//2            # head center x
    hy = int(s*0.31)     # head center y
    hr = int(s*0.20)     # head radius

    bt = hy + hr - int(s*0.02)  # body top
    bb = int(s*0.84)            # body bottom

    skin = (240, 210, 172, 255)
    white = (248, 244, 238, 255)

    # === LAYER 1: SHIMAGH DRAPE (behind body) ===
    L1 = Image.new('RGBA', (s,s), (0,0,0,0))
    d1 = ImageDraw.Draw(L1)

    sh_top = hy - hr - int(s*0.045)
    sh_lx = hx - int(s*0.28)
    sh_rx = hx + int(s*0.28)
    sh_bot = bt + int(s*0.16)

    # Shimagh drapes down sides
    d1.polygon([
        (hx - int(s*0.11), sh_top),
        (hx + int(s*0.11), sh_top),
        (sh_rx, hy + int(s*0.08)),
        (sh_rx - int(s*0.005), sh_bot),
        (sh_rx - int(s*0.05), sh_bot + int(s*0.05)),
        (sh_lx + int(s*0.05), sh_bot + int(s*0.05)),
        (sh_lx + int(s*0.005), sh_bot),
        (sh_lx, hy + int(s*0.08)),
    ], fill=white)

    # Dome
    d1.ellipse([hx-hr-int(s*0.055), sh_top-int(s*0.02),
                hx+hr+int(s*0.055), hy+int(s*0.11)], fill=white)

    # Subtle red lines on drape (BELOW the face only)
    line_start_y = hy + int(s*0.12)  # well below face
    for i in range(8):
        yp = line_start_y + int(i * s * 0.012)
        if yp < sh_bot + int(s*0.03):
            d1.line([(sh_lx+int(s*0.07), yp), (sh_rx-int(s*0.07), yp)],
                    fill=(175, 50, 38, 45), width=max(1, s//230))

    # === LAYER 2: THOBE BODY ===
    L2 = Image.new('RGBA', (s,s), (0,0,0,0))
    d2 = ImageDraw.Draw(L2)
    bw = int(s*0.21)

    d2.polygon([
        (hx-int(s*0.155), bt+int(s*0.015)),
        (hx-bw-int(s*0.01), bb),
        (hx-int(bw*0.45), bb+int(s*0.025)),
        (hx+int(bw*0.45), bb+int(s*0.025)),
        (hx+bw+int(s*0.01), bb),
        (hx+int(s*0.155), bt+int(s*0.015)),
    ], fill=(244, 240, 232, 255))

    # Neckline
    nw = int(s*0.052)
    d2.polygon([(hx-nw, bt+int(s*0.005)), (hx, bt+int(s*0.035)),
                (hx+nw, bt+int(s*0.005))], fill=(236, 232, 222, 255))
    # Seam
    d2.line([(hx, bt+int(s*0.035)), (hx, bb-int(s*0.01))],
            fill=(220, 215, 202, 120), width=max(1, s//300))

    # === LAYER 3: ARMS ===
    L3 = Image.new('RGBA', (s,s), (0,0,0,0))
    d3 = ImageDraw.Draw(L3)
    slv = (242, 238, 230, 255)
    aw = int(s * 0.05)

    # Truffle position
    tx, ty = hx, bt + int(s*0.20)

    # Left arm — curves from shoulder down and inward to truffle
    for w_off in range(aw):
        t = w_off / max(aw, 1)
        alpha = int(255 * (1 - abs(t - 0.5)*2))
        d3.line([(hx-int(s*0.15), bt+int(s*0.04)+w_off//3),
                 (hx-int(s*0.21), bt+int(s*0.13)),
                 (tx-int(s*0.06), ty)],
                fill=slv, width=max(3, s//80))
    # Right arm
    for w_off in range(aw):
        d3.line([(hx+int(s*0.15), bt+int(s*0.04)+w_off//3),
                 (hx+int(s*0.21), bt+int(s*0.13)),
                 (tx+int(s*0.06), ty)],
                fill=slv, width=max(3, s//80))

    # === LAYER 4: TRUFFLE (big, golden, bright) ===
    L4 = Image.new('RGBA', (s,s), (0,0,0,0))
    d4 = ImageDraw.Draw(L4)

    trx, try_ = int(s*0.082), int(s*0.068)

    # Main body
    d4.ellipse([tx-trx, ty-try_, tx+trx, ty+try_], fill=(210, 170, 95, 255))
    # Upper highlight
    d4.ellipse([tx-int(trx*0.55), ty-int(try_*0.72),
                tx+int(trx*0.2), ty-int(try_*0.08)],
               fill=(232, 198, 128, 255))
    # Texture dots
    sp = max(2, int(trx*0.11))
    for fx, fy in [(-0.28,0.18),(0.33,-0.05),(-0.08,-0.38),(0.28,0.28),(0.05,0.32),(-0.35,-0.1)]:
        d4.ellipse([tx+int(trx*fx)-sp, ty+int(try_*fy)-sp,
                    tx+int(trx*fx)+sp, ty+int(try_*fy)+sp],
                   fill=(175, 135, 65, 155))
    # Bright shine
    shr = max(2, int(trx*0.14))
    shx, shy = tx-int(trx*0.28), ty-int(try_*0.38)
    d4.ellipse([shx-shr, shy-shr, shx+shr, shy+shr], fill=(252, 238, 190, 230))

    # === LAYER 5: HANDS (on top of truffle) ===
    L5 = Image.new('RGBA', (s,s), (0,0,0,0))
    d5 = ImageDraw.Draw(L5)
    hand_r = int(s*0.035)

    # Left hand on left side of truffle
    lhx = tx - int(trx*0.55)
    lhy = ty + int(s*0.005)
    d5.ellipse([lhx-hand_r, lhy-hand_r, lhx+hand_r, lhy+hand_r], fill=skin)
    # Finger bumps
    for ang in [-0.6, -0.3, 0.0]:
        fx = lhx + int(hand_r*0.6*(-1))
        fy = lhy + int(hand_r * ang)
        fr = int(hand_r*0.35)
        d5.ellipse([fx-fr, fy-fr, fx+fr, fy+fr], fill=skin)

    # Right hand
    rhx = tx + int(trx*0.55)
    rhy = ty + int(s*0.005)
    d5.ellipse([rhx-hand_r, rhy-hand_r, rhx+hand_r, rhy+hand_r], fill=skin)
    for ang in [-0.6, -0.3, 0.0]:
        fx = rhx + int(hand_r*0.6)
        fy = rhy + int(hand_r * ang)
        fr = int(hand_r*0.35)
        d5.ellipse([fx-fr, fy-fr, fx+fr, fy+fr], fill=skin)

    # === LAYER 6: FACE (on top of shimagh) ===
    L6 = Image.new('RGBA', (s,s), (0,0,0,0))
    d6 = ImageDraw.Draw(L6)

    fr = int(hr * 0.85)
    fy = hy + int(s*0.02)
    d6.ellipse([hx-fr, fy-fr, hx+fr, fy+fr], fill=skin)
    # Chin
    cny = fy + int(fr*0.42)
    d6.ellipse([hx-int(fr*0.68), cny-int(fr*0.28),
                hx+int(fr*0.68), cny+int(fr*0.48)], fill=skin)

    # Agal (black cord)
    agr = hr + int(s*0.03)
    agy = sh_top + int(s*0.038)
    d6.ellipse([hx-agr, agy-int(s*0.003), hx+agr, agy+int(s*0.052)],
               outline=(22, 18, 12, 255), width=max(3, s//95))

    # Eyes
    eyy = fy + int(s*0.004)
    esp = int(s*0.078)
    for side in [-1, 1]:
        ex = hx + side*esp
        ew, eh = int(s*0.047), int(s*0.058)
        # White
        d6.ellipse([ex-ew, eyy-eh, ex+ew, eyy+eh], fill=(255,255,255))
        # Iris
        iw, ih = int(ew*0.68), int(eh*0.72)
        iy = eyy + int(s*0.005)
        d6.ellipse([ex-iw, iy-ih, ex+iw, iy+ih], fill=(68, 38, 16))
        # Pupil
        pw = int(iw*0.46)
        d6.ellipse([ex-pw, iy-pw, ex+pw, iy+pw], fill=(14, 7, 3))
        # Main shine
        sh = int(ew*0.25)
        d6.ellipse([ex-int(iw*0.3)-sh, eyy-int(ih*0.32)-sh,
                    ex-int(iw*0.3)+sh, eyy-int(ih*0.32)+sh], fill=(255,255,255,245))
        # Secondary
        sh2 = int(ew*0.12)
        d6.ellipse([ex+int(iw*0.22)-sh2, eyy+int(ih*0.18)-sh2,
                    ex+int(iw*0.22)+sh2, eyy+int(ih*0.18)+sh2], fill=(255,255,255,160))
        # Upper lid
        d6.arc([ex-ew-1, eyy-eh-1, ex+ew+1, eyy+eh+1],
               196, 344, fill=(42, 26, 10), width=max(2, s//145))

    # Eyebrows
    bwy = eyy - int(s*0.058)
    for side in [-1, 1]:
        bx = hx + side*esp
        bl = int(s*0.042)
        d6.line([(bx-side*int(bl*0.25), bwy+int(s*0.004)),
                 (bx+side*int(bl*0.75), bwy-int(s*0.003))],
                fill=(50, 30, 12), width=max(2, s//135))

    # Mouth
    mw = int(s*0.032)
    my = fy + int(s*0.074)
    d6.arc([hx-mw, my-int(s*0.008), hx+mw, my+int(s*0.02)],
           10, 170, fill=(168, 98, 62), width=max(2, s//190))

    # Blush
    for side in [-1, 1]:
        bx = hx + side*int(s*0.095)
        by = eyy + int(s*0.046)
        br = int(s*0.022)
        d6.ellipse([bx-br, by-br//2, bx+br, by+br//2], fill=(235, 155, 135, 40))

    # === LAYER 7: SPARKLES ===
    L7 = Image.new('RGBA', (s,s), (0,0,0,0))
    d7 = ImageDraw.Draw(L7)
    sc = (255, 225, 140, 215)
    for spx, spy in [(hx+int(s*0.32),int(s*0.13)), (hx-int(s*0.34),int(s*0.20)),
                     (hx+int(s*0.27),int(s*0.73)), (hx-int(s*0.30),int(s*0.63)),
                     (hx+int(s*0.06),int(s*0.92))]:
        sr = max(1, int(s*0.006))
        sl = sr*3
        d7.line([(spx, spy-sl), (spx, spy+sl)], fill=sc, width=max(1, s//500))
        d7.line([(spx-sl, spy), (spx+sl, spy)], fill=sc, width=max(1, s//500))
        d7.ellipse([spx-sr, spy-sr, spx+sr, spy+sr], fill=(255,240,180,255))

    # === COMPOSITE ALL LAYERS ===
    result = bg
    for layer in [L1, L2, L3, L4, L5, L6, L7]:
        result = Image.alpha_composite(result, layer)

    # Apply mask + border
    final = Image.new('RGBA', (s,s), (0,0,0,0))
    final.paste(result, mask=mask)
    ImageDraw.Draw(final).rounded_rectangle([0,0,s-1,s-1], radius=corner,
                                            outline=(200,160,100,40), width=max(1,s//200))
    return final

sizes = [1024, 180, 167, 152, 120, 87, 80, 76, 60, 58, 40, 29, 20]
out = 'AppIcon.appiconset'
for s in sizes:
    print(f"{s}x{s}...", flush=True)
    icon = generate_icon(s) if s >= 512 else generate_icon(512).resize((s,s), Image.LANCZOS)
    icon.save(os.path.join(out, f'icon-{s}.png'))
print("Done!")
