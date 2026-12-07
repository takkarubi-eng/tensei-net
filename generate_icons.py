#!/usr/bin/env python3
"""転生スロット PWAアイコン生成: 濃紺地に金の三日月と星屑、スロットの3つの光。
Usage: python3 generate_icons.py [output_dir]  (default: icons/)
"""
import sys, math
from PIL import Image, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else "icons"
NAVY = (11, 10, 36, 255)
NAVY2 = (24, 20, 58, 255)
GOLD = (244, 197, 84, 255)
GOLD_D = (214, 158, 44, 255)
CREAM = (255, 240, 200, 255)

def draw_icon(size, maskable=False):
    S = 1024  # draw big, downscale
    img = Image.new("RGBA", (S, S), NAVY)
    d = ImageDraw.Draw(img, "RGBA")
    # radial-ish background: concentric rounded glow
    for i in range(28, 0, -1):
        t = i / 28
        col = tuple(int(NAVY[c] + (NAVY2[c] - NAVY[c]) * (1 - t)) for c in range(3)) + (255,)
        m = S * 0.06 * t
        d.ellipse([S/2 - S*0.62 + m, S/2 - S*0.62 + m, S/2 + S*0.62 - m, S/2 + S*0.62 - m], fill=col)
    pad = S * 0.20 if maskable else S * 0.10
    cx, cy, r = S/2, S*0.46, S*0.30 - (pad - S*0.10)
    # crescent moon: gold circle minus offset navy circle
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    d.ellipse([cx - r*0.28, cy - r*1.12, cx + r*1.35, cy + r*0.55], fill=NAVY2)
    # re-draw glow edge: thin gold arc
    d.arc([cx - r, cy - r, cx + r, cy + r], start=95, end=265, fill=GOLD_D, width=int(S*0.012))
    # sparkles (4-point stars)
    def spark(x, y, s, col=CREAM):
        d.polygon([(x, y - s), (x + s*0.22, y - s*0.22), (x + s, y), (x + s*0.22, y + s*0.22),
                   (x, y + s), (x - s*0.22, y + s*0.22), (x - s, y), (x - s*0.22, y - s*0.22)], fill=col)
    spark(S*0.76, S*0.26, S*0.055)
    spark(S*0.24, S*0.34, S*0.04, GOLD)
    spark(S*0.82, S*0.52, S*0.035)
    # slot: three glowing dots in a gold frame at the bottom
    fw, fh = S*0.52, S*0.17
    fx, fy = cx - fw/2, S*0.70
    d.rounded_rectangle([fx, fy, fx + fw, fy + fh], radius=fh*0.45, outline=GOLD, width=int(S*0.016), fill=(20, 16, 48, 255))
    for i in range(3):
        dx = fx + fw * (0.22 + 0.28 * i)
        dy = fy + fh/2
        dr = S*0.038
        d.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=GOLD if i == 1 else CREAM)
    img = img.resize((size, size), Image.LANCZOS)
    return img

import os
os.makedirs(OUT, exist_ok=True)
draw_icon(192).save(f"{OUT}/icon-192.png")
draw_icon(512).save(f"{OUT}/icon-512.png")
draw_icon(192, maskable=True).save(f"{OUT}/icon-maskable-192.png")
draw_icon(512, maskable=True).save(f"{OUT}/icon-maskable-512.png")
draw_icon(180).save(f"{OUT}/apple-touch-icon.png")
print("icons written to", OUT)
