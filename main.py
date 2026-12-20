#!/usr/bin/env python3
"""Santa's reindeer caught napping, wordless picture.

Judge-first composition, readable at thumbnail size: one huge
sleeping reindeer face/body in the foreground with closed eyes,
a red harness strap half-buckled and dangling, three big Z's,
and Santa's loaded sleigh waiting behind under a full moon.
No lettering anywhere except the Z's, which are the gag.
"""
import os

from PIL import Image, ImageDraw

W, H = 1200, 900
SKY = (16, 28, 64)
SNOW = (238, 244, 252)
MOON = (250, 240, 200)
BROWN = (150, 96, 58)
DARK_BROWN = (105, 64, 38)
CREAM = (240, 214, 170)
RED = (200, 40, 44)
GOLD = (245, 190, 60)
GREEN = (34, 96, 58)


def background(draw):
    draw.rectangle([0, 0, W, H], fill=SKY)
    for x, y, r in [(90, 90, 4), (240, 60, 3), (420, 110, 4), (700, 70, 3),
                    (860, 130, 4), (1080, 70, 3), (560, 50, 3), (980, 200, 3)]:
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    draw.ellipse([950, 60, 1130, 240], fill=MOON)
    draw.ellipse([990, 100, 1030, 140], fill=(232, 218, 175))
    draw.ellipse([1050, 160, 1085, 195], fill=(232, 218, 175))
    for x in range(0, W, 90):
        draw.polygon([(x, 640), (x + 45, 470), (x + 90, 640)], fill=GREEN)
        draw.rectangle([x + 38, 630, x + 52, 670], fill=DARK_BROWN)
    draw.rectangle([0, 640, W, H], fill=SNOW)
    draw.ellipse([-200, 600, 700, 820], fill=(248, 251, 255))


def sleigh(draw):
    # Waiting sleigh, right side: red body, gold runner, gift pile.
    draw.polygon([(760, 560), (1120, 560), (1060, 660), (820, 660)], fill=RED)
    draw.rectangle([740, 530, 1140, 565], fill=(160, 28, 32))
    draw.arc([720, 600, 900, 730], start=20, end=170, fill=GOLD, width=14)
    draw.line([(760, 700), (1150, 700)], fill=GOLD, width=14)
    draw.line([(860, 660), (860, 700)], fill=GOLD, width=12)
    draw.line([(1040, 660), (1040, 700)], fill=GOLD, width=12)
    gifts = [(800, 440, 90, (52, 120, 200)), (890, 420, 100, (60, 160, 90)),
              (990, 450, 85, (240, 170, 40)), (845, 365, 75, (190, 70, 160))]
    for x, y, s, color in gifts:
        draw.rectangle([x, y, x + s, y + s], fill=color)
        draw.rectangle([x + s // 2 - 7, y, x + s // 2 + 7, y + s], fill=(255, 255, 255))
        draw.rectangle([x, y + s // 2 - 7, x + s, y + s // 2 + 7], fill=(255, 255, 255))
    # Loose reins trailing from the sleigh toward the reindeer.
    draw.line([(770, 570), (620, 640), (520, 620)], fill=DARK_BROWN, width=9)


def reindeer(draw):
    # Body sprawled on the snow, legs folded, head resting down.
    draw.ellipse([120, 560, 640, 790], fill=BROWN)
    draw.ellipse([220, 640, 560, 790], fill=CREAM)
    for x in (210, 300, 470, 550):
        draw.rounded_rectangle([x, 740, x + 110, 790], radius=24, fill=DARK_BROWN)
        draw.ellipse([x + 78, 748, x + 118, 790], fill=(60, 38, 24))
    # Tail with a white tip.
    draw.polygon([(130, 600), (60, 560), (90, 650)], fill=BROWN)
    draw.ellipse([52, 548, 96, 592], fill=(255, 255, 255))
    # Head: big, resting on the snow at the left of the body.
    draw.ellipse([90, 380, 470, 700], fill=BROWN)
    draw.ellipse([150, 540, 430, 700], fill=CREAM)
    # Ears, drooping with sleep.
    draw.ellipse([80, 400, 210, 500], fill=DARK_BROWN)
    draw.ellipse([360, 380, 490, 480], fill=DARK_BROWN)
    draw.ellipse([105, 425, 180, 480], fill=(230, 170, 160))
    # Antlers.
    for base_x, flip in ((190, -1), (370, 1)):
        draw.line([(base_x, 400), (base_x + 40 * flip, 250)], fill=(120, 84, 48), width=20)
        draw.line([(base_x + 18 * flip, 330), (base_x + 95 * flip, 290)], fill=(120, 84, 48), width=14)
        draw.line([(base_x + 32 * flip, 280), (base_x + 105 * flip, 215)], fill=(120, 84, 48), width=12)
        draw.line([(base_x + 40 * flip, 250), (base_x + 15 * flip, 170)], fill=(120, 84, 48), width=12)
    # Santa hat flopped over one antler.
    draw.polygon([(300, 330), (470, 300), (400, 190)], fill=RED)
    draw.rounded_rectangle([290, 300, 480, 345], radius=20, fill=(255, 255, 255))
    draw.ellipse([385, 165, 445, 225], fill=(255, 255, 255))
    # Closed sleeping eyes: calm downward arcs.
    draw.arc([170, 480, 260, 545], start=15, end=165, fill=(40, 26, 18), width=13)
    draw.arc([320, 480, 410, 545], start=15, end=165, fill=(40, 26, 18), width=13)
    # Rosy cheeks and the famous red nose.
    draw.ellipse([150, 545, 225, 600], fill=(240, 150, 140))
    draw.ellipse([365, 545, 440, 600], fill=(240, 150, 140))
    draw.ellipse([245, 575, 345, 665], fill=(225, 40, 45))
    draw.ellipse([268, 592, 302, 620], fill=(255, 150, 145))
    # Small contented smile under the nose.
    draw.arc([255, 630, 335, 690], start=20, end=160, fill=(40, 26, 18), width=9)
    # A soft snore puff curling out beside the red nose.
    for x, y, r in ((360, 640, 16), (392, 622, 22), (430, 598, 28)):
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(225, 235, 250))
    # Harness half on: one strap buckled round the neck, the other
    # strap dangling loose with its gold buckle swinging free.
    draw.arc([330, 470, 640, 760], start=300, end=95, fill=RED, width=34)
    draw.ellipse([505, 545, 560, 600], outline=GOLD, width=12)
    draw.line([(560, 640), (660, 780)], fill=RED, width=30)
    draw.rectangle([638, 762, 712, 836], outline=GOLD, width=14)
    for x, y in ((430, 560), (470, 610), (495, 665)):
        draw.ellipse([x, y, x + 34, y + 34], fill=GOLD)
        draw.line([(x + 6, y + 24), (x + 28, y + 24)], fill=(160, 110, 20), width=5)


def sleep_zs(draw):
    # Three growing Z's drifting up from the head.
    for x, y, s in ((500, 330, 46), (565, 255, 64), (650, 160, 88)):
        w = max(9, s // 6)
        draw.line([(x, y), (x + s, y)], fill=(200, 220, 255), width=w)
        draw.line([(x + s, y), (x, y + s)], fill=(200, 220, 255), width=w)
        draw.line([(x, y + s), (x + s, y + s)], fill=(200, 220, 255), width=w)


def render():
    img = Image.new("RGB", (W, H), SKY)
    draw = ImageDraw.Draw(img)
    background(draw)
    sleigh(draw)
    reindeer(draw)
    sleep_zs(draw)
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
