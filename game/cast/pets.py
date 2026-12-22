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
SHAPE = ((18, 9), (20, 8), (13, 14), (13, 13), (15, 12), (15, 12), (13, 13), (20, 8))
REST = ((17, 11), (17, 11), (18, 10), (18, 10), (17, 11), (16, 12), (15, 12), (16, 12))


def slime(f, moving):
    w, h = (SHAPE if moving else REST)[f]
    lh = (SHAPE if moving else REST)[f - 1][1]        # the key floats, so it rises and sinks a frame behind
    top, right = 34 - h, 20 + w // 2
    jiggle = ("bottom", 1, 1)
    return [dict(fit(JELLY, w, h), wave=jiggle),
            dict(at=(20 - w // 2 + 2, 34 - lh // 3 - 2), grid=".qq....\nqppqqqq\n.qq.q.q"),
            dict(at=(20 - w // 2 + 4, top + 1), wave=jiggle, grid=".hh\nh"),
            dict(at=(right - 9, top + h // 2 - 2), grid="kk..kk\nkk..kk\nkk..kk")]


def ghost(f, moving):
    bob = round(1.4 * sin(f * pi / 4))
    late = round(1.4 * sin((f - 1) * pi / 4))
    lean = 1 if moving else 0
    return [
        dict(at=(12 - 2 * lean, 23 + bob), wave=("right" if moving else "top", 2, 2, 0), grid=RAGS_RUN if moving else RAGS),
        dict(at=(14, 14 + bob), grid="""
...cccccc....
..ccddddddc..
.bcdddddddcc.
.bcddddddddc.
bccdddddddddc
bccdddddddddc
bccdddddddddc
bbccddddddddc
bbcccdddddccb
.bbccccccccb.
"""),
        dict(at=(17 + lean, 17 + late), grid="""
kk...kk
kk...kk
kk...kk
kk...kk
.......
...kk..
...kk..
""")]


RAGS = """
..bbccccccccccb
..abbccccccccb.
.aabbcccccccbb.
.abbccbbcccbb..
.abbcc.abbccb..
aabbc..abbcb...
abb....abbb....
ab.....ab......
a..............
"""
RAGS_RUN = """
....abbcccccccccb
..aabbccccccccccb
aabbbcccccccccbb.
.aabbbbbccccbb...
....abbbccbb.....
..abbccccb.......
aabbbbb..........
..aa.............
"""

CAST = {
    # The hero's cat: a Siamese, all mask and blue eyes, who judges everybody.
    "cat": dict(
        gait="trot",
        pal="a#2b1d1e m#4a332e n#6e4d40 b#9a8068 c#c9b38c d#e3d3ac E#5bb4e4 e#2f73ad",
        eyes=[(18, 25, 2, 1, "#4a332e"), (23, 25, 2, 1, "#4a332e"), (18, 26, 2, 1, "#000000"), (23, 26, 2, 1, "#000000")],
        legs=((12, "ccc\nmnm\nmmm"), (18, "ccc\nmnm\nmmm")),
        layers=[
            # tail
            dict(at=(7, 25), wave=(("bottom", "right"), 1, 1), run=((7, 18), """
.mm..
mnnm.
ma.nm
...nm
..mnm
..mnm
..mnm
...mn
"""), grid="""
.mm..
mnm..
mna..
mnm..
.mnm.
.mnnm
..mmm
...am
"""),
            dict(at=(11, 26), run=((10, 24), """
..bcccccccccc..
.bccccccccccccc
bcccccccccccccc
bccbccccccccccc
bbcccbcccccddcc
bbbccccccccddc.
.bbbbbbccccccc.
"""), grid="""
....bccccccc..
...bcccccccc..
..bccccccccc..
.bcbbccccddc..
.bbcccbccddcc.
bbcbcccbcckcc.
bbbcccccckccc.
.bbmmmmmmkmmm.
"""),
            # ears: the far one flicks
            dict(on="head", at=(16, 20), run=((18, 19), "m..\nmn.\nmnm"), grid="""
m..
mn.
mnm
"""),
            dict(on="head", at=(23, 20), only="open", run=((25, 19), "..m\n.nm\nmnm"), grid="""
..m
.nm
mnm
"""),
            dict(on="head", at=(23, 21), only="shut", grid="""
.mm
mnm
"""),
            dict(on="head", at=(15, 22), run=((17, 21), """
.bcccccccc..
bccccccccccc
bccmcccmcccc
bcmEEmmmEEmm
bcmEEmmmEEmm
bbcmmmaammmc
.bbcmmmmmcc.
"""), grid="""
.bcccccccc..
bccccccccccc
bccmcccmcccc
bcmEEmmmEEmm
bcmEEmmmEEmm
bbcmmmaammmc
.bbcmmmmmcc.
"""),
        ]),
    # Slime: swallowed somebody's key and feels fine about it.
    "slime": dict(pal="a#1a4238 b#28664f c#3f9364 d#74bd80 h#d6efc4 q#e2b646 p#9a6f2a", frames=slime),
    # Ghost: was here before the doors.
    "ghost": dict(pal="a#46506e b#6d7a9a c#9caabf d#c6d0da", frames=ghost),
}
