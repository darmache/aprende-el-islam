# -*- coding: utf-8 -*-
"""Generated offline illustrations for the wudu lesson steps.

Dibujos vectoriales sencillos (PIL) en el estilo oscuro de la app; se
guardan como PNG en assets/lessons/wudu/images para funcionar sin red.
"""
import os

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "app", "src", "main", "assets", "lessons", "wudu", "images")

W, H, S = 1200, 760, 2
BG = (16, 32, 41)
PANEL = (29, 55, 67)
EDGE = (41, 80, 93)
WATER = (92, 201, 232)
WATER_DARK = (58, 150, 185)
GREEN = (127, 214, 176)
GOLD = (232, 200, 106)
SKIN = (224, 235, 235)
SKIN_DARK = (186, 207, 210)
TEXT = (234, 246, 247)


def canvas():
    im = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(
        (24 * S, 24 * S, (W - 24) * S, (H - 24) * S),
        radius=36 * S, fill=PANEL, outline=EDGE, width=2 * S,
    )
    return im, d


def save(im, name):
    im.resize((W, H), Image.Resampling.LANCZOS).save(os.path.join(OUT, name), "PNG")
    print("image:", name)


def drop(d, x, y, r, color=WATER):
    x, y, r = x * S, y * S, r * S
    d.ellipse((x - r, y - r * 0.25, x + r, y + r), fill=color)
    d.polygon(
        [(x, y - r * 1.75), (x - r * 0.9, y + r * 0.1), (x + r * 0.9, y + r * 0.1)],
        fill=color,
    )


def stream(d, points, width=10, color=WATER):
    d.line([(x * S, y * S) for x, y in points], fill=color, width=width * S, joint="curve")


def halo(d, x, y, r):
    x, y, r = x * S, y * S, r * S
    d.ellipse((x - r, y - r, x + r, y + r), outline=GREEN, width=5 * S)


def hand(d, x, y, s=1.0, flip=False, color=SKIN):
    """Palm with fingers pointing up, at center (x, y)."""
    k = -1 if flip else 1
    p = lambda dx, dy: ((x + k * dx * s) * S, (y + dy * s) * S)
    def box(dx0, dy0, dx1, dy1):
        x0, y0 = p(dx0, dy0)
        x1, y1 = p(dx1, dy1)
        a, b = sorted((x0, x1))
        c, e = sorted((y0, y1))
        return (a, c, b, e)

    d.rounded_rectangle(
        box(-46, -12, 46, 92), radius=20 * s * S, fill=color, outline=SKIN_DARK,
        width=3 * S,
    )
    for dx, top in ((-34, -62), (-12, -82), (11, -76), (32, -54)):
        d.rounded_rectangle(
            box(dx - 10, top, dx + 10, 6), radius=10 * s * S, fill=color,
            outline=SKIN_DARK, width=2 * S,
        )
    d.polygon(
        [p(-44, 8), p(-78, -30), p(-64, -44), p(-34, -10)], fill=color,
        outline=SKIN_DARK,
    )


def water_over_hands(d):
    for x in (420, 780):
        hand(d, x, 470, 1.35, flip=(x > 600))
    for x, y in ((420, 290), (455, 240), (385, 250), (780, 290), (815, 240), (745, 250)):
        drop(d, x, y, 20)
    stream(d, [(320, 150), (350, 200), (420, 260)], 9)
    stream(d, [(880, 150), (850, 200), (780, 260)], 9)
    for i in range(3):
        d.arc(((430 + i * 18) * S, (400 - i * 16) * S, (500 + i * 18) * S, (470 - i * 16) * S),
              start=200, end=340, fill=GOLD, width=6 * S)


def mouth(d):
    d.ellipse((370 * S, 150 * S, 830 * S, 610 * S), fill=SKIN, outline=SKIN_DARK, width=4 * S)
    d.arc((450 * S, 250 * S, 560 * S, 350 * S), start=180, end=360, fill=EDGE, width=7 * S)
    d.arc((640 * S, 250 * S, 750 * S, 350 * S), start=180, end=360, fill=EDGE, width=7 * S)
    d.line([(600 * S, 260 * S), (560 * S, 410 * S), (640 * S, 410 * S)], fill=SKIN_DARK, width=6 * S)
    d.ellipse((500 * S, 475 * S, 700 * S, 535 * S), fill=(109, 56, 61))
    halo(d, 600, 505, 120)
    for x, y in ((540, 300), (600, 250), (660, 300)):
        drop(d, x, y, 22)
    stream(d, [(600, 330), (600, 420), (600, 470)], 11)
    for i in range(3):
        drop(d, 470 + i * 130, 605, 14, WATER_DARK)


def nose(d):
    d.ellipse((370 * S, 150 * S, 830 * S, 610 * S), fill=SKIN, outline=SKIN_DARK, width=4 * S)
    d.arc((450 * S, 250 * S, 560 * S, 350 * S), start=180, end=360, fill=EDGE, width=7 * S)
    d.arc((640 * S, 250 * S, 750 * S, 350 * S), start=180, end=360, fill=EDGE, width=7 * S)
    d.line([(600 * S, 250 * S), (565 * S, 420 * S), (635 * S, 420 * S)], fill=SKIN_DARK, width=6 * S)
    halo(d, 600, 390, 95)
    for x, y in ((560, 250), (600, 210), (640, 250)):
        drop(d, x, y, 22)
    for x, y in ((510, 470), (600, 500), (690, 470)):
        drop(d, x, y, 16, WATER_DARK)


def face(d):
    d.ellipse((380 * S, 130 * S, 820 * S, 620 * S), fill=SKIN, outline=SKIN_DARK, width=4 * S)
    halo(d, 600, 375, 245)
    d.arc((450 * S, 255 * S, 550 * S, 330 * S), start=180, end=360, fill=EDGE, width=7 * S)
    d.arc((650 * S, 255 * S, 750 * S, 330 * S), start=180, end=360, fill=EDGE, width=7 * S)
    d.line([(600 * S, 270 * S), (570 * S, 400 * S), (630 * S, 400 * S)], fill=SKIN_DARK, width=6 * S)
    d.arc((520 * S, 450 * S, 680 * S, 520 * S), start=20, end=160, fill=(109, 56, 61), width=8 * S)
    for x in (410, 600, 790):
        stream(d, [(x, 120), (x + (20 if x != 600 else 0), 200), (x, 280)], 10)
        drop(d, x, 310, 19)


def arms(d):
    d.line([(380 * S, 620 * S), (380 * S, 400 * S), (420 * S, 250 * S)],
           fill=SKIN, width=64 * S, joint="curve")
    d.line([(820 * S, 620 * S), (820 * S, 400 * S), (780 * S, 250 * S)],
           fill=SKIN, width=64 * S, joint="curve")
    d.line((330 * S, 400 * S, 430 * S, 400 * S), fill=GOLD, width=6 * S)
    d.line((770 * S, 400 * S, 870 * S, 400 * S), fill=GOLD, width=6 * S)
    halo(d, 380, 400, 55)
    halo(d, 820, 400, 55)
    hand(d, 420, 190, 0.85)
    hand(d, 780, 190, 0.85, flip=True)
    for x in (300, 380, 460, 740, 820, 900):
        drop(d, x, 140 if x < 600 else 140, 17)


def head_wipe(d):
    d.ellipse((410 * S, 200 * S, 790 * S, 580 * S), fill=SKIN, outline=SKIN_DARK, width=4 * S)
    d.arc((430 * S, 210 * S, 770 * S, 470 * S), start=190, end=350, fill=EDGE, width=9 * S)
    d.arc((450 * S, 255 * S, 550 * S, 340 * S), start=180, end=360, fill=EDGE, width=6 * S)
    d.arc((650 * S, 255 * S, 750 * S, 340 * S), start=180, end=360, fill=EDGE, width=6 * S)
    d.line([(600 * S, 270 * S), (570 * S, 410 * S), (630 * S, 410 * S)], fill=SKIN_DARK, width=6 * S)
    for x, y in ((600, 170), (520, 200), (680, 200)):
        drop(d, x, y, 20)
    d.arc((350 * S, 150 * S, 850 * S, 520 * S), start=200, end=320, fill=GOLD, width=9 * S)
    d.arc((350 * S, 220 * S, 850 * S, 590 * S), start=200, end=320, fill=GREEN, width=9 * S)


def ear_wipe(d):
    for cx in (420, 780):
        d.ellipse(((cx - 110) * S, 210 * S, (cx + 110) * S, 550 * S),
                  fill=SKIN, outline=SKIN_DARK, width=4 * S)
        d.arc(((cx - 70) * S, 250 * S, (cx + 70) * S, 500 * S),
              start=270, end=450, fill=SKIN_DARK, width=10 * S)
        d.arc(((cx - 35) * S, 300 * S, (cx + 35) * S, 450 * S),
              start=270, end=450, fill=SKIN_DARK, width=8 * S)
        halo(d, cx, 380, 130)
    for x in (420, 780):
        drop(d, x, 165, 19)


def foot_wipe(d):
    for cx in (450, 780):
        d.ellipse(((cx - 120) * S, 280 * S, (cx + 120) * S, 610 * S),
                  fill=SKIN, outline=SKIN_DARK, width=4 * S)
        for i in range(5):
            x = cx - 80 + i * 40
            d.ellipse(((x - 17) * S, 245 * S, (x + 17) * S, 305 * S),
                      fill=SKIN, outline=SKIN_DARK, width=3 * S)
        halo(d, cx, 470, 145)
        for dx in (-60, 60):
            stream(d, [(cx + dx, 180), (cx + dx, 260), (cx + dx // 2, 330)], 9)
    for x, y in ((400, 160), (450, 130), (500, 160), (730, 160), (780, 130), (830, 160)):
        drop(d, x, y, 16)


def shahada(d):
    hand(d, 430, 500, 1.25)
    hand(d, 770, 500, 1.25, flip=True)
    for x, y in ((600, 160), (520, 200), (680, 200), (440, 250), (760, 250)):
        d.ellipse(((x - 9) * S, (y - 9) * S, (x + 9) * S, (y + 9) * S), fill=GOLD)
    for r in (110, 170, 230):
        d.arc(((600 - r) * S, (320 - r) * S, (600 + r) * S, (320 + r) * S),
              start=200, end=340, fill=GOLD, width=5 * S)
    d.ellipse((560 * S, 280 * S, 640 * S, 360 * S), outline=GREEN, width=6 * S)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, painter in [
        ("step_hands.png", water_over_hands),
        ("step_mouth.png", mouth),
        ("step_nose.png", nose),
        ("step_face.png", face),
        ("step_arms.png", arms),
        ("step_head.png", head_wipe),
        ("step_ears.png", ear_wipe),
        ("step_feet.png", foot_wipe),
        ("step_shahada.png", shahada),
    ]:
        im, d = canvas()
        painter(d)
        save(im, name)


if __name__ == "__main__":
    main()
