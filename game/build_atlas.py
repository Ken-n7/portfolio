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
# Everyone is built the same way: a big square head in two or three flat shades,
# a body barely taller than its belt, and two stubs for feet.
FEET = ("""
......zzz....zzz....
......zzz....zzz....
......zzz....zzz....
""", """
....mmm......zzz....
....mm.......zzz....
.............zzzz...
""", """
........mmmzzz......
.........mmzzz......
...........zzz......
""", """
....zzz......mmm....
....zz.......mmm....
.............mmmm...
""", """
........zzzmmm......
........zzzmm.......
........zzz.........
""")


def person(y, colors, head, body):
    """Six 22x24 frames: idle x2, run x4. The head moves on its own, so it nods as they breathe
    and leans into a run."""
    head, body = grid(colors, head, 20), grid(colors, body, 20)
    for i, (feet, dy, hx, hy) in enumerate(((0, 0, 0, 0), (0, 0, 0, 1), (1, 0, 1, 1), (2, -1, 1, -1), (3, 0, 1, 1),
                                            (4, -1, 1, -1))):
        img, _ = new(22, 24)
        img.alpha_composite(grid(colors, FEET[feet], 20), (1, 20))
        img.alpha_composite(body, (1, 21 - body.height + dy))
        img.paste(head, (1 + hx, 21 - body.height - head.height + hy), head)
        put(outline(img), i * 22, y, 22, 24)
    return head, body


person(80, pal("T#7fd8cb t#45a89f u#2f7f80 g#f3e2b8 G#c9a868 d#b98465 s#eab58d S#f7cfa8 m#9a5a44 r#d8433f R#a32c38 "
               "n#3b4668 N#2a3350 c#2f7f80 h#f2c14e z#7a4b33"), """
......tTTTTTtt......
....tTTTTTTTtttt....
...tTTTTttttttttt...
..tTTttttttttttttt..
..tTtttttttttttttt..
.tTtttttttttttttttt.
.tTttttggggggggggGt.
.tTtttgGddddddddddg.
.tTtttgsskssssskSSg.
.ttttugsskssssskSSg.
.ttttugsssssssssSSg.
.ttttuugssssmmsssg..
..tttuuuggggggggGu..
""", """
...rrrrrrrrrrrrrr...
...RrrrrrrrrrRRRR...
...ucnnnnhhnnnncu...
....cNNNNNNNNNNc....
""")

KEN = pal("a#4a4f66 o#25252f q#8d95a3 G#c98a2c g#ffc44d d#a5673f s#c98a5a S#dda070 t#8a5434 w#ffffff "
          "h#6a63a0 H#8a84c0 i#474270 j#ffd75e z#e6e8ee m#9a9fae")
ken_head, ken_body = person(104, KEN, """
....ooo.oooo.oo.....
...oaaooaaooooooo...
..oaaooaoooooooooo..
.oaaqoooooooooooooo.
.oaoqoooooooooooooo.
.oooqoooosooosooooo.
.oooqodsosssossssoS.
.ooGGGdssssssssssSS.
.ooGgGdsskssssskSSS.
.ooGgGdsskssssskSSS.
..oGGGdssssssssssSS.
...ttddsssswwwsssS..
.....ttdsssssssS....
""", """
...iHHHttttttHHHi...
...HhhhhhjhjhhhhH...
...shhhhhjhjhhhhS...
....iiiiiiiiiiii....
""")

CAT = pal("a#ffc070 b#f0943c c#c8692a w#fff0d8 n#e07a7a")
CAT_HEAD = grid(CAT, """
.bb......bb.
.bab....bab.
.babccccbab.
.abbbccbbbb.
abbbbbbbbbbb
abkbbbbbbkbb
abkbbbbbbkbb
bbbwwnnwwbbb
.bbbwwwwbbb.
""", 12)
# (head at, body); 20x16 each: sitting x2, running x2
for i, (at, body) in enumerate((
        ((5, 1), """
..................
.b.....bbbbbbbb...
.bb....bbwwwwbb...
..bb..bbbwwwwbb...
...bbbbbbwwwwbb...
.......ww....ww...
"""),
        ((5, 2), """
..................
.......bbbbbbbb...
bb.....bbwwwwbb...
.bbb..bbbwwwwbb...
...bbbbbbwwwwbb...
.......ww....ww...
"""),
        ((7, 1), """
b.................
bb.bbbbbbbbbbbb...
.bbbcbbcbbbbbbb...
...bbbbbbbbwwb....
..bbb......bbb....
..w..........w....
"""),
        ((7, 0), """
..................
bb.bbbbbbbbbbbb...
.bbbcbbcbbbbbbb...
...bbbbbbbbwwb....
.....bb..bb.......
.....w...w........
"""))):
    img, _ = new(20, 16)
    img.alpha_composite(grid(CAT, body, 20), (0, 8 + (at[1] > 0)))
    img.paste(CAT_HEAD, at, CAT_HEAD)
    put(outline(img), i * 20, 128, 20, 16)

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
img.alpha_composite(ken_body.resize((20, 4)), (2, 18))
img.paste(ken_head, (2, 5), ken_head)
put(outline(img), 0, 168, 24, 24)

# ---------------------------------------------------------------- self-check and save
covered = Image.new("1", atlas.size)
for x, y, w, h in cells:
    covered.paste(1, (x, y, x + w, y + h))
stray = Image.composite(Image.new("L", atlas.size), atlas.getchannel("A"), covered)
assert atlas.size == (256, 192) and not stray.getbbox()
atlas.save(OUT, optimize=True)
print(f"{OUT.name}: {atlas.width}x{atlas.height}, {len(cells)} cells, no bleed")
