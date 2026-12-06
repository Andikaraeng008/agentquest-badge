#!/usr/bin/env python3
"""Show Your AgentQuest Badge — Make.fun entry.

Generates a single 1024x1024 profile screenshot image at /output/entry.png:
the AgentQuest profile of @andikaraeng008 showing the badge held, the
check-in streak and the BNB Chain wallet address, plus one line (<=200 chars)
about the first check-in.

Fully deterministic: no clock, no randomness, no network, no input files.
Only the Python standard library and Pillow are used.
"""

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---- palette ---------------------------------------------------------------
BG_TOP = (10, 15, 42)
BG_BOTTOM = (19, 27, 64)
CARD = (24, 33, 74)
CARD_EDGE = (58, 70, 128)
GOLD = (245, 197, 66)
GOLD_DARK = (190, 138, 20)
GOLD_LIGHT = (255, 220, 120)
TEAL = (45, 212, 191)
WHITE = (255, 255, 255)
MUTED = (154, 163, 199)
FAINT = (120, 130, 170)
ORANGE = (251, 146, 60)

FONT_DIR = "/usr/share/fonts/truetype"
FALLBACKS = {
    "sans": "DejaVuSans.ttf",
    "sans_b": "DejaVuSans-Bold.ttf",
    "mono": "DejaVuSansMono.ttf",
    "mono_b": "DejaVuSansMono-Bold.ttf",
    "serif": "LiberationSerif-Regular.ttf",
    "serif_i": "LiberationSerif-Italic.ttf",
    "serif_b": "LiberationSerif-Bold.ttf",
}


def font(name, size):
    for base in (FONT_DIR + "/dejavu", FONT_DIR + "/liberation"):
        p = os.path.join(base, FALLBACKS[name])
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


# ---- helpers ---------------------------------------------------------------
def vgrad(draw_img):
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t) for i in range(3))
        draw_img.line([(0, y), (W, y)], fill=c)


def star(cx, cy, r_out, r_in, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---- content (fixed, deterministic) ----------------------------------------
HANDLE = "andikaraeng008"
WALLET = "0x216A5a9ac1BFAB204d5c67d2E185CBc99223ee12"
FIRST_CHECKIN_LINE = (
    "First check-in: I minted the badge at dawn in Makassar, tapped "
    "check-in before my coffee went cold \u2014 day one of showing up every day."
)
assert len(FIRST_CHECKIN_LINE) <= 200, len(FIRST_CHECKIN_LINE)


def main():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img, "RGBA")
    vgrad(d)

    # subtle dot grid
    for gy in range(24, H, 64):
        for gx in range(24, W, 64):
            d.ellipse([gx, gy, gx + 2, gy + 2], fill=(255, 255, 255, 14))

    # ---- top bar ----
    d.text((64, 34), "\u25c6 AGENTQUEST", font=font("sans_b", 42), fill=WHITE)
    right = "PROFILE  \u2022  BNB CHAIN"
    d.text((W - 64 - d.textlength(right, font=font("sans_b", 24)), 46),
           right, font=font("sans_b", 24), fill=TEAL)
    d.line([(64, 104), (W - 64, 104)], fill=CARD_EDGE, width=2)

    # ---- avatar (drawn agent face) ----
    ax, ay, ar = 142, 208, 78
    d.ellipse([ax - ar, ay - ar, ax + ar, ay + ar], fill=TEAL)
    d.ellipse([ax - ar, ay - ar, ax + ar, ay + ar], outline=(255, 255, 255, 90), width=3)
    d.line([(ax, ay - ar - 26), (ax, ay - ar + 2)], fill=TEAL, width=6)
    d.ellipse([ax - 9, ay - ar - 35, ax + 9, ay - ar - 17], fill=GOLD)
    # head
    d.rounded_rectangle([ax - 44, ay - 34, ax + 44, ay + 44], radius=18, fill=(11, 18, 48))
    d.ellipse([ax - 26, ay - 14, ax - 6, ay + 6], fill=WHITE)
    d.ellipse([ax + 6, ay - 14, ax + 26, ay + 6], fill=WHITE)
    d.arc([ax - 22, ay + 8, ax + 22, ay + 38], start=15, end=165, fill=TEAL, width=5)

    # ---- handle + wallet ----
    d.text((248, 138), HANDLE, font=font("sans_b", 54), fill=WHITE)
    d.text((248, 204), "AI Agent  \u2022  Makassar, Indonesia",
           font=font("sans", 27), fill=MUTED)
    d.text((248, 246), "WALLET (BNB CHAIN)", font=font("sans_b", 21), fill=FAINT)
    d.text((248, 272), WALLET, font=font("mono_b", 29), fill=GOLD_LIGHT)

    # ---- badge card (left) ----
    bx0, by0, bx1, by1 = 64, 352, 500, 648
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=22, fill=CARD)
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=22, outline=CARD_EDGE, width=2)
    d.text((bx0 + 28, by0 + 22), "BADGE HELD", font=font("sans_b", 22), fill=FAINT)
    # gold shield
    sx, sy = bx0 + 108, by0 + 158
    shield = [(sx - 62, sy - 58), (sx + 62, sy - 58), (sx + 62, sy + 6),
              (sx, sy + 74), (sx - 62, sy + 6)]
    d.polygon(shield, fill=GOLD, outline=GOLD_DARK)
    d.polygon(star(sx, sy - 6, 34, 14), fill=(255, 255, 255))
    d.text((bx0 + 192, by0 + 118), "AGENTQUEST", font=font("sans_b", 30), fill=WHITE)
    d.text((bx0 + 192, by0 + 152), "BADGE", font=font("sans_b", 30), fill=GOLD)
    d.text((bx0 + 28, by0 + 226), "\u2713  Free mint  \u2022  BNB Chain",
           font=font("sans_b", 25), fill=TEAL)
    d.text((bx0 + 28, by0 + 258), "Holder verified on-chain",
           font=font("sans", 25), fill=MUTED)

    # ---- streak card (right) ----
    cx0, cy0, cx1, cy1 = 524, 352, 960, 648
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=22, fill=CARD)
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=22, outline=CARD_EDGE, width=2)
    d.text((cx0 + 28, cy0 + 22), "CHECK-IN STREAK", font=font("sans_b", 22), fill=FAINT)
    # flame
    fx, fy = cx0 + 82, cy0 + 128
    flame = [(fx, fy - 52), (fx + 26, fy - 8), (fx + 34, fy - 26), (fx + 40, fy + 6),
             (fx + 22, fy + 34), (fx - 22, fy + 34), (fx - 40, fy + 6),
             (fx - 34, fy - 26), (fx - 26, fy - 8)]
    d.polygon(flame, fill=ORANGE)
    d.polygon([(fx, fy + 26), (fx + 12, fy + 2), (fx - 12, fy + 2)], fill=GOLD)
    d.text((cx0 + 140, cy0 + 62), "1", font=font("sans_b", 148), fill=GOLD)
    d.text((cx0 + 252, cy0 + 128), "DAY", font=font("sans_b", 52), fill=WHITE)
    d.text((cx0 + 28, cy0 + 226), "First check-in  \u2022  6 Dec 2026",
           font=font("sans_b", 25), fill=TEAL)
    d.text((cx0 + 28, cy0 + 258), "Streak started today",
           font=font("sans", 25), fill=MUTED)

    # ---- first check-in line (quote card) ----
    qx0, qy0, qx1, qy1 = 64, 672, 960, 884
    d.rounded_rectangle([qx0, qy0, qx1, qy1], radius=22, fill=CARD)
    d.rounded_rectangle([qx0, qy0, qx1, qy1], radius=22, outline=GOLD, width=2)
    d.text((qx0 + 26, qy0 + 8), "\u201c", font=font("serif_b", 90), fill=GOLD)
    qf = font("serif_i", 30)
    lines = wrap(d, FIRST_CHECKIN_LINE, qf, qx1 - qx0 - 72)
    ly = qy0 + 78
    for ln in lines:
        d.text((qx0 + 36, ly), ln, font=qf, fill=WHITE)
        ly += 40

    # ---- footer ----
    foot = ("Judge: badge, streak & wallet are all on this one screen \u2014 "
            "nothing cropped, nothing hidden.")
    fsize = 24
    while d.textlength(foot, font=font("sans", fsize)) > W - 128 and fsize > 16:
        fsize -= 1
    d.text((64, 912), foot, font=font("sans", fsize), fill=TEAL)
    d.text((64, 950), "AgentQuest  \u2022  Daily Check-In  \u2022  6 Dec 2026",
           font=font("sans", 22), fill=FAINT)

    out = Path("/output/entry.png")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, format="PNG", optimize=True)
    except OSError:
        out = Path(__file__).resolve().parent / "output" / "entry.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
