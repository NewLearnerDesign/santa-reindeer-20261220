#!/usr/bin/env python3
"""Santa's reindeer caught napping -- wordless picture (1200x900).

Rebuilt in-window after round 1 failed thinking_in_window (the
pre-open authoring session could not be entered). One huge sleeping
reindeer in the foreground: closed eyes, red nose, harness strap
half-buckled with the loose end and gold buckle dangling in the
snow, three big Z's drifting up, Santa's gift-loaded sleigh waiting
behind under a full moon. No lettering except the Z's, the gag.
"""
import os

from PIL import Image, ImageDraw

W, H = 1200, 900
SKY = (14, 26, 62)
SNOW = (238, 244, 252)
MOON = (250, 240, 200)
BROWN = (152, 98, 58)
DARK = (104, 63, 37)
CREAM = (242, 216, 172)
RED = (202, 40, 44)
GOLD = (246, 192, 60)
PINE = (32, 94, 56)
INK = (40, 26, 18)


def backdrop(d):
    d.rectangle([0, 0, W, H], fill=SKY)
    for x, y, r in [(80, 80, 4), (230, 55, 3), (410, 105, 4), (690, 65, 3),
                    (850, 125, 4), (1075, 65, 3), (550, 45, 3), (975, 205, 3),
                    (150, 190, 3), (620, 150, 3)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    d.ellipse([945, 55, 1135, 245], fill=MOON)
    d.ellipse([990, 100, 1032, 142], fill=(232, 218, 175))
    d.ellipse([1052, 162, 1088, 198], fill=(232, 218, 175))
    for x in range(-40, W, 95):
        d.polygon([(x, 645), (x + 48, 465), (x + 95, 645)], fill=PINE)
        d.rectangle([x + 40, 632, x + 55, 672], fill=DARK)
    d.rectangle([0, 640, W, H], fill=SNOW)
    d.ellipse([-220, 595, 720, 825], fill=(248, 251, 255))


def sleigh(d):
    # Waiting sleigh on the right: red hull, gold runners, gift pile.
    d.polygon([(755, 558), (1125, 558), (1062, 662), (818, 662)], fill=RED)
    d.rectangle([735, 528, 1145, 565], fill=(158, 28, 32))
    d.arc([715, 598, 905, 735], start=18, end=172, fill=GOLD, width=15)
    d.line([(755, 702), (1155, 702)], fill=GOLD, width=15)
    d.line([(858, 662), (858, 702)], fill=GOLD, width=12)
    d.line([(1042, 662), (1042, 702)], fill=GOLD, width=12)
    for x, y, s, c in [(798, 438, 92, (52, 120, 200)), (890, 418, 102, (60, 160, 90)),
                       (992, 448, 86, (240, 170, 40)), (845, 362, 76, (190, 70, 160))]:
        d.rectangle([x, y, x + s, y + s], fill=c)
        d.rectangle([x + s // 2 - 7, y, x + s // 2 + 7, y + s], fill=(255, 255, 255))
        d.rectangle([x, y + s // 2 - 7, x + s, y + s // 2 + 7], fill=(255, 255, 255))
    # Loose reins trailing from the sleigh toward the sleeper.
    d.line([(765, 572), (625, 645), (525, 622)], fill=DARK, width=9)


def reindeer(d):
    # Body sprawled on the snow, legs folded under.
    d.ellipse([115, 558, 645, 792], fill=BROWN)
    d.ellipse([218, 642, 562, 792], fill=CREAM)
    for x in (205, 298, 468, 548):
        d.rounded_rectangle([x, 740, x + 112, 792], radius=24, fill=DARK)
        d.ellipse([x + 80, 748, x + 120, 792], fill=(60, 38, 24))
    d.polygon([(128, 602), (58, 560), (90, 652)], fill=BROWN)
    d.ellipse([50, 546, 96, 592], fill=(255, 255, 255))
    # Big head resting down at the left.
    d.ellipse([88, 378, 472, 702], fill=BROWN)
    d.ellipse([148, 542, 432, 702], fill=CREAM)
    d.ellipse([78, 398, 212, 502], fill=DARK)
    d.ellipse([360, 378, 492, 482], fill=DARK)
    d.ellipse([104, 424, 182, 482], fill=(230, 170, 160))
    for base_x, flip in ((190, -1), (372, 1)):
        d.line([(base_x, 402), (base_x + 42 * flip, 248)], fill=(120, 84, 48), width=20)
        d.line([(base_x + 18 * flip, 330), (base_x + 97 * flip, 288)], fill=(120, 84, 48), width=14)
        d.line([(base_x + 34 * flip, 278), (base_x + 107 * flip, 212)], fill=(120, 84, 48), width=12)
        d.line([(base_x + 42 * flip, 248), (base_x + 14 * flip, 166)], fill=(120, 84, 48), width=12)
    # Santa hat flopped over one antler.
    d.polygon([(298, 332), (472, 300), (402, 188)], fill=RED)
    d.rounded_rectangle([288, 300, 482, 346], radius=20, fill=(255, 255, 255))
    d.ellipse([386, 162, 448, 224], fill=(255, 255, 255))
    # Closed sleeping eyes, rosy cheeks, red nose, small smile.
    d.arc([168, 478, 262, 546], start=15, end=165, fill=INK, width=14)
    d.arc([320, 478, 414, 546], start=15, end=165, fill=INK, width=14)
    d.ellipse([148, 546, 226, 602], fill=(240, 150, 140))
    d.ellipse([364, 546, 442, 602], fill=(240, 150, 140))
    d.ellipse([244, 574, 348, 668], fill=(226, 40, 45))
    d.ellipse([268, 592, 304, 622], fill=(255, 152, 146))
    d.arc([254, 632, 338, 694], start=20, end=160, fill=INK, width=9)
    for x, y, r in ((362, 642, 16), (396, 622, 23), (436, 596, 29)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(226, 236, 250))
    # Harness half on: buckled strap round the neck, bells on it,
    # and the other strap dangling loose, buckle swinging free.
    d.arc([328, 468, 645, 765], start=300, end=95, fill=RED, width=35)
    d.ellipse([504, 543, 562, 601], outline=GOLD, width=12)
    d.line([(562, 642), (652, 748)], fill=RED, width=31)
    d.rectangle([628, 730, 704, 806], outline=GOLD, width=15)
    for x, y in ((428, 558), (470, 610), (496, 666)):
        d.ellipse([x, y, x + 35, y + 35], fill=GOLD)
        d.line([(x + 6, y + 25), (x + 29, y + 25)], fill=(160, 110, 20), width=5)


def sleep_zs(d):
    for x, y, s in ((498, 332, 48), (566, 252, 68), (652, 152, 94)):
        w = max(10, s // 6)
        d.line([(x, y), (x + s, y)], fill=(202, 222, 255), width=w)
        d.line([(x + s, y), (x, y + s)], fill=(202, 222, 255), width=w)
        d.line([(x, y + s), (x + s, y + s)], fill=(202, 222, 255), width=w)


def render():
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    backdrop(d)
    sleigh(d)
    reindeer(d)
    sleep_zs(d)
    return img


def main():
    img = render()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    targets = []
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets.append(os.path.join(out_dir, "picture.png"))
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "picture.png"))
    shots = os.path.join(here, "screenshots")
    os.makedirs(shots, exist_ok=True)
    targets.append(os.path.join(shots, "picture.png"))
    for path in targets:
        img.save(path)
        os.chmod(path, 0o644)
    print("picture.png written", img.size)


if __name__ == "__main__":
    main()
