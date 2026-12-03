#!/usr/bin/env python3
"""Draw the 3 December 2026 front page: one 1024x1024 image, five stories.

PIL primitives only, no photos or copied art. Writes entry.png next to this script.
"""
import hashlib
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = "#F6F1E3"
INK = "#1A1A1A"
NAVY = "#14213D"
RED = "#B02020"
SKY = "#B7D0E4"
PALE = "#CFE3F2"
WATER = "#2C6EA0"
SAND = "#D6BA8C"
TENT = "#C4A46E"
GREEN = "#2E7D32"
GREY = "#6B6B6B"
GROUND = "#8A7A63"
CREAM = "#F5E9C8"
BROWN = "#8B5E34"
LIGHT_SQ = "#F0D9B5"
DARK_SQ = "#B58863"
RAIN = "#7FA8C9"
SMOKE = "#8E8E8E"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def regular(size):
    return font("DejaVuSans.ttf", size)


def italic(size):
    path = os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return regular(size)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, fnt, fill, max_w, lh):
    lines = wrap(d, text, fnt, max_w)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def centered(d, y, text, fnt, fill):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)


def dashed_hline(d, x0, x1, y, fill, width, dash=12, gap=8):
    x = x0
    while x < x1:
        d.line([(x, y), (min(x + dash, x1), y)], fill=fill, width=width)
        x += dash + gap


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    centered(d, 18, "THE WORLD IN ONE PAGE", bold(28), NAVY)
    centered(d, 54, "3 DECEMBER 2026", bold(58), INK)
    centered(d, 124, "THURSDAY \u2022 FIVE STORIES FROM AROUND THE WORLD",
             regular(20), GREY)
    d.line([(24, 150), (1000, 150)], fill=RED, width=4)

    # ---- lead panel: Kyiv ----
    d.rectangle([24, 164, 1000, 452], fill="white", outline=INK, width=3)
    d.rectangle([40, 180, 470, 436], fill=SKY)
    d.rectangle([40, 412, 470, 436], fill=GROUND)
    heights = [180, 220, 150, 200, 170, 240]
    xs = [44, 115, 186, 257, 328, 399]
    for x0, hgt in zip(xs, heights):
        top = 412 - hgt
        d.rectangle([x0, top, x0 + 62, 412], fill=NAVY)
        for wy in range(top + 12, 404, 22):
            for wx in range(x0 + 10, x0 + 54, 18):
                d.rectangle([wx, wy, wx + 5, wy + 5], fill=CREAM)
    # red crack on the third block
    d.line([(200, 262), (215, 285), (200, 310), (218, 335), (205, 360),
            (220, 385)], fill=RED, width=4)
    # smoke above the damaged block
    for box in [(185, 205, 225, 235), (215, 195, 255, 225),
                (235, 215, 270, 240), (200, 225, 240, 250)]:
        d.ellipse(box, fill=SMOKE)
    # Ukrainian flag on a pole at the skyline's top right
    d.line([(448, 176), (448, 215)], fill=INK, width=3)
    d.rectangle([448, 176, 486, 188], fill="#0057B7")
    d.rectangle([448, 188, 486, 200], fill="#FFD700")
    # lead text
    d.text((500, 184), "KYIV \u2014 UKRAINE", font=bold(36), fill=RED)
    y = block(d, 500, 228,
              "German embassy damaged as Russian strikes kill 24",
              bold(36), INK, 484, 44)
    block(d, 500, y + 12,
          "Strikes hit the capital overnight; the toll and the embassy "
          "damage confirmed today.",
          regular(21), GREY, 484, 28)

    # ---- row 2: Gaza + Türkiye ----
    d.rectangle([24, 468, 500, 712], fill="white", outline=INK, width=3)
    d.rectangle([524, 468, 1000, 712], fill="white", outline=INK, width=3)

    # Gaza illustration
    d.rectangle([36, 480, 488, 535], fill=PALE)
    for i in range(12):
        x0 = 60 + i * 36
        d.line([(x0, 485), (x0 - 14, 525)], fill=RAIN, width=2)
    d.rectangle([36, 535, 488, 572], fill=SAND)
    for cx in (110, 262, 414):
        d.polygon([(cx - 34, 572), (cx, 534), (cx + 34, 572)],
                  fill=TENT, outline=INK)
    d.rectangle([36, 572, 488, 588], fill=WATER)
    for cx in range(60, 480, 60):
        d.arc([cx - 18, 570, cx + 18, 590], 180, 360, fill="white", width=2)
    d.text((40, 594), "GAZA", font=bold(23), fill=WATER)
    y = block(d, 40, 622, "Storm floods 20,000 tents as winter bites",
              bold(23), INK, 444, 28)
    block(d, 40, y + 8, "Families in makeshift camps face rising water.",
          regular(16), GREY, 444, 21)

    # Türkiye illustration: chart with a rising line over a 30% threshold
    d.line([(560, 575), (960, 575)], fill=INK, width=2)
    d.line([(560, 480), (560, 575)], fill=INK, width=2)
    dashed_hline(d, 560, 960, 505, GREEN, 3)
    d.text((918, 480), "30%", font=bold(16), fill=GREEN)
    pts = [(580, 560), (660, 545), (740, 525), (820, 495), (900, 468)]
    d.line(pts, fill=RED, width=4)
    for px, py in pts:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED)
    d.text((540, 594), "T\u00dcRKIYE", font=bold(23), fill=GREEN)
    y = block(d, 540, 622, "November inflation figures due today",
              bold(23), INK, 444, 28)
    block(d, 540, y + 8, "The 30% line is in focus as the data lands.",
          regular(16), GREY, 444, 21)

    # ---- row 3: Chess + Sudan ----
    d.rectangle([24, 728, 500, 948], fill="white", outline=INK, width=3)
    d.rectangle([524, 728, 1000, 948], fill="white", outline=INK, width=3)

    # Chess board, white king on e4, black queen on f6
    bx, by, sq = 40, 756, 20
    for row in range(8):
        for col in range(8):
            fill = LIGHT_SQ if (row + col) % 2 == 0 else DARK_SQ
            d.rectangle([bx + col * sq, by + row * sq,
                         bx + (col + 1) * sq, by + (row + 1) * sq],
                        fill=fill)
    d.rectangle([bx, by, bx + 160, by + 160], outline=INK, width=2)
    kx, ky = bx + 4 * sq + 10, by + 4 * sq + 10
    d.ellipse([kx - 8, ky - 8, kx + 8, ky + 8], fill="#FFF8DC", outline=INK,
              width=2)
    d.line([(kx, ky - 8), (kx, ky + 8)], fill=INK, width=3)
    d.line([(kx - 8, ky), (kx + 8, ky)], fill=INK, width=3)
    qx, qy = bx + 5 * sq + 10, by + 2 * sq + 10
    d.polygon([(qx - 8, qy - 2), (qx - 4, qy - 12), (qx, qy - 4),
               (qx + 4, qy - 12), (qx + 8, qy - 2)], fill=INK)
    d.ellipse([qx - 8, qy - 6, qx + 8, qy + 8], fill=INK)
    d.text((216, 752), "CHESS", font=bold(24), fill=NAVY)
    y = block(d, 216, 782, "Gukesh v Sindarov \u2014 Game 8 today",
              bold(24), INK, 268, 30)
    block(d, 216, y + 8,
          "World title match continues in the eighth game.",
          regular(18), GREY, 268, 23)

    # Sudan: torn document + dunes
    d.rectangle([544, 758, 676, 812], fill="white", outline=INK, width=2)
    d.rectangle([556, 818, 688, 872], fill="white", outline=INK, width=2)
    d.line([(544, 812), (570, 806), (596, 814), (622, 808), (648, 814),
            (676, 808)], fill=INK, width=2)
    for ly in (772, 782, 792):
        d.line([(556, ly), (664, ly)], fill=GREY, width=3)
    for ly in (832, 842, 852):
        d.line([(568, ly), (676, ly)], fill=GREY, width=3)
    d.arc([540, 880, 700, 940], 180, 360, fill=SAND, width=3)
    d.arc([580, 895, 700, 945], 180, 360, fill=SAND, width=3)
    d.text((716, 752), "SUDAN", font=bold(24), fill=BROWN)
    y = block(d, 716, 782, "UAE quits Sudan peace talks",
              bold(24), INK, 268, 30)
    block(d, 716, y + 8,
          "Abu Dhabi cites \u201cno real commitment to peace\u201d.",
          regular(18), GREY, 268, 23)

    # ---- footer ----
    d.line([(24, 958), (1000, 958)], fill=INK, width=2)
    centered(d, 976,
             "The world on Thursday 3 December 2026 \u2014 the five stories "
             "leading the morning editions.",
             italic(19), GREY)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, optimize=True)
    data = out.read_bytes()
    print(f"wrote {out} {len(data)} bytes sha256="
          f"{hashlib.sha256(data).hexdigest()}")
    assert img.size == (1024, 1024), img.size
    assert len(data) <= 1048576, len(data)


if __name__ == "__main__":
    main()
