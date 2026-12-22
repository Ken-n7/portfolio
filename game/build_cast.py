"""Pose every character for every frame: game/cast/*.py -> game/cast.webp.

Run: python3 game/build_cast.py   (needs only Pillow)
A character is a stack of flat layers. This file moves the layers, then inks the
edge of the finished pose, so hair and cloth can swing without tearing the line.
Each character is one row of cells: 8 idle, 8 moving, 2 idle with the eyes shut
(idle 0 and 4), 1 coming to a stop.
ORDER, the cell size and the gait names are mirrored by CAST and KIND in game.js.

What a layer may say (game/cast/*.py), in cell pixels, facing right:
  at     top left corner of the grid, in the resting pose
  grid   rows of palette letters; '.' is empty, 'k' is black
  on     'body' (default), 'head', or 'still'
  run    another (at, grid) to use while moving, for cloth that streams out
  wave   (pin, idle, moving): the edge it hangs from, 'top' or 'right' or 'left' or
         'bottom', and how many pixels its free end swings when idle and moving.
         pin may be a pair, (idle pin, moving pin). A fourth number, 0 to 8, starts the
         wave that many frames later, so hair and scarf don't sway in step: ('top', 1, 2, 3)
  only   draw it in one state: 'idle', 'run', 'open' (not in the blink cells) or
         'shut' (only in them). An ear flick is an 'open' ear and a 'shut' one.

What a character may say besides pal, layers and eyes:
  gait   how it moves, one of GAITS; HOW has the default for each name
  feet   grid of one foot, toe to the right, instead of the black stub, two rows high.
         The rig puts its bottom row on the floor, inks it and joins it to the body. End
         the body on row 30 to show both rows at rest. feet='' for none. Or a dict of
         grids for the poses in FEET, 'flat' and any of 'toe', 'nub', 'push'.
  legs   for gait='gallop': ((x, grid), (x, grid)), the near back leg and the near
         front leg, straight, x being the left column of each. Two or three pixels wide
         and 4 to 6 rows. The rig bends them, adds the darker far pair, and draws them
         only while moving, so paint sitting or standing legs into the idle body.
  frames instead of layers: 16 lists of layers, 8 idle then 8 moving, or a function
         (f, moving) returning one. They are placed exactly as given: no breathing, no
         feet, no gait. wave still works. Moving 7 is also the pose it stops in, and
         eyes are painted on idle 0 and 4 as they stand.

A single empty pixel with art on all four sides is filled in, not inked.
Size, against the 16 pixel floor tile, outline and feet included, as measured in Soul
Knight: a bare head stands 25 to 26 tall on a body about 20 wide, hats and ears reach 29,
the short ones 21 to 23, pets 13 to 20. The cell is roomier than that for swing and hops.

Squash and stretch happen at row WAIST: body rows from there down stay on the feet,
rows above move with the head, and the row between is repeated or dropped. So keep
rows 27 to 29 of a body plain, run it 3 rows up under the head, and leave 3 empty
rows over the tallest hat (4 for a hopper) and 2 empty columns each side for the gaits
that tilt (heavy, sneak, strut). Art that leaves its cell is cut off, with a warning.
A hopper's cells (gait 'hop', and slime frames) are: 0 1 crouch, 2 launch, 3 4 5 in
the air, 6 reaching for the floor, 7 landed. The engine lifts it, so draw it on the floor.
"""
import math
import sys
from importlib import import_module
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
W, H, FLOOR = 40, 36, 35                 # feet stand on the bottom edge of row FLOOR - 1
CELLS, WAIST, MID = 19, 30, 20
BLACK = (0, 0, 0, 255)
ORDER = ("player ken painting mummy frog robot girl ranger skeleton doctor cactus mushroom "
         "fox vampire astronaut dwarf witch moth cat slime ghost").split()
HOW = dict(player="run", mummy="heavy", robot="heavy", dwarf="heavy", frog="hop", mushroom="hop", astronaut="hop",
           fox="sneak", vampire="glide", witch="glide", skeleton="strut", doctor="strut", cactus="strut", cat="gallop")

LIFT = (0, 0, 0, 0, 1, 1, 1, 1)          # breathing: everything above the hem rises one pixel
# The black stubs, never more than two rows of them under the hem: standing, reaching
# in front, picked up, and pushing off behind.
FEET = dict(flat="kkk\nkkk", toe="kkk.\nkkkk", nub="kk\nkk", push=".kkk\nkkk.")
# Eight poses each, and pose 0 is always the one to set off on.
#   up     the whole body off its resting height
#   nod    the head against the body: it arrives a frame late, by one pixel at most
#   grow   rows added at the waist, or dropped
#   rock   sideways tilt: this far at the head, half of it at the chest, none at the feet
#   near   (x, height, shape) of the near foot; the far foot is half a lap behind unless given.
#          No shape: 'toe' well in front, 'nub' in the air, else 'flat'.
#          A planted foot goes back as far as the engine moves the body: STRIDE in game.js.
# A bob made with grow keeps the hem down and the legs short. One made with up takes the feet along.
GAITS = {
    # Spread and airborne, pull in, sink with the feet tucked. Read off Soul Knight at 30 fps:
    # one spread reaches down in front, the other pushes off behind with the front knee up.
    "run": dict(up=(1, 2, 1, 0) * 2, nod=(-1, -1, 1, 1) * 2,
                near=((8, 1, "toe"), (8, 2, "toe"), (3, 1, "flat"), (-2, 0), (-6, 1, "push"), (-7, 2, "push"), (-4, 2), (2, 1)),
                far=((-7, 2), (-7, 3), (-4, 2), (2, 1), (8, 3, "nub"), (8, 4, "nub"), (3, 1, "flat"), (-2, 0))),
    "walk": dict(grow=(0, 0, 1, 1) * 2, nod=(1, 0, -1, 0) * 2,
                 near=((4, 0), (1, 0), (-2, 0), (-5, 0), (-4, 1), (-1, 1), (2, 1), (5, 1))),
    # The weight swings out over one leg, hangs, and drops.
    "heavy": dict(grow=(-1, -1, 0, 1) * 2, nod=(-1, 0, 0, 0) * 2, rock=(0, 1, 2, 2, 0, -1, -2, -2),
                  near=((5, 0), (2, 0), (0, 0), (-3, 0), (-5, 0), (-4, 2), (0, 3), (4, 2))),
    "sneak": dict(grow=(-1,) * 8, rock=(2,) * 8,
                  near=((7, 0), (4, 0), (0, 0), (-3, 0), (-6, 0), (-4, 1), (1, 1), (6, 1))),
    "glide": dict(up=(1, 1, 2, 2, 2, 2, 1, 1), nod=(0, 0, -1, 0, 0, 0, 1, 0), hem=True),
    "hop": dict(up=(0, 0, 1, 1, 0, 0, 0, 0), grow=(-1, -2, 1, 1, 0, 0, 1, -2), nod=(0, -1, -1, 0, 0, 1, 1, -1),
                near=((4, 0), (4, 0), (1, 0), (1, 1), (1, 1), (2, 1), (3, 0), (5, 0)),
                far=((-4, 0), (-4, 0), (-6, 0), (-6, 1), (-6, 1), (-5, 1), (-4, 0), (-5, 0))),
    # Chest out, knees high, a kick before each foot comes down.
    "strut": dict(up=(0, 0, 0, 1) * 2, grow=(-1, 0, 1, 1) * 2, rock=(0, -1, -2, -2) * 2,
                  near=((5, 0), (2, 0), (-1, 0), (-4, 0), (-5, 1), (-1, 3), (4, 3), (6, 2))),
    # long: columns added in the middle of the back; arch: how far it humps; pitch: front end up, or back end up.
    "gallop": dict(up=(0, 1, 2, 1, 0, 0, 1, 0), long=(0, 1, 2, 1, 0, -1, -2, -1), arch=(1, 0, 0, 0, 0, 1, 2, 2),
                   pitch=(1, 1, 0, -1, -1, -1, 0, 0), nod=(0, 0, 0, 0, -1, 0, 0, 1),
                   back=((0, 0), (-4, 0), (-6, 2), (-5, 3), (-2, 3), (2, 2), (5, 2), (4, 0)),
                   front=((-2, 2), (2, 2), (6, 1), (5, 0), (0, 0), (-4, 0), (-4, 2), (-3, 3))),
}


def rgb(text):
    return tuple(int(text[i:i + 2], 16) for i in (1, 3, 5)) + (255,)


def pixels(pal, grid):
    """Grid text -> {(x, y): colour}, plus its size."""
    rows = grid.strip("\n").split("\n")
    out = {(x, y): BLACK if c == "k" else pal[c]
           for y, row in enumerate(rows) for x, c in enumerate(row) if c not in ". "}
    return out, max(map(len, rows)), len(rows)


def swing(wave, x, y, w, h, f, moving):
    """A ripple that runs from the pinned edge to the free one, one lap every 8 frames."""
    pin, amp, f = wave[0], wave[1 + moving], f - (wave[3] if len(wave) > 3 else 0)
    if not isinstance(pin, str):
        pin = pin[moving]
    far = {"top": y / h, "bottom": 1 - y / h, "left": x / w, "right": 1 - x / w}[pin]
    s = round(amp * far * math.sin(f * math.pi / 4 - far * 4))
    return (x + s, y) if pin in ("top", "bottom") else (x, y + s)


def ink(cell, art):
    """Lay art over the cell with a black edge all round it."""
    for x, y in art:
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            cell[x + i, y + j] = BLACK
    cell.update(art)


def pose(who, f, moving, shut=False, stop=False):
    pal = {p[0]: rgb(p[1:]) for p in who["pal"].split()}
    layers, gait = who.get("frames"), GAITS[who.get("gait", "walk")] if moving and not stop else {}
    grow = -1 if stop else 0 if moving else LIFT[f]
    if layers:
        layers, gait, grow = layers(f, moving) if callable(layers) else layers[f + 8 * moving], {}, 0
    now = lambda key: gait[key][f] if key in gait else 0
    up, nod, rock, long, arch, pitch = map(now, ("up", "nod", "rock", "long", "arch", "pitch"))
    grow += now("grow")

    def back(x):
        """How the spine moves whatever sits at this column."""
        hump = round(arch * max(0, 1 - ((x - MID) / 9) ** 2)) + max(0, pitch if x >= MID else -pitch)
        return long // 2 - (long if x < MID else 0), up + hump

    cell, art, under = {}, {}, {}
    for layer in who["layers"] if layers is None else layers:
        only = layer.get("only")
        if only and only not in ("run" if moving else "idle", "shut" if shut else "open"):
            continue
        at, grid = layer.get("run", (layer["at"], layer["grid"])) if moving else (layer["at"], layer["grid"])
        px, w, h = pixels(pal, grid)
        on, wave = layer.get("on", "body"), layer.get("wave")
        for (x, y), c in px.items():
            if wave:
                x, y = swing(wave, x, y, w, h, f, moving)
            x, y = at[0] + x, at[1] + y
            if on == "still":
                art[x, y] = c
            elif wave or on == "head":            # moves as one piece
                dx, dy = back(at[0] + w / 2)
                art[x + dx + (rock if on == "head" else round(rock / 2)), y - dy - grow - (nod if on == "head" else 0)] = c
            elif y >= WAIST:
                dx, dy = back(x)
                ripple = "hem" in gait and math.sin(x * 0.8 + f * math.pi / 4) > 0.2
                art[x + dx, y - dy + ripple] = c
                if ripple and y == WAIST:
                    art[x + dx, y - dy] = c
            elif not WAIST + grow <= y and not MID + long <= x < MID:
                dx, dy = back(x)
                for i in range(1 + (max(0, long) if x == MID - 1 else 0)):
                    for j in range(1 + (max(0, grow) if y == WAIST - 1 else 0)):
                        art[x + dx + i + round(rock / 2), y - dy - grow + j] = c
    if shut:
        for x, y, w, h, c in who.get("eyes", ()):
            for i in range(w):
                for j in range(h):
                    art[x + i, y + j - grow] = rgb(c)

    for x, y in [(x + 1, y) for x, y in art if (x + 1, y) not in art]:
        ring = [art.get(p) for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))]
        if None not in ring:
            art[x, y] = max(ring, key=ring.count)

    if "legs" in who:
        for shade, late in ((0.62, 2), (1, 0)) if moving else ():
            for (x, grid), track in zip(who["legs"], ("back", "front")):
                dx, lift = now(track) or (0, 0)
                px, w, h = pixels(pal, grid)
                leg = {}
                for (i, j), c in px.items():
                    c = tuple(round(v * shade) for v in c[:3]) + (255,)
                    for n in range(4 if j == 0 else 1):
                        leg[x + i + back(x)[0] + late + round(dx * (j + 1) / h), FLOOR - 1 - h + j - n - lift] = c
                ink(under, leg)
    elif not layers and who.get("feet") != "":
        shoes = who.get("feet", FEET)
        rest = 5 if stop else 4
        near, far = ((rest, 0), (-rest, 0)) if not gait else (now("near"), gait["far"][f] if "far" in gait else gait["near"][(f + 4) % 8] if "near" in gait else 0)
        over = {x for x, y in art if y >= WAIST - 3}
        for x, lift, *shape in (far, near) if near else ():
            shape = shape[0] if shape else "toe" if x >= 4 and gait else "nub" if lift else "flat"
            px, w, h = pixels(pal, shoes if isinstance(shoes, str) else shoes.get(shape, shoes["flat"]))
            sole = {}
            for (i, j), c in px.items():
                for n in range(4 if j == 0 else 1):            # up behind the hem, wherever there is one
                    if n == 0 or MID + x + i - w // 2 in over:
                        sole[MID + x + i - w // 2, FLOOR - h + j - n - lift - ("feet" in who)] = c
            ink(under, sole) if "feet" in who else under.update(sole)
    cell.update(under)
    ink(cell, art)
    for p in {(x + 1, y) for x, y in cell} - cell.keys():      # pinholes the floor would flicker through
        hole = [p]
        for x, y in hole:
            hole += [q for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q not in cell and q not in hole]
            if len(hole) > 2:
                break
        else:
            cell.update(dict.fromkeys(hole, BLACK))
    return cell


def load():
    sys.path.insert(0, str(HERE))
    cast = {}
    for f in sorted((HERE / "cast").glob("*.py")):
        cast.update(import_module("cast." + f.stem).CAST)
    return cast


def row(name, who):
    img = Image.new("RGBA", (W * CELLS, H))
    who = {"gait": HOW.get(name, "walk"), **who}
    frames = [(f, False) for f in range(8)] + [(f, True) for f in range(8)] + [(0, False, True), (4, False, True), (7, True, False, True)]
    for n, args in enumerate(frames):
        cut = 0
        for (x, y), c in pose(who, *args).items():
            if 0 <= x < W and 0 <= y < H:
                img.putpixel((n * W + x, y), c)
            else:
                cut += 1
        if cut:
            print(f"{name} cell {n}: {cut} pixels cut off at the edge of the cell", file=sys.stderr)
    return img


if __name__ == "__main__":
    cast = load()
    sheet = Image.new("RGBA", (W * CELLS, H * len(ORDER)))
    for i, name in enumerate(ORDER):
        sheet.paste(row(name, cast[name]), (0, i * H))
    sheet.save(HERE / "cast.webp", lossless=True, quality=100, method=6)
    print(f"cast.webp: {sheet.width}x{sheet.height}, {len(ORDER)} characters")

    # What game.js has to agree with.
    tall = [FLOOR - sheet.crop((0, i * H, W * 8, i * H + H)).getbbox()[1] for i in range(len(ORDER))]
    engine = (HERE / "game.js").read_text()
    if " ".join(ORDER) not in engine.replace("' +\n            '", ""):
        print("ORDER differs from CAST.order in game.js", file=sys.stderr)
    if f"tall: {tall}" not in engine:
        print(f"heights changed, CAST in game.js wants  tall: {tall}", file=sys.stderr)
    for n in ORDER:
        if cast[n].get("gait", HOW.get(n, "walk")) != HOW.get(n, "walk"):
            print(f"{n} asks for gait {cast[n]['gait']!r}: say so in HOW here and KIND in game.js, or its feet will slide", file=sys.stderr)
