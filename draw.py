#!/usr/bin/env python3
"""Draw the 4 December 2026 front page: THE WORLD TODAY, 1024x1024.

Flat editorial illustration + separately typeset text, per SPEC.md.
Deterministic: seeded texture, fixed geometry, no network, no time.
Writes entry.png next to this file.
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 40
IVORY = (246, 240, 226)
PAPER_DARK = (238, 230, 212)
CHARCOAL = (35, 32, 28)
NAVY = (30, 42, 74)
NAVY_LT = (52, 68, 110)
VERMILION = (201, 58, 34)
VERMILION_LT = (224, 92, 58)
SAFFRON = (232, 134, 46)
GREEN = (46, 125, 79)
BLUE = (43, 108, 176)
YELLOW = (242, 194, 0)
STONE = (198, 168, 124)
WOOD = (122, 84, 52)
SKY = (214, 228, 238)

FONT_DIR = "/usr/share/fonts/truetype/noto"
HEAD = f"{FONT_DIR}/NotoSans-ExtraCondensedBold.ttf"
BODY = f"{FONT_DIR}/NotoSans-Regular.ttf"
BODY_B = f"{FONT_DIR}/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def center(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


def person(draw, x, y, s, body, head=(232, 196, 160), helmet=None):
    """Simple flat figure: head circle + trapezoid body. s = height px."""
    hw = s * 0.30
    draw.ellipse([x - hw / 2, y - s, x + hw / 2, y - s + hw], fill=head)
    if helmet:
        draw.pieslice([x - hw / 2 - 1, y - s - 2, x + hw / 2 + 1, y - s + hw * 0.55],
                      180, 360, fill=helmet)
    draw.polygon([(x - hw * 0.75, y), (x + hw * 0.75, y),
                  (x + hw * 0.5, y - s + hw * 0.8),
                  (x - hw * 0.5, y - s + hw * 0.8)], fill=body)


def flag_ukraine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h / 2], fill=BLUE)
    draw.rectangle([x, y + h / 2, x + w, y + h], fill=YELLOW)
    draw.line([x, y, x, y + h + 14], fill=CHARCOAL, width=2)


def flag_us(draw, x, y, w, h):
    for i in range(7):
        draw.rectangle([x, y + i * h / 7, x + w, y + (i + 1) * h / 7],
                       fill=(178, 34, 52) if i % 2 == 0 else IVORY)
    draw.rectangle([x, y, x + w * 0.4, y + h * 4 / 7], fill=NAVY)
    for r in range(3):
        for c in range(3):
            draw.ellipse([x + 3 + c * 7, y + 3 + r * 7, x + 6 + c * 7, y + 6 + r * 7],
                         fill=(255, 255, 255))


def panel_kyiv(draw, x0, y0, w, h):
    """Top left: Kyiv shopping centre + opera house under a night sky."""
    iy, ih = y0, 200  # illustration zone
    draw.rectangle([x0, iy, x0 + w, iy + ih], fill=NAVY)
    rng = random.Random(42)
    for _ in range(26):
        sx, sy = x0 + rng.randint(4, w - 4), iy + rng.randint(4, 70)
        draw.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 225, 240))
    # vermilion missile trail across the night sky
    draw.line([x0 + w - 18, iy + 12, x0 + 150, iy + 108], fill=VERMILION_LT, width=6)
    draw.line([x0 + w - 18, iy + 12, x0 + 150, iy + 108], fill=(255, 214, 180), width=2)
    draw.ellipse([x0 + 138, iy + 98, x0 + 162, iy + 118], fill=VERMILION)
    # shopping centre: dark block, shattered windows, collapsed entrance
    bx, by, bw, bh = x0 + 16, iy + 96, 210, 104
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(24, 30, 52))
    for r in range(2):
        for c in range(5):
            wx, wy = bx + 14 + c * 38, by + 14 + r * 34
            draw.rectangle([wx, wy, wx + 22, wy + 20], fill=(250, 214, 130))
            draw.line([wx, wy, wx + 22, wy + 20], fill=CHARCOAL, width=2)
            draw.line([wx + 22, wy, wx, wy + 20], fill=CHARCOAL, width=2)
    # collapsed entrance: jagged rubble
    draw.polygon([(bx + 78, by + bh), (bx + 96, by + bh - 26), (bx + 118, by + bh - 8),
                  (bx + 138, by + bh - 30), (bx + 158, by + bh)],
                 fill=(70, 66, 60))
    # opera house: pale stone facade, pediment, columns, one broken corner
    ox, oy, ow, oh = x0 + 246, iy + 84, 200, 116
    draw.rectangle([ox, oy + 26, ox + ow, oy + oh], fill=(214, 198, 168))
    draw.polygon([(ox, oy + 28), (ox + ow / 2, oy), (ox + ow, oy + 28)], fill=(198, 178, 142))
    for c in range(5):
        cx = ox + 18 + c * 38
        draw.rectangle([cx, oy + 40, cx + 10, oy + oh - 8], fill=(160, 140, 108))
    draw.rectangle([ox + 14, oy + 44, ox + ow - 14, oy + 58], fill=(90, 70, 50))
    # broken corner: dark notch top-right of the opera house
    draw.polygon([(ox + ow - 34, oy + 26), (ox + ow, oy + 26), (ox + ow, oy + 52),
                  (ox + ow - 18, oy + 44)], fill=NAVY)
    # Ukrainian flag on a pole between the buildings
    flag_ukraine(draw, x0 + 226, iy + 130, 26, 18)
    # two rescue workers in the foreground
    person(draw, x0 + 90, iy + ih - 4, 46, (232, 120, 40), helmet=(240, 200, 60))
    person(draw, x0 + 132, iy + ih - 4, 42, (40, 90, 140), helmet=(240, 200, 60))


def draw_caption(draw, cx, y, text, fnt, fill):
    """Center a caption; draw the -> arrow as a vector glyph (font lacks it)."""
    if "\u2192" not in text:
        center(draw, cx, y, text, fnt, fill)
        return
    left, right = text.split("\u2192")
    left, right = left.rstrip(), right.lstrip()
    lw = draw.textlength(left, font=fnt)
    rw = draw.textlength(right, font=fnt)
    aw, gap = 34, 12
    total = lw + gap + aw + gap + rw
    x = cx - total / 2
    draw.text((x, y), left, font=fnt, fill=fill)
    ax0 = x + lw + gap
    ay = y + fnt.size * 0.55
    draw.line([ax0, ay, ax0 + aw - 8, ay], fill=fill, width=3)
    draw.polygon([(ax0 + aw - 8, ay - 6), (ax0 + aw, ay), (ax0 + aw - 8, ay + 6)],
                 fill=fill)
    draw.text((ax0 + aw + gap, y), right, font=fnt, fill=fill)


def panel_nvidia(draw, x0, y0, w, h):
    """Top right: Jensen Huang at a Senate hearing; chip route to China."""
    iy, ih = y0, 200
    draw.rectangle([x0, iy, x0 + w, iy + ih], fill=(233, 226, 208))
    # three senators: heads + shoulders rising just above the bench
    for cx in (x0 + 105, x0 + 231, x0 + 357):
        draw.ellipse([cx - 11, iy + 8, cx + 11, iy + 30], fill=(222, 186, 150))
        draw.polygon([(cx - 24, iy + 40), (cx + 24, iy + 40), (cx + 15, iy + 28),
                      (cx - 15, iy + 28)], fill=(58, 58, 66))
    # curved raised bench
    draw.rectangle([x0 + 30, iy + 38, x0 + w - 30, iy + 76], fill=WOOD)
    draw.rectangle([x0 + 30, iy + 66, x0 + w - 30, iy + 76], fill=(96, 64, 40))
    draw.pieslice([x0 + 30, iy + 56, x0 + w - 30, iy + 96], 0, 180, fill=(96, 64, 40))
    # witness table
    draw.rectangle([x0 + 30, iy + 128, x0 + w - 30, iy + ih], fill=(96, 64, 40))
    draw.rectangle([x0 + 30, iy + 128, x0 + w - 30, iy + 136], fill=(140, 100, 62))
    # Jensen Huang: black leather jacket, seated behind the mic
    hx = x0 + 150
    draw.polygon([(hx - 54, iy + 168), (hx + 54, iy + 168), (hx + 36, iy + 112),
                  (hx - 36, iy + 112)], fill=(22, 22, 24))
    draw.ellipse([hx - 26, iy + 62, hx + 26, iy + 114], fill=(222, 186, 150))
    draw.pieslice([hx - 26, iy + 62, hx + 26, iy + 96], 180, 360, fill=(40, 38, 36))
    draw.line([hx - 34, iy + 118, hx - 12, iy + 150], fill=(60, 60, 64), width=3)
    draw.line([hx + 34, iy + 118, hx + 12, iy + 150], fill=(60, 60, 64), width=3)
    draw.line([hx, iy + 116, hx, iy + 138], fill=(30, 30, 30), width=2)  # shirt placket
    # microphone on a thin stand
    draw.line([hx + 62, iy + 168, hx + 44, iy + 122], fill=CHARCOAL, width=3)
    draw.ellipse([hx + 36, iy + 110, hx + 54, iy + 128], fill=CHARCOAL)
    # name plate
    draw.rectangle([hx - 40, iy + 140, hx + 40, iy + 158], fill=IVORY,
                   outline=CHARCOAL, width=2)
    # chip + dotted route to a small map of China
    cx0, cy0 = x0 + 330, iy + 128
    draw.rectangle([cx0, cy0, cx0 + 52, cy0 + 52], fill=(30, 34, 44))
    draw.rectangle([cx0 + 16, cy0 + 16, cx0 + 36, cy0 + 36], fill=(212, 175, 55))
    for i in range(4):
        draw.line([cx0 + 8 + i * 12, cy0 - 8, cx0 + 8 + i * 12, cy0], fill=(212, 175, 55), width=3)
        draw.line([cx0 + 8 + i * 12, cy0 + 52, cx0 + 8 + i * 12, cy0 + 60], fill=(212, 175, 55), width=3)
    # dotted transport route arcing up to the China outline
    for t in range(0, 21):
        tt = t / 20
        px = cx0 + 26 + (x0 + w - 66 - (cx0 + 26)) * tt
        py = cy0 + 10 - 44 * (4 * tt * (1 - tt))
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=VERMILION)
    # simplified China outline
    china = [(x0 + w - 78, iy + 22), (x0 + w - 40, iy + 18), (x0 + w - 22, iy + 34),
             (x0 + w - 30, iy + 52), (x0 + w - 52, iy + 60), (x0 + w - 74, iy + 52),
             (x0 + w - 84, iy + 36)]
    draw.polygon(china, outline=VERMILION, width=3)
    draw.text((x0 + w - 66, iy + 66), "CHINA", font=font(BODY_B, 15), fill=VERMILION,
              anchor="mm")
    # small US flag accent, top left
    flag_us(draw, x0 + 8, iy + 8, 44, 26)


def panel_india(draw, x0, y0, w, h):
    """Bottom left: new Parliament, seating semicircle, women MPs, India map."""
    iy, ih = y0, 200
    draw.rectangle([x0, iy, x0 + w, iy + ih], fill=(238, 232, 214))
    # circular new Parliament building (smaller, higher, so arcs fit below)
    px, py, pr = x0 + 150, iy + 88, 64
    draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=STONE)
    draw.ellipse([px - pr + 12, py - pr + 12, px + pr - 12, py + pr - 12],
                 outline=(140, 110, 76), width=3)
    draw.ellipse([px - 20, py - 20, px + 20, py + 20], fill=(176, 140, 92))
    for a in range(0, 360, 30):
        import math
        r1, r2 = pr - 14, pr - 4
        x1 = px + r1 * math.cos(math.radians(a)); y1 = py + r1 * math.sin(math.radians(a))
        x2 = px + r2 * math.cos(math.radians(a)); y2 = py + r2 * math.sin(math.radians(a))
        draw.line([x1, y1, x2, y2], fill=(140, 110, 76), width=4)
    # seating semicircle expanding outward, below the building
    for r, col in ((76, (120, 120, 120)), (88, (90, 90, 90)), (100, (60, 60, 60))):
        draw.arc([px - r, py - r, px + r, py + r], 15, 165, fill=col, width=5)
    # women parliamentarians standing prominently in the foreground
    person(draw, x0 + 92, iy + ih - 4, 56, SAFFRON)
    person(draw, x0 + 140, iy + ih - 4, 62, (196, 60, 90))
    person(draw, x0 + 190, iy + ih - 4, 56, GREEN)
    # small outline of India with constituency boundary lines
    ix, iy2 = x0 + 330, iy + 96
    india = [(ix + 30, iy2), (ix + 66, iy2 + 6), (ix + 78, iy2 + 30), (ix + 66, iy2 + 58),
             (ix + 52, iy2 + 84), (ix + 44, iy2 + 96), (ix + 34, iy2 + 70),
             (ix + 14, iy2 + 48), (ix + 6, iy2 + 22)]
    draw.polygon(india, outline=CHARCOAL, width=3)
    draw.line([ix + 18, iy2 + 26, ix + 66, iy2 + 30], fill=CHARCOAL, width=2)
    draw.line([ix + 30, iy2 + 48, ix + 62, iy2 + 52], fill=CHARCOAL, width=2)
    draw.line([ix + 34, iy2 + 14, ix + 40, iy2 + 76], fill=CHARCOAL, width=2)
    # saffron / white / green accent bar
    draw.rectangle([x0 + 330, iy + 12, x0 + 396, iy + 22], fill=SAFFRON)
    draw.rectangle([x0 + 330, iy + 22, x0 + 396, iy + 32], fill=IVORY, outline=CHARCOAL)
    draw.rectangle([x0 + 330, iy + 32, x0 + 396, iy + 42], fill=GREEN)


def panel_elnino(draw, x0, y0, w, h):
    """Bottom right: Pacific globe, warm vermilion band, flood + tornado."""
    iy, ih = y0, 200
    draw.rectangle([x0, iy, x0 + w, iy + ih], fill=SKY)
    # globe centred on the Pacific
    gx, gy, gr = x0 + 150, iy + 92, 78
    globe = Image.new("RGBA", (gr * 2 + 4, gr * 2 + 4), (0, 0, 0, 0))
    gd = ImageDraw.Draw(globe)
    gd.ellipse([2, 2, gr * 2 + 2, gr * 2 + 2], fill=(64, 130, 196))
    # landmasses: Americas sliver left, Asia/Australia right
    gd.polygon([(6, 60), (30, 30), (44, 70), (36, 120), (14, 130)], fill=(96, 150, 90))
    gd.polygon([(118, 34), (152, 40), (156, 78), (132, 96), (116, 66)], fill=(96, 150, 90))
    gd.ellipse([118, 108, 146, 128], fill=(150, 140, 96))
    # broad vermilion band of warm equatorial water
    gd.rectangle([2, gr - 8, gr * 2 + 2, gr + 16], fill=VERMILION)
    gd.ellipse([2, 2, gr * 2 + 2, gr * 2 + 2], outline=CHARCOAL, width=4)
    mask = Image.new("L", (gr * 2 + 4, gr * 2 + 4), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([2, 2, gr * 2 + 2, gr * 2 + 2], fill=255)
    draw._image.paste(globe, (gx - gr - 2, gy - gr - 2), mask)
    # heavy rain, diagonal strokes
    for rx in range(x0 + 20, x0 + w - 20, 26):
        draw.line([rx, iy + 150, rx - 10, iy + 172], fill=(90, 130, 180), width=2)
    # flooded coastal neighbourhood: small houses half-submerged
    for hx, hw in ((x0 + 300, 56), (x0 + 366, 48)):
        draw.rectangle([hx, iy + 158, hx + hw, iy + 182], fill=(150, 120, 84))
        draw.polygon([(hx - 4, iy + 158), (hx + hw / 2, iy + 140), (hx + hw + 4, iy + 158)],
                     fill=(120, 70, 50))
    draw.arc([x0 + 280, iy + 172, x0 + w - 10, iy + 200], 200, 340, fill=(50, 110, 170), width=4)
    draw.arc([x0 + 290, iy + 184, x0 + w - 20, iy + 208], 200, 340, fill=(50, 110, 170), width=3)
    # distant tornado silhouette: funnel narrowing to the ground
    tx = x0 + 250
    draw.polygon([(tx - 24, iy + 126), (tx + 24, iy + 126), (tx + 16, iy + 152),
                  (tx + 6, iy + 176), (tx + 3, iy + 196), (tx - 3, iy + 196),
                  (tx - 6, iy + 176), (tx - 16, iy + 152)], fill=(90, 96, 104))
    draw.ellipse([tx - 26, iy + 120, tx + 26, iy + 134], fill=(90, 96, 104))


PANELS = [
    (panel_kyiv, "KYIV UNDER", "MISSILE ATTACK",
     "Russian strikes kill at least 10.", "Shopping centre and opera hit."),
    (panel_nvidia, "HUANG FACES", "SENATE GRILLING",
     "Nvidia chief discusses chips", "illegally transported into China."),
    (panel_india, "INDIA PASSES", "LANDMARK BILLS",
     "Boundary reform; women's quotas.", "MPs: 543 \u2192 about 850."),
    (panel_elnino, "RECORD EL NI\u00d1O", "NEARS ITS PEAK",
     "UN: strongest El Ni\u00f1o on record.", "Peak expected December\u2013January."),
]


def main():
    img = Image.new("RGB", (W, H), IVORY)
    draw = ImageDraw.Draw(img)
    # subtle paper texture, deterministic
    rng = random.Random(7)
    for _ in range(2200):
        x, y = rng.randint(0, W - 1), rng.randint(0, H - 1)
        draw.point((x, y), fill=PAPER_DARK if rng.random() < 0.5 else (250, 245, 236))

    # ---- masthead ----
    head_f = font(HEAD, 82)
    center(draw, W // 2, 44, "THE WORLD TODAY", head_f, CHARCOAL)
    date_f = font(BODY_B, 27)
    center(draw, W // 2, 138, "FRIDAY \u2022 4 DECEMBER 2026", date_f, CHARCOAL)
    draw.rectangle([MARGIN, 178, W - MARGIN, 184], fill=CHARCOAL)

    # ---- 2x2 grid ----
    grid_top, grid_h = 200, 784
    col_w, row_h = 462, 382
    gutter = 20
    # thick charcoal rules separating the panels
    draw.rectangle([512 - 3, grid_top, 512 + 3, grid_top + grid_h], fill=CHARCOAL)
    mid_y = grid_top + row_h + gutter // 2
    draw.rectangle([MARGIN, mid_y - 3, W - MARGIN, mid_y + 3], fill=CHARCOAL)

    head_f = font(HEAD, 42)
    cap_f = font(BODY, 25)
    origins = [(MARGIN, grid_top), (512 + 10, grid_top),
               (MARGIN, grid_top + row_h + gutter),
               (512 + 10, grid_top + row_h + gutter)]
    for (fn, h1, h2, c1, c2), (x0, y0) in zip(PANELS, origins):
        fn(draw, x0, y0, col_w, row_h)
        ty = y0 + 212
        center(draw, x0 + col_w // 2, ty, h1, head_f, CHARCOAL)
        center(draw, x0 + col_w // 2, ty + 48, h2, head_f, CHARCOAL)
        draw_caption(draw, x0 + col_w // 2, ty + 108, c1, cap_f, (64, 60, 54))
        draw_caption(draw, x0 + col_w // 2, ty + 140, c2, cap_f, (64, 60, 54))

    out = Path(__file__).parent / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
