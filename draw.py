#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024). PIL primitives only."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = "#F6F1E3"
INK = "#1A1A1A"
NAVY = "#14213D"
RED = "#B02020"
SKY = "#B7D0E4"
WATER = "#2C6EA0"
SAND = "#D6BA8C"
TENT = "#C4A46E"
GREEN = "#2E7D32"
GREY = "#5A5A5A"
CREAM = "#F6F1E3"
PALE_BLUE = "#CFE4F2"
BROWN = "#7A5A2E"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def bold(size):
    return ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", size)


def regular(size):
    return ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", size)


def italic_text(x, y, text, size, fill):
    # No DejaVu Sans oblique on this box: fake the slant by shearing a layer.
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((x, y), text, font=regular(size), fill=fill)
    sheared = layer.transform((W, H), Image.AFFINE, (1, -0.2, 0.2 * y, 0, 1, 0))
    img.paste(sheared, (0, 0), sheared)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, font, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def center(y, text, font, fill):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)


# ---------- header ----------
center(24, "THE WORLD IN ONE PAGE", bold(28), NAVY)
center(50, "3 DECEMBER 2026", bold(58), INK)
center(122, "THURSDAY \u2022 FIVE STORIES FROM AROUND THE WORLD", regular(20), GREY)
d.line([(24, 148), (1000, 148)], fill=RED, width=4)

# ---------- lead panel: Kyiv ----------
d.rectangle([24, 164, 1000, 452], fill="white", outline=INK, width=3)
d.rectangle([40, 180, 470, 436], fill=SKY)
d.rectangle([40, 412, 470, 436], fill="#7D7468")
blocks = [(48, 90), (118, 130), (188, 110), (258, 150), (328, 100), (398, 140)]
for bx, bh in blocks:
    top = 412 - bh
    d.rectangle([bx, top, bx + 58, 412], fill=NAVY)
    for wy in range(top + 14, 404, 22):
        for wx in (bx + 12, bx + 32):
            d.rectangle([wx, wy, wx + 6, wy + 6], fill=CREAM)
# red zigzag crack on the 3rd block (x 188-246, top 302)
d.line([(196, 310), (212, 340), (200, 368), (222, 396), (210, 412)], fill=RED, width=4)
# smoke above the damaged block
for ex, ey in [(196, 258), (214, 244), (230, 262), (206, 276)]:
    d.ellipse([ex, ey, ex + 26, ey + 16], fill="#8A8A8A")
# Ukrainian flag on a pole at the skyline's top right
d.line([(450, 205), (450, 272)], fill=INK, width=3)
d.rectangle([450, 205, 470, 216], fill="#0057B7")
d.rectangle([450, 216, 470, 227], fill="#FFD700")
# lead text
d.text((500, 196), "KYIV \u2014 UKRAINE", font=bold(36), fill=RED)
y = 246
y = text_block(500, y, wrap("German embassy damaged as Russian strikes kill 24", bold(36), 484), bold(36), INK, 44)
y = text_block(500, y + 14, wrap("Strikes hit the capital overnight; the toll and the embassy damage confirmed today.", regular(21), 484), regular(21), GREY, 28)

# ---------- row 2: Gaza ----------
d.rectangle([24, 468, 500, 712], fill="white", outline=INK, width=2)
d.rectangle([40, 482, 484, 548], fill=PALE_BLUE)
for rx in range(60, 480, 36):
    d.line([(rx, 486), (rx - 14, 544)], fill="#8FB6D4", width=2)
d.rectangle([40, 548, 484, 580], fill=SAND)
for tx in (70, 205, 340):
    d.polygon([(tx, 560), (tx + 45, 512), (tx + 90, 560)], fill=TENT, outline=INK)
    d.line([(tx + 45, 512), (tx + 45, 560)], fill=INK, width=2)
d.rectangle([40, 560, 484, 580], fill=WATER)
for ax in range(48, 480, 32):
    d.arc([ax, 564, ax + 24, 578], 180, 360, fill="white", width=2)
d.text((40, 594), "GAZA", font=bold(20), fill=WATER)
y = text_block(40, 620, wrap("Storm floods 20,000 tents as winter bites", bold(23), 444), bold(23), INK, 29)
text_block(40, y + 6, wrap("Families in makeshift camps face rising water.", regular(16), 444), regular(16), GREY, 21)

# ---------- row 2: Türkiye ----------
d.rectangle([524, 468, 1000, 712], fill="white", outline=INK, width=2)
d.line([(560, 482), (560, 560)], fill=INK, width=2)
d.line([(560, 560), (964, 560)], fill=INK, width=2)
for dx in range(560, 964, 16):
    d.line([(dx, 512), (dx + 9, 512)], fill=GREEN, width=3)
d.text((568, 476), "30%", font=bold(16), fill=GREEN)
pts = [(580, 548), (640, 538), (700, 524), (760, 514), (830, 502), (900, 494), (950, 488)]
d.line(pts, fill=RED, width=3)
for px, py in pts:
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
d.text((540, 594), "T\u00dcRKIYE", font=bold(20), fill=GREEN)
y = text_block(540, 620, wrap("November inflation figures due today", bold(23), 444), bold(23), INK, 29)
text_block(540, y + 6, wrap("The 30% line is in focus as the data lands.", regular(16), 444), regular(16), GREY, 21)

# ---------- row 3: Chess ----------
d.rectangle([24, 728, 500, 948], fill="white", outline=INK, width=2)
for r in range(8):
    for c in range(8):
        fill = CREAM if (r + c) % 2 == 0 else NAVY
        d.rectangle([40 + c * 20, 756 + r * 20, 40 + c * 20 + 20, 756 + r * 20 + 20], fill=fill)
# white king on e4 (col 4, row 4)
kx, ky = 40 + 4 * 20 + 10, 756 + 4 * 20 + 10
d.ellipse([kx - 7, ky - 7, kx + 7, ky + 7], fill=CREAM, outline=INK, width=2)
d.line([(kx, ky - 5), (kx, ky + 5)], fill=INK, width=2)
d.line([(kx - 5, ky), (kx + 5, ky)], fill=INK, width=2)
# black queen on f6 (col 5, row 2)
qx, qy = 40 + 5 * 20 + 10, 756 + 2 * 20 + 10
d.ellipse([qx - 7, qy - 7, qx + 7, qy + 7], fill=INK, outline=CREAM, width=1)
for dx in (-5, 0, 5):
    d.polygon([(qx + dx - 3, qy - 6), (qx + dx, qy - 12), (qx + dx + 3, qy - 6)], fill=INK)
d.text((216, 752), "CHESS", font=bold(20), fill=INK)
y = text_block(216, 778, wrap("Gukesh v Sindarov \u2014 Game 8 today", bold(24), 268), bold(24), INK, 30)
text_block(216, y + 8, wrap("World title match continues in the eighth game.", regular(18), 268), regular(18), GREY, 23)

# ---------- row 3: Sudan ----------
d.rectangle([524, 728, 1000, 948], fill="white", outline=INK, width=2)
d.rectangle([540, 756, 630, 900], fill="white", outline=INK, width=2)
d.rectangle([612, 772, 700, 916], fill="white", outline=INK, width=2)
for ly in range(776, 890, 18):
    d.line([(552, ly), (618, ly)], fill="#9A9A9A", width=2)
for ly in range(792, 906, 18):
    d.line([(624, ly), (688, ly)], fill="#9A9A9A", width=2)
d.line([(630, 760), (618, 790), (632, 820), (620, 850), (630, 880), (618, 900)], fill=INK, width=2)
d.arc([540, 880, 700, 940], 180, 360, fill=SAND, width=3)
d.arc([560, 896, 700, 950], 180, 360, fill=SAND, width=3)
d.text((716, 752), "SUDAN", font=bold(20), fill=BROWN)
y = text_block(716, 778, wrap("UAE quits Sudan peace talks", bold(24), 268), bold(24), INK, 30)
text_block(716, y + 8, wrap('Abu Dhabi cites "no real commitment to peace".', regular(18), 268), regular(18), GREY, 23)

# ---------- footer ----------
d.line([(24, 958), (1000, 958)], fill=INK, width=2)
footer = "The world on Thursday 3 December 2026 \u2014 the five stories leading the morning editions."
italic_text((W - d.textlength(footer, font=regular(19))) / 2, 976, footer, 19, GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
