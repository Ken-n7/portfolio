"""Draw game/atlas.png from scratch: original pixel art for the museum game.

Run: python3 game/build_atlas.py   (needs only Pillow)
Everything here is drawn by this script; no sprite comes from another game or pack.
The rectangles are mirrored by ATLAS in game.js; change both together.
Only people, the cat and loot get an ink outline; walls and furniture are shaded in
their own colour so they sit back. Light comes from the top left. Cast shadows are the engine's job, so none are baked in.
"""
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw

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


def grid(colors, rows, w=None, ink=INK):
    """Character-grid sprite. '.' and ' ' are transparent, 'k' is always ink."""
    rows = rows.strip("\n").split("\n")
    img, d = new(w or max(map(len, rows)), len(rows))
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c not in ". ":
                d.point((x, y), ink if c == "k" else colors[c])
    return img


def outline(img, ink=INK):
    """1px of ink all round whatever is opaque."""
    out = img.copy()
    a = img.getchannel("A").load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            if not a[x, y] and any(0 <= i < w and 0 <= j < h and a[i, j]
                                   for i, j in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                out.putpixel((x, y), ImageColor.getrgb(ink) + (255,))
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
    (("#30333f", "#383c49", "#2a2d38", "#3b3f4d", "#23252f"),
     ("#5f6373", "#525666", "#484b5a", "#3d404e", "#2e303c"), ("#a8323c", "#4a2029")),
    (("#312a48", "#3a3255", "#2a243f", "#40365d", "#241f36"),
     ("#5a5d77", "#4c4f67", "#43455b", "#383a4e", "#2a2b3b"), ("#6a48d0", "#2e2458")),
    (("#263b41", "#2d454b", "#213439", "#30494f", "#1b2b30"),
     ("#5c7274", "#4e6264", "#445658", "#38484a", "#28363a"), ("#3f9aa0", "#1f4145")),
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
    base, light, dark, pale, deep = f
    hi, mid, low, dim, joint = wall

    put(floor(f)[0], 0, y, 16, 16)

    img, d = floor(f)                       # a chip out of one corner
    d.line([(11, 1), (12, 3), (14, 4)], dark)
    d.point([(5, 11), (6, 11)], dark)
    put(img, 16, y, 16, 16)

    img, d = floor(f, [(4, 6, 10, 6), (4, 6, 4, 11), (10, 6, 10, 9)])    # worn outline of an old slab
    d.line((6, 11, 9, 11), dark)
    put(img, 32, y, 16, 16)

    img, d = new(16, 16, pale)              # paler slab
    d.line((0, 0, 15, 0), light)
    d.line((0, 0, 0, 15), light)
    d.line((1, 15, 15, 15), base)
    put(img, 48, y, 16, 16)

    img, d = floor(f, [(1, 8, 15, 8), (7, 9, 7, 15)])                    # split into small bricks
    put(img, 64, y, 16, 16)

    # wall blocks from above: soft facets round a flat panel, or meeting in a point
    for x, inset in ((80, 4), (128, 7)):
        img, d = new(16, 16, joint)
        pyramid(d, 0, 0, 14, 14, hi, mid, low, dim)
        if inset == 4:
            bevel(d, (4, 4, 10, 10), dim, mid, hi)
        put(img, x, y, 16, 16)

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

WOOD = pal("b#b79566 c#9c7a4e d#826139 e#694723 f#3a2712")
img, d = new(16, 24)                        # crate: a lid, then slats
d.rectangle((1, 8, 14, 23), "#2b1d12")
d.rectangle((2, 9, 13, 12), "#7d6040")
d.line((2, 9, 13, 9), "#93744f")
d.line((2, 11, 13, 11), "#6a5034")
d.rectangle((2, 14, 13, 22), "#5b4229")
for x in (5, 9):
    d.line((x, 14, x, 22), "#453020")
d.line((2, 14, 13, 14), "#6e5235")
d.line((2, 19, 13, 19), "#76797f")
d.line((2, 20, 13, 20), "#4c4e55")
put(img, 32, 48, 16, 24)

STONE = pal("a#8d95a3 b#757c8b c#5f6573 d#474c59 e#2f323d f#1c1a18 o#7a3a1c p#c0622a")
put(grid(STONE, "................\n" * 12 + """
..aaaaaaaaaaaa..
.abffffffffffcd.
.abfoppppppofcd.
.abbffooooffccd.
.abbbbcccccccdd.
..bbbccccccccd..
...dddddddddd...
...bbcccccccd...
...bccccccccd...
..abbbbbbbbccd..
..bccccccccccd..
..eeeeeeeeeeee..
""".lstrip()), 48, 48, 16, 24)

FIRE = pal("w#fff3b0 y#ffd75e o#ff9a33 r#d9643a")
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

PLANT = pal("a#7db06a b#4d8856 c#30624b d#1f4539 p#8a6a4a q#6d4d35 r#4c3426 s#2f201a")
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
""" + "................\n"), "#15211e"), 112, 48, 16, 24)

put(outline(grid(pal("a#777b90 b#5f6377 c#4c4f62 d#3a3c4d e#2a2c39 g#8a6f3a h#54452a"), """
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
"""), "#1b1c26"), 128, 48, 16, 32)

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
# How these are built: a box seen slightly from its left, so the back third is
# one dark plane and the front is flat and light. The head is wider than the
# body. Eyes sit far apart, the far one right at the edge, under a band of shade
# from the hat. Colours are a little dirty, cloth and hair come in uneven clumps,
# and everyone is lopsided somewhere. Edges are pure black.
# Only what is above the feet: the engine draws feet, tails and the scarf.
SKIN = "s#ecc19b d#c08a7c D#9b625c e#262a38 o#ae4340 n#dd9080 k#000000 "


def upper(x, y, w, h, colors, rows):
    """One figure, standing on the bottom edge of its cell."""
    rows = rows.strip("\n").split("\n")
    for n, row in enumerate(rows):
        assert len(row) == w - 2, f"cell {x},{y} row {n} is {len(row)} wide, wanted {w - 2}: {row}"
    art = outline(grid(pal(colors), "\n".join(["." * w] + ["." + r + "." for r in rows] + ["." * w]), w, "#000000"), "#000000")
    img, _ = new(w, h)
    assert art.height <= h, f"cell {x},{y} is {art.height} tall"
    img.alpha_composite(art, (0, h - art.height))
    put(img, x, y, w, h)
    return img


# you: an explorer in an aviator cap, with a pack that is a bit too big
upper(0, 80, 26, 26, SKIN + "A#c18a56 a#8f5a35 b#5e3826 c#3a2119 f#e6d8bb F#a8917a y#e2ab3c Y#94602a l#58cfd2 L#dff8f4 m#23788a "
      "H#e55a48 r#bf302f R#74202b v#8c9a5c n#64713f N#3e472c p#8a6138 P#4f3324", """
..........aaaaaa........
.......bbaaaAAAAaa......
......bbbaaAAAaaaaa.....
.....bbbaYyyyyaYyyyya...
....bbbbYmLLlycYmLLly...
....bbbbYmLllycYmLlly...
....bbcbYmmmlycYmmmly...
....bbbbbYYYYbbbYYYYbb..
...FffFFfffFffffffFffff.
...FfffFDDDddddddddddd..
...FffFcdsssesssssssses.
...FfffcdsssesssssssseS.
...FFfFcddsssssssssssss.
....FFFcDdssssssoosss...
....cFFcRDdddssssssd....
..PPPcRRRrrrrHHHrrrr....
..PpppRRRRrrrrrrrrrrr...
.PppppPNRRnnnnvvvnnnn...
.PpYyppNNNnnnnnvnnnnn...
.PppppPccccbbyYbbbbbb...
.PPpppPNNNnnnnnnnnNN....
..PPPPPNNNNNNNNNNNN.....
""".replace("S", "s"))

KEN = ("s#cb9169 d#9d6456 D#75453f e#1d1a26 w#f3efe6 k#000000 q#dadde6 Q#878ca0 t#35b0a2 T#1b6468 H#9ff0dc "
       "h#776a86 O#4a4058 o#2b2436 y#f0c65c u#cf9330 U#875722 x#f6eedb G#9aa0b2 g#5b6074 c#6fe6ea")
ken = upper(26, 80, 26, 26, KEN, """
..........oo...o........
......o..oOOo.oOo.......
......ooqqqqqqooOoo..o..
.....oqqhhOOooQQooooOo..
....oqqOhhOoooOhOooooo..
...ooqQoOhOooooohOooOoo.
..ooOqQooooOooooOooooooo
...ooqQoooooooooooooooo.
...oTqQToodoooDdoooDooo.
...TttttTDDdoDdddoDdddo.
...TtHttTdsssessssssses.
...TtHttTdsssessssssses.
...TttttTddssssssssssss.
....TTTToDdsssssswwwss..
.......ooDDdsssssssss...
......UUUuyyyyyyyuuu....
.....UUUuuuuxuuxuuuuu...
.....UUUUuuuxuuxuuuuu...
.....UUUdDuuuuuGGGGGGG..
......UUUUuuuudGccccccG.
.......UUUUUUUUggggggg..
""")

# visitors: a painter, a retired professor, a kid in a frog coat, a tour robot
upper(52, 80, 26, 26, SKIN + "H#6cc3ad t#2c827f T#17494f j#ee9850 q#c75a2c Q#7e3021 w#e4dcca W#a39786 p#c93f58 P#7e2744 y#e8ac32 B#3a67b5 b#7a5233 "
      "i#d9b98a", """
.............T..........
.......ttttttTttt.......
.....TttHHHHtttttttt....
....TTttHHttttttttttt...
....TTTttttttttttttttt..
...QqTTTTtTTTTTTTTtTT...
..qQjjqQqqjqqQqqjqqqQ...
.qjjqQqqjqQDDQdddQDdqq..
.qjqQqqjqqQdddddddddddq.
qjqqQqjqqQdssessssssses.
qqQqjqqqQqdssessssssses.
QqqqQqjjqQnndssssssssnn.
.QqjqqQqqQdDsssssssoos..
.QQqQqqqQQ.DdsssssssD...
..QQQQQQWWWwwwwwwww.....
.....WWWWwwwpPwwwwwwb...
.....WWWWwwpppwwwBbiww..
.....WWpWwwwPwwwBBBwww..
......WWWwyywwwwBwwwW...
......WWWWWWWwwwWWWWW...
""")
upper(78, 80, 26, 26, SKIN + "H#f3e2b6 t#cfab72 T#8a693f b#4e2a22 B#7b4433 w#efece2 W#a7a3a0 y#e2ab3c l#bfe9ea j#8e8a52 J#565636 c#6d6a42 g#b03a3a G#6e2430", """
............HH..........
........TTttHHHttt......
......TTTtttHHtttttt....
.....TTTTttHHttttttttt..
.....TTTttttttttTttttt..
.....bbbbBBBBBBBBBBBBB..
..TTTTTttttHHHHHtttttttt
.TTTTTTTTTTtttTTTTTTTTTT
....kkkkkkkkkkkkkkkkkkk.
....WWwwWDDyyyDddddddd..
....WwwwWdylelyssssssse.
....WWwwWdylelyssssssse.
....Wwwwwddyyysssnnssss.
.....WwwwdwwwwwwwwwwwwW.
.....WWwwwwwwwwWwwwwwW..
......WWWwwwwwwwwwwwW...
.....JJJJjWwwwwwwWjj....
.....JJJJjjjjgGjjjjjj...
.....JJccJjjjgGjcccjj...
.....JJccJjjjjGjcccjj...
......JJJJJjjjjjjjJJ....
""")
upper(104, 80, 26, 26, SKIN + "G#a3cb5e g#5b9a46 E#356239 F#1d3a2e W#efeee2 V#a9ad9c l#cfd79a L#8f9a62 Y#e2ab3c", """
......gGGg.....gGGg.....
.....EgWWkg...EgWWkg....
.....EgWWkgG..EgWVkg....
.....EEgggGggggggggg....
....EEgGGGggggggggggg...
...EEEgGGgggggEgggggggg.
...EEEEggggggggggggggggg
..EEFEEglLllllllllllllll
..EEEEglDDDdddddddddddl.
..EFEEglddssessssssssel.
..EEEEglddssessssssssel.
..EEEEgldnnsssssssssnnl.
...EEFglDddsssssoossssl.
....EEEgllDdsssssssdll..
......EEEglllllllllgg...
.....EEEEEgggYggggggg...
.....EEEFEgggggggggggg..
.....EFEEEgggYggggggg...
......FFFEEEEEEEEEEE....
""")
upper(130, 80, 26, 26, "Y#f3d47c y#cf9a38 o#8d5c25 O#54351d k#0c0f18 c#6fe6ea C#2b7f92 a#9aa0b2 A#565b6e g#c6cad6 G#868c9f D#4a4f61 r#d8433f R#7e2432 i#e8f6f0", """
................rr......
................rR......
.....y..........A.......
.....oyyyyyyyyyyAyyyy...
....oooYYYYYYYYYYYYYyy..
....oooYkkkkkkkkkkkkky..
....ooOYkCCkkkkkkkkkky..
..AAooOYkcccckkkkkkkky..
.AaaAoOYkciicCkkkccCky..
.AaAAooYkcccckkkkccCky..
..AAoooYkkCCkkkkkkkkky..
....oOoYkkkkkkcccckkky..
....ooOYkkkkkkkkkkkkko..
....oOOooooOOooooooooo..
......OOOOOOOOOOOOOOO...
.........DDGGGGGG.......
...AA..DDGggggggggg.aa..
..AaaA.DDGgrgyggkkkgAaa.
...AA..DDGgggggggkckg.AA
.......DDDGGgggggGGG....
""")

# pets
CAT = "C#fbf4e4 c#dccaa9 q#9a836b b#5f4038 B#38242a n#c98080 e#4fb6ea t#bf302f T#74202b y#e2ab3c k#000000"
upper(0, 106, 18, 18, CAT, """
....bb.....bb...
....bnb...bnb...
....bbbcccbbb...
...qqccCCcccCc..
...qqcbbbbbbcc..
...qqbeebbeebC..
...qqbeebbeebc..
...qqcbbnnbbcc..
....qqcbbbbcc...
....TTtttyttt...
...qqqcccCcccc..
...qqqccccCccc..
...qqqckccckcc..
...BBbbkbbbkbb..
""")
upper(18, 106, 22, 16, CAT, """
.........bb.....bb..
.........bnb...bnb..
.........bbbcccbbb..
........qqccCCcccCc.
...qqqqqqqcbbbbbbcc.
..qqcccccqbeebbeebC.
.qqccCcccqbeebbeebc.
.qqcccccqqcbbnnbbcc.
.Bqccccqq.qqcbbbbcc.
.BBqcccqqqTTtttyttt.
..BBqqqqccccccccq...
""")
upper(40, 106, 18, 18, "w#efeee6 W#ffffff v#b4bac6 V#757c90 k#000000 o#e89a2c O#a3551f", """
.......VwWw.....
......VwwWww....
......Vwwkwwoo..
......VvwwwwOoo.
......VVwww.OO..
.......Vww......
.......Vvw......
.V.....Vww......
.VVv...Vwww.....
.VvwwwwvwwwW....
..Vvwwwvvwwww...
..VVvwwwvvwww...
...VVvvwwwwwv...
....VVVVvvvv....
""")


def stretch(img, rows, cols):
    """Squash or pull a sprite by repeating (n) or dropping (-n) whole rows and columns."""
    def order(size, edits):
        return [i for i in range(size) for _ in range(0 if -i in edits else 2 if i in edits else 1)]
    ys, xs = order(img.height, rows), order(img.width, cols)
    out, _ = new(len(xs), len(ys))
    for y, sy in enumerate(ys):
        for x, sx in enumerate(xs):
            out.putpixel((x, y), img.getpixel((sx, sy)))
    return out


# a slime that has swallowed somebody's key
blob = grid(pal("W#eafff0 G#86dca0 g#46a578 D#23675c E#143f42 k#000000 y#e2ab3c Y#94602a"), """
.....gGGGGggg....
...gGGGGggggggg..
..gGWWGggggggggg.
..DGWGgggkgggggkg
.DDGGggggkgggggkg
.DDGgyyyggggggggg
.DDggyYyyyyyygggg
.DDDgyyygYgYgggDg
.EDDDgggggggggDD.
..EEDDDDDDDDDDD..
""", 17)
for i, (rows, cols) in enumerate((((), ()), ((-3, -8), (4, 13)), ((1, 8), (-6, -12)))):
    img, _ = new(21, 16)
    art = stretch(blob, rows, cols)
    img.alpha_composite(art, ((21 - art.width) // 2, 15 - art.height))
    put(outline(img, "#000000"), 58 + i * 21, 106, 21, 16)
GHOST = """
.....vwwww....
....vwwWWWw...
...vvwwWWwww..
..Vvvwwwwwwww.
..Vvwkkwwwkkw.
..Vvwkkwwwkkw.
..Vvwkkwwwkkw.
..Vvppwwkwwpp.
..Vvvwwwwwwww.
.VVvvwwwwwwww.
.V.Vvwwwwwwwv.
"""
for i, tail in enumerate(("""
...Vvvwwwwwwv.
...VV.vww.vv..
....V..v...v..
""", """
...Vvvwwwwwvv.
....Vv.wwv.v..
....V...v..v..
""")):
    upper(121 + i * 16, 106, 16, 18, "w#d6e0f2 W#ffffff v#97a3c8 V#5d6796 k#10121f p#d59ab4", GHOST + tail.strip("\n") + "\n")

# ---------------------------------------------------------------- exhibit stand
# A thin framed screen on a low plinth. The engine paints the cover and the neon line.
img, d = new(48, 40)
d.rectangle((4, 32, 43, 39), "#1f2029")
d.rectangle((14, 32, 33, 33), "#33353f")
d.rectangle((5, 34, 42, 35), "#5f6373")
d.line((5, 34, 42, 34), "#777b8c")
d.rectangle((5, 36, 42, 38), "#393b48")
d.rectangle((0, 0, 47, 31), INK)
bevel(d, (1, 1, 46, 30), "#9a9fb2", "#6d7184", "#4c4f60")
for x, a in ((1, 1), (46, -1)):             # brass corners
    for y, b in ((1, 1), (30, -1)):
        d.line((x, y, x + 3 * a, y), "#c89a45")
        d.line((x, y, x, y + 3 * b), "#c89a45")
d.rectangle((2, 2, 45, 29), INK)
put(img, 128, 128, 48, 40)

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
img, _ = new(24, 24)
img.alpha_composite(ken.crop((1, 2, 25, 26)))
put(img, 0, 168, 24, 24)

# ---------------------------------------------------------------- self-check and save
covered = Image.new("1", atlas.size)
for x, y, w, h in cells:
    covered.paste(1, (x, y, x + w, y + h))
stray = Image.composite(Image.new("L", atlas.size), atlas.getchannel("A"), covered)
assert atlas.size == (256, 192) and not stray.getbbox()
atlas.save(OUT, optimize=True)
print(f"{OUT.name}: {atlas.width}x{atlas.height}, {len(cells)} cells, no bleed")
