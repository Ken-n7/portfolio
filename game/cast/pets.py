"""The pets. The layer format is in ../build_cast.py."""
from math import pi, sin


def fit(grid, w, h):
    """Squash or stretch a grid to w by h, nearest pixel, standing on the floor in the middle of the cell."""
    rows = grid.strip("\n").split("\n")
    wide = max(map(len, rows))
    rows = [r.ljust(wide, ".") for r in rows]
    return dict(at=(20 - w // 2, 34 - h),
                grid="\n".join("".join(rows[y * len(rows) // h][x * wide // w] for x in range(w)) for y in range(h)))


JELLY = """
.......bcccccccc......
.....bccddddccccccb...
...bccdddddddccccccb..
..bccddddddccccccccc..
.bcccdddddcccccccccccb
.bcccdddccccccccccccc b
bbccccccccccccccccccc b
bbcccccccccccccccccccb
bbbccccccccccccccccccb
bbbcccccccccccccccccbb
abbbccccccccccccccccbb
aabbbbccccccccccccbbbb
aaabbbbbbbbbbbbbbbbbba
.aaaabbbbbbbbbbbbbbaa.
..aaaaaaaaaaaaaaaaaa..
""".replace(" b", "b")
#        crouch  crouch  launch   in the air                    reach    land        idle: breathes, and never quite settles
SHAPE = ((24, 12), (26, 10), (18, 18), (18, 17), (20, 15), (20, 15), (18, 17), (26, 10))
REST = ((22, 14), (22, 14), (24, 13), (24, 13), (22, 14), (20, 15), (20, 16), (20, 15))


def slime(f, moving):
    w, h = (SHAPE if moving else REST)[f]
    lw, lh = (SHAPE if moving else REST)[f - 1]       # the key floats, so it is a frame behind, but never outside
    top, right = 34 - h, 20 + w // 2
    jiggle = ("bottom", 1, 1)
    return [dict(fit(JELLY, w, h), wave=jiggle),
            dict(at=(max(20 - lw // 2, 20 - w // 2) + 3, 34 - lh // 3 - 2), grid=".qqp.....\nqppqppppp\nqpqqqqqqq\n.qq..q.q."),
            dict(at=(20 - w // 2 + 5, top + 2), wave=jiggle, grid=".hh\nhh\nh"),
            dict(at=(right - 12, top + h // 2 - 2), grid="kk....kk\nkk....kk\nkk....kk")]


def ghost(f, moving):
    bob = round(1.4 * sin(f * pi / 4))
    late = round(1.4 * sin((f - 1) * pi / 4))
    lean = 1 if moving else 0
    return [
        dict(at=(10 - 2 * lean, 21 + bob), wave=("right" if moving else "top", 2, 2, 0), grid=RAGS_RUN if moving else RAGS),
        dict(at=(12, 8 + bob), grid="""
.....ccccccc.....
...cccddddddcc...
..ccddddddddddc..
.bccdddddddddddc.
.bccdddddddddddc.
bbccddddddddddddc
bbccddddddddddddc
bbccddddddddddddc
bbccddddddddddddc
bbcccdddddddddddc
abbcccddddddddddc
abbccccdddddddccc
abbbccccccddccccb
.abbccccccccccccb
.abbbccccccccccb.
"""),
        dict(at=(17 + lean, 13 + late), grid="""
.kk....kk.
kkk....kkk
kkk....kkk
kkk....kkk
.kk....kk.
..........
....kk....
....kk....
""")]


RAGS = """
...abbccccccccccccb
...abbbcccccccccccb
..aabbbcccccccccbb.
..abbbccccbbccccbb.
..abbbcccbbbccccb..
.aabbccc.abbcccbb..
.abbbcc..abbccb....
aabbbb...abbcb.....
abbb......abb......
aab.......ab.......
aa.................
"""
RAGS_RUN = """
......abbbcccccccccccb
....abbbbcccccccccccbb
..aabbbcccccccccccccb.
aabbbbcccccbccccccbb..
..aabbbbbbbccccccbb...
......abbbccccbb......
..aabbbccccbb.........
aabbbbbbbb............
...aaaa...............
"""

CAST = {
    # The hero's cat: a Siamese, all mask and blue eyes, who judges everybody.
    "cat": dict(
        gait="gallop",
        pal="a#2b1d1e m#4a332e n#6e4d40 b#9a8068 c#c9b38c d#e3d3ac E#5bb4e4 e#2f73ad",
        eyes=[(18, 24, 2, 1, "#4a332e"), (25, 24, 2, 1, "#4a332e"), (18, 25, 2, 1, "#000000"), (25, 25, 2, 1, "#000000")],
        legs=((11, "cc\nmm\nmm\nmm\nmm"), (22, "cc\ncc\nmm\nmm\nmm")),
        layers=[
            # tail
            dict(at=(5, 23), wave=(("bottom", "right"), 2, 2), run=((2, 21), """
aam......
mmnmmm...
.mmnnnmmm
...mmmnnn
"""), grid="""
.mm...
mnmm..
mna...
mnm...
.mnm..
.mnnm.
..mnmm
...mmm
...amm
"""),
            dict(at=(9, 25), run=((9, 22), """
...bcccccccc......
.bccccccccccccc...
bcccccccccccccccc.
bcccccccccccccccc.
bbcccccccccccccc..
.bbcbbbbbccccccc..
..bb.....bbcccb...
"""), grid="""
......bccccccccc..
.....bcccccccccc..
....bccccccccccc..
...bcccccccccccc..
..bccccccccccddc..
.bccbbbcccccdddc..
.bcbcccbccccddcc..
bbcbccccbccckdcc..
.bbbmmmmmmmmkmmm..
"""),
            # ears: the far one flicks
            dict(on="head", at=(15, 17), run=((19, 16), "m...\nmm..\nmnm.\nmnmm"), grid="""
m...
mm..
mnm.
mnmm
"""),
            dict(on="head", at=(24, 17), only="open", run=((28, 16), "..m\n.mm\nmnm\nmnm"), grid="""
..m
.mm
mnm
mnm
"""),
            dict(on="head", at=(24, 19), only="shut", grid="""
.mmm
mnnm
"""),
            dict(on="head", at=(14, 20), run=((18, 19), """
.bccccccccccc..
bcccccccccccccc
bccccmccccmcccc
bcccmmmmmmmmmmc
bccmEEmmmmmEEmm
bccmEEmmmmmEEmm
bbccmmmmaammmmc
.bbccmmmmmmmmc.
..bbbccmmmmcc..
"""), grid="""
.bccccccccccc..
bcccccccccccccc
bccccmccccmcccc
bcccmmmmmmmmmmc
bccmEEmmmmmEEmm
bccmEEmmmmmEEmm
bbccmmmmaammmmc
.bbccmmmmmmmmc.
..bbbccmmmmcc..
"""),
        ]),
    # Slime: swallowed somebody's key and feels fine about it.
    "slime": dict(pal="a#1a4238 b#28664f c#3f9364 d#74bd80 h#d6efc4 q#e2b646 p#9a6f2a", frames=slime),
    # Ghost: was here before the doors.
    "ghost": dict(pal="a#46506e b#6d7a9a c#9caabf d#c6d0da", frames=ghost),
}
