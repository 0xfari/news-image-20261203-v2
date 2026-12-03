"""Render the front page for news-image-20261203: five stories, 3 Dec 2026."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
RED = (176, 32, 32)
GREY = (110, 110, 110)
SKY = (183, 208, 228)
PALE = (205, 224, 238)
WATER = (44, 110, 160)
SAND = (214, 186, 140)
TENT = (196, 164, 110)
TENT_DARK = (150, 122, 72)
GREEN = (46, 125, 50)
CREAM = (250, 240, 210)
WHITE = (255, 255, 255)
BROWN = (120, 82, 40)
GROUND = (122, 110, 92)
SMOKE = (150, 150, 150)
LIGHT_SQ = (240, 217, 181)
DARK_SQ = (181, 136, 99)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fb(size):
    return ImageFont.truetype(BOLD, size)


def fr(size):
    return ImageFont.truetype(REG, size)


def wrap_lines(text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, lines, fnt, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def centre(d, cx, y, text, fnt, fill):
    d.text((cx - d.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- header ----
centre(d, 512, 24, "THE WORLD IN ONE PAGE", fb(28), NAVY)
centre(d, 512, 50, "3 DECEMBER 2026", fb(58), INK)
centre(d, 512, 122, "THURSDAY \u2022 FIVE STORIES FROM AROUND THE WORLD", fr(20), GREY)
d.line([(24, 148), (1000, 148)], fill=RED, width=3)

# ---- lead panel: Kyiv ----
d.rectangle([24, 164, 1000, 452], fill=WHITE, outline=INK, width=3)
d.rectangle([40, 180, 470, 436], fill=SKY)
d.rectangle([40, 412, 470, 436], fill=GROUND)
tops = [330, 295, 350, 315, 345, 305]
for i, top in enumerate(tops):
    x0 = 48 + i * 70
    d.rectangle([x0, top, x0 + 62, 412], fill=NAVY)
    for wy in range(top + 12, 404, 16):
        for wx in range(x0 + 10, x0 + 56, 16):
            d.rectangle([wx, wy, wx + 5, wy + 5], fill=CREAM)
# red crack on the third block
d.line([(219, 350), (210, 366), (226, 382), (212, 397), (222, 412)], fill=RED, width=3)
# smoke above the damaged block
for (sx, sy, ex, ey) in [(196, 268, 234, 292), (214, 242, 258, 266), (186, 222, 224, 246), (228, 268, 262, 290)]:
    d.ellipse([sx, sy, ex, ey], fill=SMOKE)
# Ukrainian flag on a pole at the skyline's top right
d.line([(438, 200), (438, 412)], fill=INK, width=3)
d.rectangle([438, 205, 462, 214], fill=(0, 91, 187))
d.rectangle([438, 214, 462, 223], fill=(255, 213, 0))
# lead text
d.text((500, 182), "KYIV \u2014 UKRAINE", font=fb(36), fill=RED)
y = block(d, 500, 228, wrap_lines("German embassy damaged as Russian strikes kill 24", fb(36), 484), fb(36), INK, 42)
block(d, 500, 366, wrap_lines("Strikes hit the capital overnight; the toll and the embassy damage confirmed today.", fr(21), 484), fr(21), GREY, 25)

# ---- row 2: Gaza ----
d.rectangle([24, 468, 500, 712], fill=WHITE, outline=INK, width=3)
d.rectangle([40, 484, 484, 556], fill=PALE)
d.rectangle([40, 556, 484, 588], fill=SAND)
for rx in range(56, 470, 42):
    d.line([(rx, 492), (rx - 10, 540)], fill=(140, 170, 200), width=2)
for tx in (110, 240, 370):
    d.polygon([(tx, 512), (tx - 30, 556), (tx + 30, 556)], fill=TENT, outline=TENT_DARK)
    d.polygon([(tx - 6, 556), (tx + 6, 556), (tx, 540)], fill=TENT_DARK)
d.rectangle([40, 566, 484, 588], fill=WATER)
for ax in range(52, 470, 44):
    d.arc([ax, 560, ax + 40, 584], 180, 360, fill=WHITE, width=2)
d.text((40, 594), "GAZA", font=fb(20), fill=WATER)
block(d, 40, 620, wrap_lines("Storm floods 20,000 tents as winter bites", fb(23), 444), fb(23), INK, 28)
block(d, 40, 678, wrap_lines("Families in makeshift camps face rising water.", fr(16), 444), fr(16), GREY, 20)

# ---- row 2: Türkiye ----
d.rectangle([524, 468, 1000, 712], fill=WHITE, outline=INK, width=3)
d.line([(560, 570), (970, 570)], fill=GREY, width=2)
d.line([(560, 498), (560, 570)], fill=GREY, width=2)
x = 560
while x < 970:
    d.line([(x, 520), (min(x + 12, 970), 520)], fill=GREEN, width=2)
    x += 20
d.text((936, 496), "30%", font=fb(16), fill=GREEN)
pts = [(580, 562), (640, 548), (700, 540), (760, 522), (820, 510), (880, 496), (940, 482)]
d.line(pts, fill=RED, width=3)
for (px, py) in pts:
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
d.text((540, 594), "T\u00dcRKIYE", font=fb(20), fill=GREEN)
block(d, 540, 620, wrap_lines("November inflation figures due today", fb(23), 444), fb(23), INK, 28)
block(d, 540, 678, wrap_lines("The 30% line is in focus as the data lands.", fr(16), 444), fr(16), GREY, 20)

# ---- row 3: Chess ----
d.rectangle([24, 728, 500, 948], fill=WHITE, outline=INK, width=3)
for r in range(8):
    for c in range(8):
        fill = LIGHT_SQ if (r + c) % 2 == 0 else DARK_SQ
        d.rectangle([40 + c * 20, 756 + r * 20, 40 + c * 20 + 20, 756 + r * 20 + 20], fill=fill)
d.rectangle([40, 756, 200, 916], outline=INK, width=2)
# white king on e4
d.ellipse([122, 838, 138, 854], fill=CREAM, outline=INK, width=2)
d.line([(130, 840), (130, 852)], fill=INK, width=2)
d.line([(124, 846), (136, 846)], fill=INK, width=2)
# black queen on f6
d.ellipse([142, 798, 158, 814], fill=INK)
d.polygon([(144, 800), (147, 792), (150, 799), (153, 792), (156, 800)], fill=INK)
d.text((216, 752), "CHESS", font=fb(20), fill=INK)
block(d, 216, 778, wrap_lines("Gukesh v Sindarov \u2014 Game 8 today", fb(24), 268), fb(24), INK, 29)
block(d, 216, 842, wrap_lines("World title match continues in the eighth game.", fr(18), 268), fr(18), GREY, 22)

# ---- row 3: Sudan ----
d.rectangle([524, 728, 1000, 948], fill=WHITE, outline=INK, width=3)
d.polygon([(548, 768), (618, 768), (612, 878), (548, 878)], fill=WHITE, outline=INK)
d.polygon([(628, 780), (698, 780), (702, 892), (624, 892)], fill=WHITE, outline=INK)
for gy in (792, 812, 832):
    d.rectangle([560, gy, 602, gy + 4], fill=(170, 170, 170))
for gy in (804, 824, 844):
    d.rectangle([640, gy, 682, gy + 4], fill=(170, 170, 170))
d.arc([545, 895, 695, 945], 180, 360, fill=SAND, width=3)
d.arc([560, 905, 680, 940], 180, 360, fill=SAND, width=3)
d.text((716, 752), "SUDAN", font=fb(20), fill=BROWN)
block(d, 716, 778, wrap_lines("UAE quits Sudan peace talks", fb(24), 268), fb(24), INK, 29)
block(d, 716, 842, wrap_lines("Abu Dhabi cites \u201cno real commitment to peace\u201d.", fr(18), 268), fr(18), GREY, 22)

# ---- footer ----
d.line([(24, 958), (1000, 958)], fill=INK, width=2)
foot = "The world on Thursday 3 December 2026 \u2014 the five stories leading the morning editions."
layer = Image.new("RGBA", (W, 48), (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)
lw = ld.textlength(foot, font=fr(19))
ld.text(((W - lw) / 2, 4), foot, font=fr(19), fill=GREY)
layer = layer.transform((W, 48), Image.AFFINE, (1, 0.2, 0, 0, 1, 0), resample=Image.BICUBIC)
img.paste(layer, (0, 966), layer)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG")
print("wrote", out)
