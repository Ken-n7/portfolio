"""Draw game/atlas.png from scratch: original pixel art for the museum game.

Run: python3 game/build_atlas.py   (needs only Pillow)
Everything here is drawn by this script; no sprite comes from another game or pack.
The rectangles are mirrored by ATLAS in game.js; change both together.
Light comes from the top left. Cast shadows are the engine's job, so none are baked in.
"""
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).with_name("atlas.png")
INK = "#0b0a10"
atlas = Image.new("RGBA", (256, 192))
cells = []


def put(img, x, y, w, h):
    """Paste one sprite; the size check is what stops it bleeding into its neighbour."""
    assert img.size == (w, h), f"cell {x},{y} is {img.size}, wanted {(w, h)}"
    assert img.getbbox(), f"cell {x},{y} is empty"
    for a, b, c, d in cells:
        assert x >= a + c or a >= x + w or y >= b + d or b >= y + h, f"cell {x},{y} overlaps {a},{b}"
    cells.append((x, y, w, h))
    atlas.paste(img, (x, y))


def new(w, h, fill=None):
    img = Image.new("RGBA", (w, h), fill or (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def pal(text):
    """'a#112233 b#445566' -> {'a': ..., 'b': ...}"""
    return {p[0]: p[1:] for p in text.split()}


def grid(colors, rows, w=None):
    """Character-grid sprite. '.' and ' ' are transparent, 'k' is always ink."""
    rows = rows.strip("\n").split("\n")
    img, d = new(w or max(map(len, rows)), len(rows))
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c not in ". ":
                d.point((x, y), INK if c == "k" else colors[c])
    return img


def outline(img):
    """1px ink all round whatever is opaque."""
    out = img.copy()
    a = img.getchannel("A").load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            if not a[x, y] and any(0 <= i < w and 0 <= j < h and a[i, j]
                                   for i, j in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                out.putpixel((x, y), (11, 10, 16, 255))
    return out


def bevel(d, box, light, mid, dark):
    """Raised slab: light top and left edges, dark bottom and right ones."""
    x0, y0, x1, y1 = box
    d.rectangle(box, mid)
    d.line((x0, y1, x1, y1), dark)
    d.line((x1, y0, x1, y1), dark)
    d.line((x0, y0, x1, y0), light)
    d.line((x0, y0, x0, y1), light)


def pyramid(d, x0, y0, x1, y1, top, left, right, bottom):
    """Shallow four-facet stud."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            u, v = (x - cx) / (x1 - x0), (y - cy) / (y1 - y0)
            d.point((x, y), (left if u < 0 else right) if abs(u) > abs(v) else (top if v < 0 else bottom))


# ---------------------------------------------------------------- room tiles
# floor: base, seam light, seam dark, slab, deep | wall: light, mid, low, dark, joint | neon, neon dim
THEMES = [
    (("#2f333e", "#353945", "#2b2f39", "#282c36", "#1d2029"),
     ("#8b8e99", "#6d707d", "#555864", "#3a3e49", "#23262f"), ("#a8323c", "#4a2029")),
    (("#2c2740", "#322c46", "#282339", "#252036", "#191626"),
     ("#686d85", "#4b4e64", "#393b4e", "#282a3b", "#181824"), ("#6a48d0", "#2e2458")),
    (("#313433", "#363a39", "#2c2f2f", "#292c2d", "#1c1f20"),
     ("#74807d", "#5d6362", "#4b4f4f", "#383f3f", "#202526"), ("#3f9aa0", "#1f4145")),
]


def floor(f, seams=()):
    base, light, dark, _, _ = f
    img, d = new(16, 16, base)
    d.line((0, 0, 15, 0), light)
    d.line((0, 0, 0, 15), light)
    for line in seams:
        d.line(line, dark)
    return img, d


for t, (f, wall, (neon, neon_dim)) in enumerate(THEMES):
    y = t * 16
    base, light, dark, slab, deep = f
    hi, mid, low, dim, joint = wall

    put(floor(f)[0], 0, y, 16, 16)

    img, d = floor(f)
    d.line((9, 5, 11, 5), dark)
    d.line((10, 6, 12, 6), dark)
    d.point((4, 11), light)
    if t == 2:
        d.line((3, 3, 6, 3), "#2f4c4b")
        d.point([(3, 4), (4, 4), (3, 5)], "#2f4544")
    put(img, 16, y, 16, 16)

    img, d = floor(f, [(1, 7, 15, 7), (5, 1, 5, 6), (10, 8, 10, 15)])
    d.line((1, 8, 9, 8), light)
    d.line((11, 8, 15, 8), light)
    d.line((6, 1, 6, 6), light)
    put(img, 32, y, 16, 16)

    img, d = new(16, 16, slab)
    d.line((0, 0, 15, 0), dark)
    d.line((0, 0, 0, 15), dark)
    d.polygon([(8, 3), (13, 3), (13, 7), (11, 5)], base)
    d.line((8, 3, 13, 3), light)
    d.line([(3, 12), (4, 11), (4, 9)], base)
    d.point((3, 13), base)
    if t == 2:
        d.line((3, 13, 6, 13), "#2f4c4b")
    put(img, 48, y, 16, 16)

    img, d = floor(f)
    d.rectangle((2, 2, 13, 13), dark)
    d.line((2, 13, 13, 13), light)
    d.line((13, 2, 13, 13), light)
    for x in (4, 6, 9, 11):
        d.line((x, 4, x, 11), deep)
    put(img, 64, y, 16, 16)

    # wall block from above
    img, d = new(16, 16, joint)
    bevel(d, (0, 0, 14, 14), mid, low, dim)
    if t == 1:
        bevel(d, (3, 3, 11, 10), hi, mid, low)
        d.line((1, 13, 13, 13), dim)
    else:
        bevel(d, (3, 3, 11, 11), hi, mid, dim)
    d.point((0, 0), hi)
    if t == 2:
        d.line((2, 2, 12, 2), "#2f5a59")
        d.line((2, 2, 2, 12), "#2f5a59")
        d.point([(3, 3), (4, 3), (3, 4)], low)
        d.point([(11, 11), (10, 11)], "#2f4c4b")
    put(img, 80, y, 16, 16)

    # wall face, one neon line
    img, d = new(16, 8, joint)
    d.line((0, 0, 15, 0), dim)
    d.line((0, 3, 15, 3), neon)
    d.line((0, 4, 15, 4), neon_dim)
    d.rectangle((0, 5, 15, 7), deep)
    d.line((0, 7, 15, 7), INK)
    put(img, 96, y, 16, 8)

    # step block: pyramid cap on a short face
    img, d = new(16, 16, joint)
    pyramid(d, 0, 0, 15, 10, hi, mid, low, dim)
    d.line((0, 11, 15, 11), joint)
    d.rectangle((0, 12, 15, 15), dim)
    d.line((0, 13, 15, 13), neon)
    d.line((0, 15, 15, 15), INK)
    put(img, 112, y, 16, 16)

# ---------------------------------------------------------------- props, y=48
img, d = new(16, 16, "#3d2c13")
d.rectangle((0, 0, 15, 12), "#74602f")
d.line((0, 0, 15, 0), "#8d7036")
pyramid(d, 1, 1, 14, 11, "#a5823a", "#806932", "#5f4c27", "#534122")
d.line((15, 1, 15, 12), "#534122")
d.line((0, 12, 15, 12), "#64522a")
d.rectangle((0, 13, 15, 14), "#453417")
d.line((0, 15, 15, 15), "#2a1d0c")
put(img, 0, 48, 16, 16)

img, d = new(16, 16, "#1a1712")
d.rectangle((1, 1, 14, 14), "#2b2418")
pyramid(d, 3, 3, 12, 12, "#4a3b20", "#41341c", "#352a18", "#2e2415")
d.line((1, 14, 14, 14), "#3d3220")
d.line((14, 1, 14, 14), "#3d3220")
put(img, 16, 48, 16, 16)

WOOD = pal("a#d6b582 b#b79566 c#9c7a4e d#826139 e#694723 f#3a2712 g#8d9099 h#5a5d68")
put(grid(WOOD, """
kkkkkkkkkkkkkkkk
kghaaaaaaaaaaghk
khbbbbbbbbbbbbhk
kabeeeeeeeeeabck
kabcceddcedabfck
kabccedddeabfdck
kabccedceabfddck
kabcceddabfcddck
kabccedabfecddck
kabcceabfcecddck
kabccabfdcecddck
kabcabfddcecddck
kababfffffffffck
kgbbbbbbbbbbbbgk
kghccccccccccghk
kkkkkkkkkkkkkkkk
kghddddddddddghk
khdeeeeeeeeeedhk
keddddeddddedddk
keccccecccceccdk
keddddeddddedddk
kheeeeeeeeeeeehk
kghffffffffffghk
kkkkkkkkkkkkkkkk
"""), 32, 48, 16, 24)

STONE = pal("a#a7aba3 b#8d9288 c#6b7068 d#474b46 e#31342f f#1c1a18 o#7a3a1c p#c0622a g#8a6d33 h#534122")
put(grid(STONE, """
................
................
................
...kkkkkkkkkk...
.kkaaaaaaaaaakk.
kaabffffffffbbck
kabffoppppoffcck
kabffoooooofffck
kacbffffffffcddk
kabccccccccccddk
kabbbcccccccdddk
kkbbcccccccdddkk
.khgggggggggghk.
.kkbccccccccdkk.
..kkddddddddkk..
...kbccccccdk...
...kbccccccdk...
...kbccccccdk...
..kkkkkkkkkkkk..
.kabbbbbbbbbcck.
.kbcccccccccddk.
.kbcccccccccddk.
.keeeeeeeeeeeek.
.kkkkkkkkkkkkkk.
"""), 48, 48, 16, 24)

FIRE = pal("w#fff3b0 y#ffd75e o#ff9a33 r#e2552a")
for i, rows in enumerate(("""
............
.....r......
............
......r.....
.....rr.....
.....ror....
....rror....
...rroor.r..
...rooyorr..
..rrooyoor..
..rooyyyor..
.rrooywyoor.
.rooywwwyor.
.rooywwwyor.
..rooywyoor.
...rrooorr..
""", """
.......r....
............
............
.....r......
......r.....
.....rrr....
....rroor...
..r.rooor...
..rrroyoor..
..rrooyoor..
..roooyyor..
.rrooyywyor.
.roooywwyor.
.rooywwwyor.
..rooywyoor.
...rrooorr..
""", """
............
............
....r.......
.......r....
......rr....
.....rrr....
....rror....
....rooorr..
...rroyoor..
..rroyyoor..
..rooyyoorr.
.rrooywyoor.
.rooywwyoor.
.rooywwwyor.
..rooywyoor.
...rrooorr..
""", """
.....r......
............
......r.....
.....rr.....
....rrr.....
....roor....
...rrorr....
...roooorr..
..rrooyoor..
..roooyoor..
..rooyyyor..
.rrooywyoor.
.rooywwyoor.
.rooywwwyor.
..rooywyoor.
...rrooorr..
""")):
    put(grid(FIRE, rows), 64 + i * 12, 48, 12, 16)

PLANT = pal("a#a6e07a b#5fb060 c#35784f d#1f4a3a p#b98a5a q#8a5c3a r#5e3b28 s#33201a m#ffd75e")
put(outline(grid(PLANT, """
................
................
................
.......a........
......aab.......
..aa..abb..aa...
..abb.abc.aabb..
...bbcabcabbcb..
...cbbabcbbcc...
.aa.cbbbcbcc.aa.
.abbbcbbcbcaabb.
..cbbbcbccbbbc..
...ccbbccbbcc...
.....ccbbcc.....
...ddccccccdd...
...pppppppppq...
...qrrrrrrrrs...
....pqqqqqrs....
....pqqqqqrs....
....pqqqqrrs....
.....qqqrrs.....
.....rrrrss.....
................
""" + "................\n")), 112, 48, 16, 24)

put(outline(grid(pal("a#b6b9c2 b#8f929e c#6d707d d#4b4e5a e#343741 g#c29c4c h#74602f"), """
................
................
......aabb......
....aaabbbcc....
....aabbbccc....
...aabbbbbccd...
...abbbbbbccd...
...abddbddccd...
...abbbbbbccd...
...abbbcbbccd...
....bbbccbcd....
....bbddbccd....
.....bbbccd.....
......cccd......
....aabccddd....
...abbbbcccdd...
..abbbbbcccddd..
..abbcbbccdddd..
..bbccbbccddde..
...cccccccdde...
.....ddddde.....
.aaaaaaaaaabbbc.
.abbbbbbbbccccd.
..cdddddddddde..
..bccccccccccd..
..bcgggggggggd..
..bchhhhhhhhhd..
..bccccccccccd..
..bccccccccccd..
.abbbbbbbbbbccd.
.dddddddddddeee.
................
""")), 128, 48, 16, 32)

put(grid(WOOD | pal("G#ffd75e H#c29c4c I#74602f"), """
..kkkkkkkkkkkkkkkk..
.kHHbbbbbbbbbbbbHHk.
kHGHccccccccccccHGHk
kHGHccccccccccccHGHk
kHHIddddddddddddHHIk
kHHIddddddddddddHHIk
kHHIeeeeekkkkeeeHHIk
kIIIeeeekGGHHkeeIIIk
kkkkkkkkkGkkHkkkkkkk
kHHIccccckHHIkccHHIk
kHGIdddddkkkkdddHGIk
kHHIddddddddddddHHIk
kHHIeeeeeeeeeeeeHHIk
kHHIeeeeeeeeeeeeHHIk
kIIIffffffffffffIIIk
kkkkkkkkkkkkkkkkkkkk
"""), 144, 48, 20, 16)

put(outline(grid(pal("a#8a8778 b#6b685e c#4d4a46 d#34322f"), """
................
....aaab........
...aabbbb.......
..aabbbbbc......
..abkkbkkc..ab..
..bbkkbkkc.bc.b.
..cbbbkbcc.abcc.
...cbkbkc.bbd...
...cccccd.d.c...
................
""")), 164, 48, 16, 10)


# ---------------------------------------------------------------- characters
def person(y, colors, head, body, legs, back=None):
    """Six 20x24 frames: idle x2, walk x4. Legs, whatever trails behind and the upper body are layers."""
    upper = grid(colors, head + body.strip("\n"), 20)
    # (leg pose, trailing pose, upper-body offset); the passing poses rise 1px
    for i, (leg, tail, dy) in enumerate(((0, 0, 0), (0, 0, 1), (1, 1, 0), (2, 2, -1), (3, 1, 0), (4, 2, -1))):
        img, _ = new(20, 24)
        step = grid(colors, legs[leg], 20)
        img.alpha_composite(step, (0, 23 - step.height))
        if back:
            img.alpha_composite(grid(colors, back[tail], 20), (0, 15 + dy))
        img.alpha_composite(upper, (0, 2 + dy))
        put(outline(img), i * 20, y, 20, 24)


# l trousers, z/Z near boot, m/M far leg and boot
LEGS = ("""
......lll..lll......
......lll..lll......
......zzz..zzz......
......zzZZ.zzZZ.....
""", """
......mml..lll......
.....mmm...lll......
....MMM.....zzz.....
....MM......zzZZ....
""", """
.......mllll........
......mmlll.........
......MMzzz.........
........zzZZ........
""", """
......lll..mmm......
.....lll...mmm......
....zzz.....MMM.....
....zz......MMMM....
""", """
.......lllmm........
.......lllmmm.......
.......zzz.MM.......
.......zzZZ.........
""")

person(80, pal("T#7fe0cf t#3fb0a4 u#2b8683 g#e8c06a G#a5823a v#141a2a V#26304a y#ffe08a w#ffffff "
               "c#f3e6c8 C#cbb48e D#94795c n#555c80 N#7a82a6 j#343a55 h#ffd75e s#8a5a34 m#23283c M#5a3826 l#3a4060 "
               "z#8a5a38 Z#b57d4e"), """
.....TTT............
....TTTTTTTtt.......
....TTTTTTtttttt....
...TTTTTtttttttttt..
..TTTTttttgggggggt..
..TTtttttgvvvvvvvgt.
..Ttttttgvvvvvvvvvg.
..ttttttgvwyvvvwyvg.
..tttttugvyyvvvyyvG.
..uttttuGvyyvvvyyVG.
..uuttuuGVvvvvvvvVG.
...uuuuuccccccccccC.
....uuuCccccCCcccC..
""", """
.....DDCCCccCCCD....
....uNnnnnnsnnnj....
....uNnjnnsnnnjn....
....uGGGGGhhGGGn....
.....jnnnnnnnjj.....
""", LEGS, ("""
....CC..............
...CcD..............
...CD...............
...C................
""", """
...cC...............
.cccD...............
.CD.................
""", """
.ccC................
.cCD................
..D.................
"""))

person(104, pal("a#59637f o#23232f c#15151d s#c08050 S#d69a69 t#9c6040 u#744530 w#ffffff e#1a1420 r#8a3434 "
                "h#4d4a70 H#6d6996 i#363355 j#25233a g#ffc44d G#d18f2e q#7d808c l#3c4a6b m#242b42 M#7d808c "
                "z#c9ccd6 Z#ffffff"), """
.....oo.oooo.oo.....
...oaaooaaoooooooo..
..oaaooaaooooooooo..
..oaoooooooooooooo..
..ooooooocooocoooc..
..ooooocsoocsoocSs..
..oocossSSSsSSSSSs..
..octtsSweSSSSweSs..
..ccutsSeeSSSSeeSs..
...cttsSeeSSSSeeSs..
....tusssSSSSSSSSt..
.....ttsssSwwwwSt...
......utsssSrrSt....
""", """
....qqiuutttiqq.....
...HgGjhiiiihgGj....
...HgGjhghghhgGj....
...hjjihghghhjjj....
...ssihhhhhhhhis....
.....jiiiiiiij......
""", LEGS)


CAT = pal("a#ffc070 b#f0943c c#c8692a d#8a4320 w#fff0d8 e#1a1420 y#9be86a n#e07a7a")
CAT_HEAD = grid(CAT, """
..........b....b....
..........bb..bb....
..........babbab....
.........aabcbbbb...
.........abbbbbbb...
.........byebbyeb...
.........byebbyeb...
.........bbwnnwwb...
""", 20)
CAT_SIT = """
.cb.....bbbwwwwb....
.bc...bbbcbbwwb.....
.bb..bbbbbcbbwb.....
..bbcbbcbbcbbwb.....
...bbdccbbbwdww.....
"""
# (lift of the body, head row, body)
for i, (lift, top, body) in enumerate((
        (0, 3, CAT_SIT),
        (0, 4, CAT_SIT),
        (0, 2, """
.b...bbbbbbwwwwb....
.cbbbbcbbcbbbwb.....
...bbbcbbcbbbb......
..dcc.......bcc.....
.dd..........ww.....
"""),
        (1, 1, """
.b...bbbbbbwwwwb....
.cbbbbcbbcbbbwb.....
..cbbbcbbcbbbb......
....bccc..dbb.......
.....cw...dw........
"""))):
    img, _ = new(20, 16)
    body = grid(CAT, body, 20)
    img.alpha_composite(body, (0, 15 - lift - body.height))
    img.alpha_composite(CAT_HEAD, (0, top))
    put(outline(img), i * 20, 128, 20, 16)

# ---------------------------------------------------------------- exhibit stand
img, d = new(56, 48)
SLAB = "#7c7f88", "#5a5d66", "#33363d"
d.rectangle((0, 0, 55, 39), INK)
for x0, x1 in ((7, 20), (21, 34), (35, 48)):
    bevel(d, (x0, 0, x1, 4), *SLAB)
    bevel(d, (x0, 33, x1, 38), *SLAB)
for y0, y1 in ((7, 14), (15, 23), (24, 31)):
    bevel(d, (1, y0, 5, y1), *SLAB)
    bevel(d, (50, y0, 54, y1), *SLAB)
for x in (0, 49):  # heavier corner blocks, each with a bronze rivet
    for y in (0, 32):
        d.rectangle((x, y, x + 6, y + 7), INK)
        bevel(d, (x + 1, y + (y > 0), x + 5, y + 6), "#a3a6ae", "#747780", "#3a3e49")
        d.rectangle((x + 2, y + 2, x + 4, y + 4), "#534122")
        d.rectangle((x + 2, y + 2, x + 3, y + 3), "#a5823a")
        d.point((x + 2, y + 2), "#e0b45a")
d.rectangle((6, 5, 49, 32), INK)
d.point([(54, 0), (55, 0), (55, 1)], (0, 0, 0, 0))  # chipped corner and cracks
d.point([(53, 0), (54, 1), (54, 2), (55, 2)], INK)
d.point([(27, 1), (28, 2), (28, 3), (3, 18), (3, 19), (4, 20), (52, 26), (51, 27), (51, 28)], "#33363d")
d.rectangle((19, 34, 36, 37), "#3d2c13")  # bronze name plate
d.rectangle((20, 34, 35, 36), "#74602f")
d.line((20, 34, 35, 34), "#b8924a")
d.line((23, 36, 32, 36), "#534122")
d.rectangle((43, 34, 45, 36), "#1d2a26")  # indicator light
d.rectangle((43, 34, 44, 35), "#5be59a")
d.point((43, 34), "#d5ffe6")
d.rectangle((6, 39, 49, 42), INK)  # stone neck, then a stepped base
for x0, x1 in ((7, 20), (21, 34), (35, 48)):
    bevel(d, (x0, 39, x1, 41), "#4b4e57", "#3f424b", "#282a31")
d.rectangle((1, 42, 54, 47), INK)
for x0, x1 in ((2, 14), (15, 27), (28, 40), (41, 53)):
    bevel(d, (x0, 43, x1, 46), *SLAB)
put(img, 128, 128, 56, 48)

# ---------------------------------------------------------------- HUD icons
ICON = pal("r#d83a3f R#ff8f85 s#a02438 a#e8eaf0 b#a9adb8 c#6d707d d#4b4e5a B#4aa8ff C#a8e0ff D#2467c8 w#f2ecd8 x#b8b09c "
           "o#f0943c p#fff0d8")
for i, rows in enumerate(("""
............
..rrr..rrr..
.rRRrrrrrrr.
.rRrrrrrrrs.
.rrrrrrrrrs.
.rrrrrrrrss.
..rrrrrrss..
...rrrrss...
....rrss....
.....rs.....
............
............
""", """
............
.....ab.....
...aaabbb...
.aaaaabbbbc.
.aabbbccccc.
.aabbbccccc.
.aabbbccccd.
.aabbbccccd.
..abbbcccd..
...bbbccd...
.....bc.....
............
""", """
............
.....CC.....
....CCBB....
...CCBBBB...
..CCBBBBBB..
.CCBBBBBBDD.
.BBBBBBBDDD.
..BBBBBDDD..
...BBBDDD...
....BDDD....
.....DD.....
............
""", """
............
...ww..ww...
...ww..ww...
.w.ww..ww.w.
.ww......ww.
.ww.wwww.ww.
...wwwwww...
..wwwwwwww..
..wwwwwwxx..
..wwx..xxx..
............
............
""", """
............
...wwww.....
..w....w....
.w.CC...w...
.w.C....w...
.w......w...
.w......w...
..w....wx...
...wwwwxxx..
........xxx.
.........xx.
............
""", """
............
..wwwwwwww..
.wwwwwwwwww.
.wwwwwwwwww.
.wkkwkkwkkw.
.wkkwkkwkkw.
.wwwwwwwwwx.
..wwwwwwxx..
...wwx......
...wx.......
...x........
............
""")):
    put(outline(grid(ICON, rows)), i * 12, 152, 12, 12)

# ---------------------------------------------------------------- Ken portrait
put(outline(grid(pal("a#59637f b#23232f c#1a1a23 d#121118 s#c08050 S#d69a69 z#e8b080 t#9c6040 u#744530 w#ffffff "
                     "e#1a1420 r#7a2f2f h#4a4668 H#6a668e i#33304a j#242236 g#ffc44d G#c98a2c p#c4c8d2 q#7d808c x#4b4e5a"), """
........................
.......bb.bbbb..bb......
.....baabbaabbbbbbbb....
....baabbaabbbbbbbbbb...
...baabbbbbbbbbbbbbbbc..
...babbbbbbbbbbbbbbbbc..
...bbbbbcbbbbcbbbcbbcc..
...bbbcbbccbbcsbbcssc...
...bbcccscccsssccsSSs...
...bcctssddddSSSdddSs...
...cttssSSSSSSSSSSSSs...
...cutsSSwweSSSSwweSs...
....utssSweeSSSSweeSs...
....tussSweeSSSSweeSs...
.....ttssSSSSStSSSSSs...
.....utssszSSSttSzSs....
......ttssSSwwwwSSst....
.......utssSSrrSSst.....
.....qq.iuuttsssti.qq...
...xqqxhiuuuutuuihxqqx..
..xgggGxhhiqqqqihxgggGx.
.hxgpqGxhhghhgihhxgpqGxj
hhxgqqGxhhghhgihhxgqqGxj
hhxGGGGxhhGhhGihhxGGGGxj
""")), 0, 168, 24, 24)

# ---------------------------------------------------------------- self-check and save
covered = Image.new("1", atlas.size)
for x, y, w, h in cells:
    covered.paste(1, (x, y, x + w, y + h))
stray = Image.composite(Image.new("L", atlas.size), atlas.getchannel("A"), covered)
assert atlas.size == (256, 192) and not stray.getbbox()
atlas.save(OUT, optimize=True)
print(f"{OUT.name}: {atlas.width}x{atlas.height}, {len(cells)} cells, no bleed")
