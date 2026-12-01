#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — one square picture of the cutest
tiny robot buddy holding a cup of coffee.

Drawn programmatically with Pillow. Deterministic: running make_image.py
always produces the same entry.png (no randomness, no timestamps, no
network).

This is the offline regenerator for the picture. It is NOT imported by
main.py: the graded entrypoint is stdlib-only and simply copies the
committed entry.png to the harness output directory, because the grading
container has no Pillow and no network. Run this file locally (needs
Pillow) whenever the picture itself changes, then commit the regenerated
entry.png.

The picture: a tiny round robot with big happy eyes, blush cheeks and a
glowing heart on its chest screen, cradling a steaming cup of coffee with
both hands in a warm, cozy coffee-shop nook — built to read clearly as
"tiny robot + coffee cup" at a glance, even at game-icon size.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# ---- palette: warm coffee-shop tones ----
CREAM_TOP = (253, 240, 219)
CREAM_BOT = (247, 214, 178)
ARCH = (232, 164, 110)          # terracotta arch behind the robot
ARCH_DARK = (214, 138, 82)
WOOD = (176, 122, 74)           # table
WOOD_DARK = (150, 100, 58)
WOOD_LINE = (133, 88, 50)
ROBOT = (255, 248, 236)         # robot shell, warm white
ROBOT_SHADE = (243, 224, 196)
COPPER = (224, 120, 64)
COPPER_DARK = (196, 96, 44)
OUTLINE = (122, 74, 40)         # warm brown outline
INK = (58, 42, 30)              # eyes / coffee
BLUSH = (244, 150, 150)
HEART = (235, 90, 110)
SCREEN = (74, 58, 46)
COFFEE = (94, 58, 32)
BEAN = (110, 70, 38)
TITLE = (122, 74, 40)

SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def heart_points(cx, cy, s):
    """Parametric heart, scaled by s, centred at (cx, cy)."""
    pts = []
    for i in range(121):
        t = 2 * math.pi * i / 120
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t)
             - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * s / 16.0, cy - y * s / 16.0))
    return pts


def draw_heart(d, cx, cy, s, fill):
    d.polygon(heart_points(cx, cy, s), fill=fill)


def steam_curve(d, cx, y_top, y_bot, amp, phase, width, fill):
    """One wavy steam column, rising from y_bot to y_top."""
    pts = []
    steps = 60
    for i in range(steps + 1):
        t = i / steps
        y = y_bot - (y_bot - y_top) * t
        x = cx + amp * math.sin(2 * math.pi * (t * 1.6) + phase)
        pts.append((x, y))
    d.line(pts, fill=fill, width=width, joint="curve")


def coffee_bean(img, cx, cy, rx, ry, angle_deg):
    """A coffee bean: brown ellipse with a pale centre crease."""
    bean = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    b = ImageDraw.Draw(bean)
    b.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=BEAN + (255,))
    # crease: a pale curved line across the bean
    pts = []
    for i in range(21):
        t = i / 20
        x = cx - rx * 0.7 + 1.4 * rx * t
        y = cy + 0.35 * ry * math.sin(math.pi * t)
        pts.append((x, y))
    b.line(pts, fill=(232, 205, 170, 255), width=5, joint="curve")
    bean = bean.rotate(angle_deg, center=(cx, cy), resample=Image.BICUBIC)
    img.paste(bean, (0, 0), bean)


def main():
    img = Image.new("RGB", (W, H), CREAM_TOP)
    d = ImageDraw.Draw(img)

    # ---- warm vertical gradient background ----
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp(CREAM_TOP, CREAM_BOT, y / H))

    # ---- soft glow behind the robot ----
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    for r, alpha in ((430, 26), (360, 34), (290, 44)):
        g.ellipse([512 - r, 540 - r, 512 + r, 540 + r],
                  fill=(255, 244, 214, alpha))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img)

    # ---- cozy arch nook ----
    d.rounded_rectangle([172, 150, 852, 880], radius=340, fill=ARCH)
    d.rounded_rectangle([172, 150, 852, 880], radius=340,
                        outline=ARCH_DARK, width=5)
    # inner arch line
    d.rounded_rectangle([196, 174, 828, 880], radius=316,
                        outline=(244, 196, 150), width=4)

    # ---- hanging string lights across the arch ----
    light_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lg = ImageDraw.Draw(light_layer)
    for i in range(9):
        t = i / 8
        x = 240 + 544 * t
        y = 190 + 42 * math.sin(math.pi * t) + 8
        lg.line([(240 + 544 * (i - 1) / 8 if i else 240,
                  190 + 42 * math.sin(math.pi * max(t - 1 / 8, 0)) + 8),
                 (x, y)], fill=(122, 74, 40, 255), width=3)
        lg.ellipse([x - 9, y + 2, x + 9, y + 20],
                   fill=(255, 214, 130, 255), outline=(196, 140, 60, 255),
                   width=2)
    img.paste(light_layer, (0, 0), light_layer)
    d = ImageDraw.Draw(img)

    # ---- title ----
    title = "TINY ROBOT COFFEE BUDDY"
    tf = font(SANS_BOLD, 46)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 52), title, font=tf, fill=TITLE)
    sub = "freshly brewed, just for you"
    sf = font(SERIF_IT, 27)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 106), sub, font=sf, fill=(150, 102, 66))

    # ---- wooden table ----
    d.rectangle([0, 850, W, H], fill=WOOD)
    d.rectangle([0, 850, W, 862], fill=WOOD_DARK)
    for x in (256, 512, 768):
        d.line([(x, 862), (x, H)], fill=WOOD_LINE, width=3)
    d.line([(0, 930), (W, 930)], fill=WOOD_LINE, width=2)

    # ---- robot shadow on the table ----
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = ImageDraw.Draw(shadow)
    sh.ellipse([330, 880, 694, 936], fill=(90, 55, 25, 90))
    img.paste(shadow, (0, 0), shadow)
    d = ImageDraw.Draw(img)

    # ---- robot: antenna with a coffee-bean tip ----
    d.line([(512, 268), (512, 208)], fill=OUTLINE, width=10)
    d.ellipse([488, 178, 536, 226], fill=COPPER, outline=OUTLINE, width=5)
    d.ellipse([498, 188, 516, 206], fill=(255, 190, 140))

    # ---- robot: ears ----
    d.ellipse([288, 396, 340, 448], fill=COPPER, outline=OUTLINE, width=5)
    d.ellipse([684, 396, 736, 448], fill=COPPER, outline=OUTLINE, width=5)

    # ---- robot: head ----
    d.rounded_rectangle([318, 268, 706, 566], radius=96, fill=ROBOT,
                        outline=OUTLINE, width=6)
    # head top highlight
    d.rounded_rectangle([340, 288, 684, 330], radius=20, fill=(255, 255, 255))
    # face panel
    d.rounded_rectangle([352, 330, 672, 540], radius=60, fill=(255, 252, 244))

    # ---- eyes: big, happy, glossy ----
    for ecx in (440, 584):
        d.ellipse([ecx - 46, 372, ecx + 46, 470], fill=INK)
        d.ellipse([ecx - 18, 384, ecx + 12, 414], fill=(255, 255, 255))
        d.ellipse([ecx + 20, 430, ecx + 34, 444], fill=(255, 255, 255))
    # blush cheeks
    for ccx in (392, 632):
        d.ellipse([ccx - 30, 486, ccx + 30, 514], fill=BLUSH)
    # smile
    d.arc([472, 470, 552, 530], start=15, end=165, fill=INK, width=7)

    # ---- robot: body ----
    d.rounded_rectangle([336, 566, 688, 872], radius=72, fill=ROBOT,
                        outline=OUTLINE, width=6)
    d.rounded_rectangle([360, 588, 664, 640], radius=24, fill=ROBOT_SHADE)
    # belly panel
    d.rounded_rectangle([372, 660, 652, 850], radius=44, fill=(255, 252, 244),
                        outline=(232, 205, 170), width=3)

    # ---- chest screen with a glowing heart ----
    d.rounded_rectangle([428, 676, 596, 800], radius=28, fill=SCREEN,
                        outline=OUTLINE, width=5)
    draw_heart(d, 512, 742, 44, HEART)
    d.ellipse([486, 716, 500, 730], fill=(255, 170, 185))

    # ---- little rivets on the body ----
    for rx in (392, 632):
        d.ellipse([rx - 9, 604, rx + 9, 622], fill=COPPER,
                  outline=OUTLINE, width=3)

    # ---- robot: feet ----
    d.rounded_rectangle([392, 856, 478, 908], radius=22, fill=COPPER,
                        outline=OUTLINE, width=5)
    d.rounded_rectangle([546, 856, 632, 908], radius=22, fill=COPPER,
                        outline=OUTLINE, width=5)

    # ---- arms reaching in to hold the cup ----
    d.line([(352, 640), (440, 748)], fill=COPPER, width=40)
    d.line([(672, 640), (584, 748)], fill=COPPER, width=40)
    d.ellipse([332, 620, 372, 660], fill=COPPER, outline=OUTLINE, width=4)
    d.ellipse([652, 620, 692, 660], fill=COPPER, outline=OUTLINE, width=4)
    # hands gripping the cup
    d.ellipse([420, 728, 462, 770], fill=ROBOT, outline=OUTLINE, width=5)
    d.ellipse([562, 728, 604, 770], fill=ROBOT, outline=OUTLINE, width=5)

    # ---- coffee cup, held out front ----
    # saucer
    d.ellipse([408, 812, 616, 852], fill=(255, 252, 244),
              outline=OUTLINE, width=5)
    # handle (right side)
    d.arc([560, 726, 640, 806], start=300, end=60, fill=OUTLINE, width=14)
    d.arc([560, 726, 640, 806], start=300, end=60, fill=(255, 252, 244),
          width=6)
    # cup body, slightly tapered
    d.polygon([(432, 700), (592, 700), (578, 826), (446, 826)],
              fill=(255, 252, 244), outline=OUTLINE)
    d.line([(432, 700), (446, 826)], fill=OUTLINE, width=5)
    d.line([(592, 700), (578, 826)], fill=OUTLINE, width=5)
    d.line([(446, 826), (578, 826)], fill=OUTLINE, width=5)
    # terracotta band with a heart
    d.polygon([(438, 748), (586, 748), (582, 790), (442, 790)], fill=COPPER)
    draw_heart(d, 512, 769, 15, (255, 248, 236))
    # coffee surface
    d.ellipse([436, 692, 588, 722], fill=COFFEE, outline=OUTLINE, width=4)
    d.ellipse([470, 700, 540, 712], fill=(140, 92, 52))
    # latte swirl
    d.arc([478, 698, 546, 716], start=200, end=340, fill=(232, 205, 170),
          width=4)

    # ---- steam curls rising from the cup ----
    steam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    st = ImageDraw.Draw(steam)
    steam_curve(st, 470, 560, 700, 16, 0.0, 8, (255, 255, 255, 200))
    steam_curve(st, 512, 540, 700, 20, 1.4, 9, (255, 255, 255, 220))
    steam_curve(st, 554, 560, 700, 16, 2.6, 8, (255, 255, 255, 200))
    img.paste(steam, (0, 0), steam)
    d = ImageDraw.Draw(img)

    # ---- two tiny floating hearts above the steam ----
    draw_heart(d, 636, 600, 13, HEART)
    draw_heart(d, 392, 566, 10, (244, 150, 150))

    # ---- coffee beans scattered on the table ----
    coffee_bean(img, 250, 920, 30, 20, -25)
    coffee_bean(img, 790, 928, 30, 20, 20)
    coffee_bean(img, 726, 896, 24, 16, 55)

    # ---- thin frame ----
    d.rectangle([10, 10, W - 11, H - 11], outline=(122, 74, 40), width=4)

    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
