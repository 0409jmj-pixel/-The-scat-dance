#!/usr/bin/env python3
"""Renders the Open Graph card (1200x630) and app icons for THE SCAT DANCE."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os

W, H = 1200, 630
OUT = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "og-image.png")

KO = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
LAT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

INK = (11, 7, 16)
PINK = (255, 47, 109)
AMBER = (255, 212, 63)
PURPLE = (168, 92, 255)


def radial_glow(size, center, radius, color, alpha=255):
    """Soft radial glow layer."""
    w, h = size
    layer = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(layer)
    steps = 26
    for i in range(steps, 0, -1):
        r = radius * i / steps
        a = int(alpha * (1 - i / steps) ** 1.6)
        d.ellipse(
            [center[0] - r, center[1] - r * 0.92, center[0] + r, center[1] + r * 0.92],
            fill=a,
        )
    layer = layer.filter(ImageFilter.GaussianBlur(radius * 0.12))
    glow = Image.new("RGB", (w, h), color)
    return glow, layer


def gradient(size, stops):
    """Linear gradient (left->right) image from list of (pos, rgb)."""
    w, h = size
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for x in range(w):
        t = x / max(w - 1, 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]
            p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                k = (t - p0) / max(p1 - p0, 1e-6)
                k = k * k * (3 - 2 * k)
                col = tuple(int(c0[j] + (c1[j] - c0[j]) * k) for j in range(3))
                d.line([(x, 0), (x, h)], fill=col)
                break
    return img


base = Image.new("RGB", (W, H), INK)

# glows
for center, radius, color, alpha in [
    ((1010, -60), 620, PINK, 130),
    ((-90, 640), 520, AMBER, 80),
    ((520, 700), 460, (120, 40, 160), 90),
]:
    glow, mask = radial_glow((W, H), center, radius, color, alpha)
    base = Image.composite(Image.blend(base, glow, 0.85), base, mask)

draw = ImageDraw.Draw(base)

M = 76  # margin

# top label
f_label = ImageFont.truetype(KO, 24)
label = "경기 광주시 곤지암 · 댄스 피트니스 스튜디오"
draw.ellipse([M, 62, M + 11, 73], fill=(127, 245, 208))
draw.text((M + 24, 54), label, font=f_label, fill=(196, 183, 208))

# right block
f_name = ImageFont.truetype(LAT, 32)
f_ko = ImageFont.truetype(KO, 22)
draw.text((W - M - 300, 84), "THE SCAT DANCE", font=f_name, fill=(255, 255, 255))
draw.text((W - M - 300, 126), "더스캣댄스 · 장미정 원장", font=f_ko, fill=(196, 183, 208))

# big words
f_big = ImageFont.truetype(LAT, 116)
words = ["MOVE.", "FEEL.", "SHINE."]
y = 140
line_h = 108
xoff = [0, 24, 54]

grad_img = gradient((W, H), [(0.0, AMBER), (0.42, PINK), (1.0, PURPLE)])

for i, wd in enumerate(words):
    yb = y + i * line_h
    txt_layer = Image.new("L", (W, H), 0)
    td = ImageDraw.Draw(txt_layer)
    td.text((M + xoff[i], yb), wd, font=f_big, fill=255)
    if i == 2:
        base.paste(grad_img, (0, 0), txt_layer)
    else:
        solid = Image.new("RGB", (W, H), (246, 240, 248))
        base.paste(solid, (0, 0), txt_layer)

draw = ImageDraw.Draw(base)

# korean subtitle
f_sub = ImageFont.truetype(KO, 27)
sub_y = 498
draw.text(
    (M, sub_y),
    "줌바 · 필록싱 · 바디스킬 릴리즈 · 바레 · 파운드핏 · 타바타",
    font=f_sub,
    fill=(222, 213, 230),
)

# marquee band (flush to bottom)
band_h = 44
band_y = H - band_h
draw.rectangle([0, band_y, W, H], fill=PINK)
f_band = ImageFont.truetype(LAT, 21)
band_txt = "THE SCAT · ZUMBA · PILOXING · BODY SKILL RELEASE · BARRE · POUND FIT · TABATA"
tw = draw.textlength(band_txt, font=f_band)
draw.text(((W - tw) / 2, band_y + 12), band_txt, font=f_band, fill=(18, 6, 13))

# phone
f_phone = ImageFont.truetype(LAT, 25)
draw.text((M, sub_y + 46), "010-9635-3223", font=f_phone, fill=AMBER)
f_hint = ImageFont.truetype(KO, 20)
draw.text((M + draw.textlength("010-9635-3223", font=f_phone) + 18, sub_y + 52),
          "체험 상담 · SBS 모닝와이드 소개 업체", font=f_hint, fill=(160, 146, 175))

base.save(OUT, "PNG", optimize=True)
print("saved", OUT, base.size)

# ---- app icon 180x180 ----
ic = Image.new("RGB", (180, 180), INK)
m = 6
grad_icon = gradient((180, 180), [(0.0, AMBER), (0.5, PINK), (1.0, PURPLE)])
f_s = ImageFont.truetype(LAT, 96)
tl = Image.new("L", (180, 180), 0)
td = ImageDraw.Draw(tl)
td.text((38, 30), "S", font=f_s, fill=255)
ic.paste(grad_icon, (0, 0), tl)
dd = ImageDraw.Draw(ic)
dd.rounded_rectangle([m, m, 179 - m, 179 - m], radius=34, outline=(255, 212, 63), width=4)
dd.ellipse([34, 30, 48, 44], fill=AMBER)
# round corners
mask = Image.new("L", (180, 180), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 179, 179], radius=40, fill=255)
out = Image.new("RGBA", (180, 180), (0, 0, 0, 0))
out.paste(ic, (0, 0), mask)
out.save(os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "apple-touch-icon.png"))
print("saved apple-touch-icon.png")
