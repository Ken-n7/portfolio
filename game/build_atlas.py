"""Build game/atlas.png from the Ninja Adventure asset pack (CC0, pixel-boy.itch.io).

Usage: python3 game/build_atlas.py "/path/to/Ninja Adventure - Asset Pack"
The rectangles here are mirrored by ATLAS in game.js; change both together.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

PACK = Path(sys.argv[1])
TILES = PACK / "Backgrounds/Tilesets"
INK = "#0d0916"
# floor ramp (dark -> light), then wall cap, cap edge, brick, brick light, mortar
ROOMS = [
    (("#a5794f", "#b88d60", "#cba274"), "#3b2436", "#6d4250", "#a8674f", "#cf8f62", "#6b3a3f"),
    (("#2f3566", "#3a4379", "#4a568e"), "#1c1b3d", "#3f4685", "#4a56a0", "#6f82cf", "#2b2f66"),
    (("#44285c", "#553070", "#693d84"), "#2a1438", "#6a3a80", "#84479a", "#b473c4", "#4c2560"),
]


def load(path):
    return Image.open(path).convert("RGBA")


def cut(img, x, y, w=1, h=1):
    return img.crop((x * 16, y * 16, (x + w) * 16, (y + h) * 16))


def ramp(img, colors):
    """Recolour by brightness, so one stone floor can serve two rooms."""
    stops = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in colors]
    grey = img.convert("L")
    lo, hi = grey.getextrema()
    out = Image.new("RGBA", img.size)
    for i, v in enumerate(grey.tobytes()):
        t = (v - lo) / (hi - lo) * (len(stops) - 1)
        a = min(int(t), len(stops) - 2)
        out.putpixel((i % img.width, i // img.width),
                     tuple(round(p + (q - p) * (t - a)) for p, q in zip(stops[a], stops[a + 1])) + (255,))
    return out


def wall(room):
    """Three tiles: the wall's top, then the two rows of brick facing the room."""
    _, cap, edge, brick, light, mortar = room
    out = Image.new("RGBA", (48, 16), cap)
    d = ImageDraw.Draw(out)
    d.point([(3, 4), (11, 9), (6, 13)], fill=edge)
    for tile in (16, 32):
        d.rectangle((tile, 0, tile + 15, 15), fill=mortar)
        for row in range(4):
            for x in range(-(row % 2) * 4, 16, 8):
                left, right = max(x, 0), min(x + 6, 15)
                d.rectangle((tile + left, row * 4, tile + right, row * 4 + 2), fill=brick)
                d.line((tile + left, row * 4, tile + right, row * 4), fill=light)
    d.rectangle((16, 0, 31, 1), fill=edge)
    d.line((16, 2, 31, 2), fill=INK)
    d.rectangle((32, 13, 47, 15), fill=mortar)
    d.line((32, 15, 47, 15), fill=INK)
    return out


atlas = Image.new("RGBA", (256, 128))
floor = load(TILES / "Interior/TilesetInteriorFloor.png")
for i, room in enumerate(ROOMS):
    # Low contrast on purpose: the floor must not compete with the exhibits.
    atlas.paste(ramp(cut(floor, 15, 6, 4, 4), room[0]), (i * 64, 0))
    atlas.paste(wall(room), (i * 48, 64))
for name, at in (("Knight", (192, 0)), ("Villager3", (144, 64))):
    atlas.paste(load(PACK / f"Actor/Character/{name}/SpriteSheet.png").crop((0, 0, 64, 64)), at)
atlas.paste(load(PACK / "Actor/Animal/Cat/SpriteSheet.png"), (0, 80))
atlas.paste(load(PACK / "FX/Particle/Fire.png"), (32, 80))
props = load(TILES / "TilesetElement.png")
for at, args in (((0, 96), (0, 7, 1, 2)), ((16, 96), (0, 0)), ((32, 96), (1, 0))):
    atlas.paste(cut(props, *args), at)
atlas.paste(cut(load(TILES / "TilesetDungeon.png"), 4, 2), (48, 96))
atlas.save(Path(__file__).with_name("atlas.png"), optimize=True)
