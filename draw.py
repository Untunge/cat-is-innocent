"""Draw entry.png: a serenely innocent cat, flour-white paws, and the
pawprint trail leading straight from the tipped flour sack to those paws.
Flat shapes, drawn at 2x and downscaled for clean edges. Needs Pillow;
main.py itself is stdlib-only and just copies the finished PNG."""
from PIL import Image, ImageDraw

S = 2  # supersample factor; coordinates below are in 1024-space
W = 1024 * S
INK = (58, 38, 28)
WALL = (247, 231, 199)
FLOOR = (47, 82, 88)
FLOOR_LINE = (38, 68, 74)
ORANGE = (238, 140, 52)
ORANGE_DARK = (205, 105, 32)
CREAM = (255, 243, 219)
FLOUR = (255, 252, 245)
SACK = (222, 196, 152)
SACK_RED = (192, 57, 43)
GOLD = (245, 190, 60)
PINK = (244, 150, 150)


def sc(box):
    return [v * S for v in box]


def pawprint(img, cx, cy, size, angle, colour=FLOUR):
    """One flour pawprint: a main pad plus three toes, rotated."""
    tile = Image.new("RGBA", (size * 2 * S, size * 2 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    c = size * S
    d.ellipse([c - size * 0.52 * S, c - size * 0.10 * S,
               c + size * 0.52 * S, c + size * 0.78 * S], fill=colour + (255,))
    for dx, dy, r in ((-0.62, -0.38, 0.24), (0.0, -0.58, 0.27), (0.62, -0.38, 0.24)):
        d.ellipse([c + (dx - r) * size * S, c + (dy - r) * size * S,
                   c + (dx + r) * size * S, c + (dy + r) * size * S],
                  fill=colour + (255,))
    tile = tile.rotate(angle, resample=Image.BICUBIC, expand=False)
    img.paste(tile, (int(cx * S - c), int(cy * S - c)), tile)


def main():
    img = Image.new("RGB", (W, W), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # Room: wall, floor with plank lines, skirting board.
    d.rectangle(sc([0, 640, 1024, 1024]), fill=FLOOR)
    for y in (730, 830, 935):
        d.line(sc([0, y, 1024, y]), fill=FLOOR_LINE, width=5 * S)
    d.rectangle(sc([0, 618, 1024, 646]), fill=(255, 250, 238))
    d.line(sc([0, 646, 1024, 646]), fill=INK, width=5 * S)

    # Tipped flour sack, left: drawn upright on a tile, then knocked over
    # so its open top points at the spill.
    sack = Image.new("RGBA", (360 * S, 460 * S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sack)
    sd.rectangle([30 * S, 60 * S, 330 * S, 440 * S],
                 fill=SACK + (255,), outline=INK + (255,), width=9 * S)
    sd.rectangle([30 * S, 60 * S, 330 * S, 150 * S], fill=(238, 220, 182, 255))
    sd.line([30 * S, 150 * S, 330 * S, 150 * S], fill=INK + (255,), width=8 * S)
    sd.rectangle([30 * S, 300 * S, 330 * S, 372 * S], fill=SACK_RED + (255,))
    sd.ellipse([125 * S, 185 * S, 235 * S, 295 * S], outline=SACK_RED + (255,),
               width=10 * S)
    sack = sack.rotate(-72, resample=Image.BICUBIC, expand=True)
    img.paste(sack, (int(-30 * S), int(430 * S)), sack)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse(sc([320, 725, 545, 838]), fill=FLOUR)          # spill
    d.ellipse(sc([385, 700, 505, 775]), fill=FLOUR)

    # The evidence: flour pawprints walking themselves to the cat.
    for cx, cy, ang in [(452, 902, -18), (540, 850, 14), (612, 918, -12),
                        (672, 866, 16)]:
        pawprint(img, cx, cy, 47, ang)
    d = ImageDraw.Draw(img, "RGBA")

    # Cat, sitting very upright and very innocent, right of centre.
    # Tail curling round the front, striped tip.
    d.arc(sc([585, 700, 965, 985]), 300, 130, fill=ORANGE, width=58 * S)
    for a0 in (338, 18, 58):
        d.arc(sc([585, 700, 965, 985]), a0, a0 + 13, fill=ORANGE_DARK, width=58 * S)
    # Body and cream chest.
    d.ellipse(sc([625, 520, 925, 945]), fill=ORANGE, outline=INK, width=9 * S)
    d.ellipse(sc([700, 600, 850, 920]), fill=CREAM)
    # Front legs, ending in unmistakably flour-white paws.
    for x0 in (688, 798):
        d.rounded_rectangle(sc([x0, 740, x0 + 66, 925]), radius=30 * S,
                            fill=ORANGE, outline=INK, width=8 * S)
        d.rounded_rectangle(sc([x0 - 4, 862, x0 + 70, 932]), radius=28 * S,
                            fill=FLOUR, outline=INK, width=8 * S)
        for tx in (x0 + 18, x0 + 42):
            d.line(sc([tx, 892, tx, 922]), fill=INK, width=5 * S)
    # Head, chin up.
    for pts in ([(655, 430), (640, 285), (750, 360)],
                [(895, 430), (910, 285), (800, 360)]):
        d.polygon([(x * S, y * S) for x, y in pts], fill=ORANGE,
                  outline=INK, width=9 * S)
    for pts in ([(672, 400), (665, 322), (725, 368)],
                [(878, 400), (885, 322), (825, 368)]):
        d.polygon([(x * S, y * S) for x, y in pts], fill=PINK)
    d.ellipse(sc([625, 320, 925, 610]), fill=ORANGE, outline=INK, width=9 * S)
    d.ellipse(sc([695, 470, 855, 605]), fill=CREAM)          # muzzle
    for x in (735, 775, 815):                                 # forehead stripes
        d.line(sc([x, 345, x, 392]), fill=ORANGE_DARK, width=13 * S)
    # Serene closed eyes, tiny nose, the smallest possible mouth.
    d.arc(sc([672, 430, 748, 492]), 15, 165, fill=INK, width=10 * S)
    d.arc(sc([802, 430, 878, 492]), 15, 165, fill=INK, width=10 * S)
    d.polygon([(x * S, y * S) for x, y in [(758, 505), (792, 505), (775, 528)]],
              fill=PINK, outline=INK, width=5 * S)
    d.arc(sc([742, 512, 776, 548]), 20, 160, fill=INK, width=7 * S)
    d.arc(sc([774, 512, 808, 548]), 20, 160, fill=INK, width=7 * S)
    for y0, y1 in ((500, 488), (528, 532)):                   # whiskers
        d.line(sc([700, y0, 600, y1]), fill=INK, width=5 * S)
        d.line(sc([850, y0, 950, y1]), fill=INK, width=5 * S)
    # A dusting of flour on the nose, and one print on the forehead.
    d.ellipse(sc([758, 494, 792, 516]), fill=FLOUR)
    pawprint(img, 775, 408, 30, 8)
    d = ImageDraw.Draw(img, "RGBA")

    # Halo, slightly crooked.
    halo = Image.new("RGBA", (340 * S, 130 * S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([18 * S, 30 * S, 322 * S, 100 * S], outline=GOLD + (255,),
               width=17 * S)
    halo = halo.rotate(9, resample=Image.BICUBIC, expand=False)
    img.paste(halo, (int(605 * S), int(185 * S)), halo)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
