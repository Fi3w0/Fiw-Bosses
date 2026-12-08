"""Pixel art for the wiki: ability role icons and section banners, in the mod icon's style
(icy cyan blocks on a dark navy, starry background).

    python3 assets/wiki-art/build.py

Writes docs/wiki/images/art/. Deterministic. Edit the pixel maps here and rerun; never edit
the PNGs. Needs Pillow and the pixel-art-studio helper (github.com/gamezxz/pixel-art-studio,
MIT) cloned to /tmp/pixel-art-studio at commit f8c2466.
"""
import random
from pathlib import Path

import sys

from PIL import Image

sys.path.insert(0, "/tmp/pixel-art-studio/scripts")  # pixel-art-studio, pinned commit f8c2466
from pixelstudio import Sprite  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "wiki" / "images" / "art"
ICON_PNG = ROOT / "common-26.3" / "src" / "main" / "resources" / "icon.png"

# Palette taken from the mod icon.
INK = {
    ".": None,
    "o": (10, 18, 34, 255),     # outline navy
    "d": (24, 84, 100, 255),    # deep teal (shadow)
    "m": (72, 170, 192, 255),   # cyan
    "l": (150, 226, 236, 255),  # ice
    "w": (222, 250, 250, 255),  # white ice (light side)
    "g": (40, 120, 140, 255),   # glow ring
}
BG = [(7, 10, 19), (9, 13, 24), (12, 17, 31)]
STAR = (70, 140, 165)
STAR_DIM = (30, 58, 76)

SKULL = """
...###...
.#######.
#########
#..###..#
#..###..#
####.####
.#######.
.#.#.#.#.
"""
BRACE = """
.###
.#..
.#..
.#..
##..
#...
##..
.#..
.#..
.#..
.###
"""


def _shape(draw):
    s = Sprite(16, 16, snap=False)
    draw(s)
    s.outline(INK["o"], where="outside")
    return s._img().copy()


def _ranged(s):  # a bolt flying up and right, trail behind it
    s.line(2, 10, 7, 5, INK["d"])
    s.line(3, 12, 8, 7, INK["m"])
    s.line(5, 13, 9, 9, INK["d"])
    s.circle(11, 4, 3, INK["m"], fill=True)
    s.circle(10, 3, 2, INK["l"], fill=True)
    s.px(9, 2, INK["w"]); s.px(10, 2, INK["w"]); s.px(9, 3, INK["w"])
    s.px(13, 6, INK["d"]); s.px(12, 7, INK["d"]); s.px(14, 5, INK["d"])


def _control(s):  # a magnet: pull, root, taunt
    s.circle(8, 9, 5, INK["m"], fill=True)
    s.circle(8, 9, 2, None, fill=True)
    s.rect(0, 0, 15, 8, None)
    s.rect(3, 2, 5, 9, INK["m"])
    s.rect(11, 2, 13, 9, INK["m"])
    s.rect(3, 2, 5, 4, INK["w"])
    s.rect(11, 2, 13, 4, INK["l"])
    s.rect(3, 5, 3, 11, INK["l"])
    s.rect(13, 5, 13, 11, INK["d"])
    s.line(9, 13, 12, 10, INK["d"])


def _marks(s):  # a target sight
    s.circle(7, 7, 5, INK["l"])
    s.circle(7, 7, 4, INK["m"])
    for a, b in (((7, 1), (7, 3)), ((7, 11), (7, 13)), ((1, 7), (3, 7)), ((11, 7), (13, 7))):
        s.line(a[0], a[1], b[0], b[1], INK["w"])
    s.px(7, 7, INK["w"])
    s.line(10, 11, 11, 10, INK["d"])


def _swords(s):  # two crossed swords: the fight
    for flip in (lambda x: x, lambda x: 15 - x):
        s.line(flip(2), 2, flip(10), 10, INK["l"])
        s.line(flip(3), 2, flip(10), 9, INK["w"])
        s.line(flip(9), 12, flip(12), 9, INK["m"])
        s.line(flip(11), 11, flip(13), 13, INK["d"])


def summons_icon():  # a skull and a plus: it adds fighters
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    img.alpha_composite(grid(SKULL, bone), (0, 5))
    plus = Sprite(16, 16, snap=False)
    plus.line(12, 3, 14, 3, INK["w"])
    plus.line(13, 2, 13, 4, INK["w"])
    plus.outline(INK["o"], where="outside")
    img.alpha_composite(plus._img().copy())
    return img


SHAPED_ICONS = {"ranged": _ranged, "control": _control, "marks": _marks}
SHAPED_EMBLEMS = {"fight": _swords}
ROLE_ORDER = ["melee", "ranged", "area", "mobility", "control", "defense", "summons", "marks", "special"]

ROLE_ICONS = {
    "melee": """
................
............ooo.
...........olwwo
..........olwmdo
.........olwmdo.
........olwmdo..
.......olwmdo...
..oo..olwmdo....
..olooolmdo.....
...ollloddo.....
....ommdddo.....
...olmodoo......
..olmo.oddo.....
.olmo...oo......
.odo............
..o.............""",
    "area": """
................
.......oo.......
..oo..olwo..oo..
..olo.olmo.olo..
...olooldoolo...
....olwwwmlo....
.ooolwwlllmooo..
olwwwllmmmmmddo.
.ooolmmmmmdooo..
....olmmmddo....
...olooldoolo...
..olo.olmo.olo..
..oo..oldo..oo..
.......oo.......
................
................""",
    "mobility": """
................
................
..oo....oo......
..olo...olo.....
...olo...olo....
....olo...olo...
.....olo...olo..
......owo...owo.
.....olo...olo..
....olo...olo...
...omo...omo....
..omo...omo.....
..oo....oo......
................
................
................""",
    "defense": """
................
..oooooooooooo..
..olwwwwwllmmo..
..olwllllmmmdo..
..olwlmmmmmmdo..
..olwlmwwmmmdo..
..olllmwwmmddo..
..ollmmmmmmddo..
...olmmmmmddo...
...olmmmmmddo...
....olmmmddo....
.....olmddo.....
......oddo......
.......oo.......
................
................""",
    "special": """
................
.......oo.......
......olwo......
......olwo......
.....olwmdo.....
....olwwmmdo....
.oooolwllmmdoooo
olwwwwllmmmmmddo
.oooolmmmmmdoooo
....olmmmmdo....
.....olmddo.....
......omdo......
......omdo......
.......oo.......
................
................""",
}

SECTION_EMBLEMS = {
    "start": """
................
................
................
.oooooo..oooooo.
olwwwwloolwwwwmo
olwoowlooloowmmo
olwwwwloolwwwmmo
olwooolooloomdmo
olwwwwloolwwmmdo
olwoowlooloowmdo
olllllloollmmddo
oooooooddooooooo
.......oo.......
................
................
................""",
    "build": """
................
..ooooooooo.....
..olwwwwllmo....
..olllllmmdo....
..oooolmoooo....
.....olmo.......
.....olmo.......
.....olmo.......
..ooooooooooooo.
.olwwwwllllmmmdo
.olllllmmmmmmddo
..oooolmmmdoooo.
.....olmmdo.....
....olmmmddo....
....oooooooo....
................""",
    "abilities": """
................
.........oooo...
........olwwo...
.......olwmo....
......olwmo.....
.....olwmo......
....olwlooooo...
...olwllllwmo...
...ooooolwmo....
......olwmo.....
.....olmdo......
....olmdo.......
...olddo........
...oddo.........
...ooo..........
................""",
    "server": """
................
..oooooooooooo..
..olwwwwllmmdo..
..olwoooooomdo..
..olwllmmw.mdo..
..oooooooooooo..
..olwwwwllmmdo..
..olwoooooomdo..
..olwllmmw.mdo..
..oooooooooooo..
..olwwwwllmmdo..
..olwoooooomdo..
..olwllmmw.mdo..
..oooooooooooo..
.....oo..oo.....
....oooooooo....""",
}

SECTIONS = {
    "start": "START",
    "build": "BUILD A BOSS",
    "abilities": "ABILITIES",
    "fight": "RUN THE FIGHT",
    "server": "SERVER",
}

FONT = {  # 5x7 uppercase, '#' = ink
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}


def grid(art, shade):
    rows = art.strip("\n").split("\n")
    img = Image.new("RGBA", (len(rows[0]) + 2, len(rows) + 2), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == "#":
                img.putpixel((x + 1, y + 1), shade(x, y, len(row), len(rows)))
    out = img.copy()  # 1px outline
    for y in range(img.height):
        for x in range(img.width):
            if img.getpixel((x, y))[3]:
                continue
            if any(0 <= x + dx < img.width and 0 <= y + dy < img.height and img.getpixel((x + dx, y + dy))[3]
                   for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out.putpixel((x, y), INK["o"])
    return out


def bone(x, y, w, h):
    """Lit from the top left, like the mod icon."""
    v = y / max(1, h - 1) + 0.35 * x / max(1, w - 1)
    return INK["w"] if v < 0.35 else INK["l"] if v < 0.8 else INK["m"]


def emblem_motif():
    """The mod icon's skull between braces, as pixel art."""
    brace = grid(BRACE, bone)
    skull = grid(SKULL, bone)
    right = brace.transpose(Image.FLIP_LEFT_RIGHT)
    w = brace.width * 2 + skull.width + 2
    img = Image.new("RGBA", (w, brace.height), (0, 0, 0, 0))
    img.alpha_composite(brace, (0, 0))
    img.alpha_composite(skull, (brace.width + 1, (brace.height - skull.height) // 2))
    img.alpha_composite(right, (w - right.width, 0))
    return img


def bitmap(art):
    rows = [r for r in art.strip("\n").split("\n")]
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), "pixel maps are 16x16"
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if INK[ch]:
                img.putpixel((x, y), INK[ch])
    return img


def upscale(img, k):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)


def starfield(w, h, seed):
    rnd = random.Random(seed)
    img = Image.new("RGBA", (w, h), BG[0] + (255,))
    for y in range(h):  # three flat bands, darker at the edges (no dither)
        band = BG[2] if h * 0.3 <= y < h * 0.7 else BG[1] if h * 0.12 <= y < h * 0.88 else BG[0]
        for x in range(w):
            img.putpixel((x, y), band + (255,))
    for i in range(w * h // 200):
        img.putpixel((rnd.randrange(w), rnd.randrange(h)), (STAR if i % 4 == 0 else STAR_DIM) + (255,))
    return img


def fade_edges(img, side, top):
    """Background fades out toward the edges, so it melts into the page on any theme.
    Stepped per art pixel (side/top = fade width in pixels)."""
    w, h = img.size
    for y in range(h):
        for x in range(w):
            k = min(1.0, (min(x, w - 1 - x) + 1) / side, (min(y, h - 1 - y) + 1) / top)
            r, g, b, a = img.getpixel((x, y))
            img.putpixel((x, y), (r, g, b, int(a * k * k)))
    return img


def fade_oval(img, soft=0.75):
    """Oval fade: solid in the middle, gone at the edges, in whole art pixels."""
    w, h = img.size
    for y in range(h):
        for x in range(w):
            d = (((x + 0.5 - w / 2) / (w / 2)) ** 2 + ((y + 0.5 - h / 2) / (h / 2)) ** 2) ** 0.5
            k = max(0.0, min(1.0, (1 - d) / soft))
            r, g, b, a = img.getpixel((x, y))
            img.putpixel((x, y), (r, g, b, int(a * k)))
    return img


def glow(img, colour=INK["g"]):
    """1px glow ring around every opaque pixel, like the icon's halo."""
    out = img.copy()
    for y in range(img.height):
        for x in range(img.width):
            if img.getpixel((x, y))[3]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < img.width and 0 <= ny < img.height and img.getpixel((nx, ny))[3]:
                    out.putpixel((x, y), colour[:3] + (110,))
                    break
    return out


def text(word):
    w = len(word) * 6 - 1
    img = Image.new("RGBA", (w, 7), (0, 0, 0, 0))
    for i, ch in enumerate(word):
        for y, row in enumerate(FONT[ch]):
            for x, c in enumerate(row):
                if c == "#":
                    shade = INK["w"] if y < 2 else INK["l"] if y < 5 else INK["m"]
                    img.putpixel((i * 6 + x, y), shade)
    return img


def banner(key, title):
    w, h = 180, 30
    img = fade_oval(starfield(w, h, seed=key))
    emblem = glow(_shape(SHAPED_EMBLEMS[key]) if key in SHAPED_EMBLEMS else bitmap(SECTION_EMBLEMS[key]))
    img.alpha_composite(emblem, (8, 7))
    label = text(title)
    shadow = Image.new("RGBA", label.size, (0, 0, 0, 0))
    for y in range(label.height):
        for x in range(label.width):
            if label.getpixel((x, y))[3]:
                shadow.putpixel((x, y), INK["o"])
    img.alpha_composite(shadow, (32, 12))
    img.alpha_composite(glow(label), (31, 11))
    for x in range(31, 31 + label.width):  # underline in deep teal
        img.putpixel((x, 21), INK["d"])
    motif = glow(emblem_motif())
    img.alpha_composite(motif, (w - motif.width - 8, (h - motif.height) // 2))
    return upscale(img, 4)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for role in ROLE_ORDER:
        art = SHAPED_ICONS[role] if role in SHAPED_ICONS else None
        img = _shape(art) if art else summons_icon() if role == "summons" else bitmap(ROLE_ICONS[role])
        upscale(img, 4).save(OUT / f"role-{role}.png", optimize=True)
    for key, title in SECTIONS.items():
        banner(key, title).save(OUT / f"banner-{key}.png", optimize=True)
    icon = Image.open(ICON_PNG).convert("RGBA").resize((160, 160), Image.LANCZOS)
    fade_edges(icon, side=18, top=18).save(OUT / "icon.png", optimize=True)
    print(f"wrote {len(ROLE_ORDER)} role icons, {len(SECTIONS)} banners and the icon to {OUT}")


if __name__ == "__main__":
    main()
