"""The lead and Ken. The layer format is in ../build_cast.py."""


def shut(left, right, y, skin, lid):
    """Closed eyes: skin over the upper pixel, a lid two pixels wide on the lower one."""
    return [(left, y, 1, 1, skin), (right, y, 1, 1, skin), (left, y + 1, 2, 1, lid), (right - 1, y + 1, 2, 1, lid)]


CAST = {
    # A shaggy young swordsman: one mop of hair, one long coat, one red scarf.
    "player": dict(
        gait="run",
        pal="a#1c2338 b#2f3b57 c#4b6086 d#6f8bb0 y#d3ab4c g#8a6427 s#ecbd94 t#b97f6c "
            "p#6e1f2b q#b5332b r#e0532f o#1a2136 m#2d3a56 n#42537a l#93a7ca w#a8957c x#54474a",
        eyes=shut(18, 24, 21, "#ecbd94", "#7d4c45"),
        layers=[
            # coat tail
            dict(at=(11, 27), wave=("right", 0, 1), run=((8, 26), """
...mmmmmm
..mmmnnmm
mmnnnnmmm
.oommmmoo
"""), grid="""
..mnm
.mmnm
.mnnm
omnnm
omm.o
"""),
            dict(at=(14, 24), grid="""
.mmmmmmmmmm...
.mmmmmmmmmm...
.mmmmmmmmmm...
.mnnnnnlonnm..
.mnnnnnlonnnm.
.mmnnnllonnnm.
ommnnnloonnnm.
ommmmmloommmmo
"""),
            dict(at=(9, 26), only="idle", wave=("top", 1, 1), grid="""
...qrr
..qrrq
.pqrrq
.pqrq.
pqrrq.
pq.r..
"""),
            dict(at=(5, 23), only="run", wave=("right", 0, 2), grid="""
..rrrrrrrr
qqqrrrrrrq
.qqqqqqqqp
......qppp
"""),
            # hair behind
            dict(on="head", at=(8, 13), wave=("right", 1, 1), run=((7, 17), """
.....bbbbb
bbbbbbbbbb
.aaabbbbbb
..aabbbbbb
aaaabbbbbb
aaaaaaaaaa
.aaaaaaaaa
"""), grid="""
..........
.....bb...
....abb...
...aabb...
....bbb...
...abbb...
...aabb...
.aaabbb...
...aaaa...
.aaaaaa...
aaaaaaa...
aaaaaaa...
.aa.aaa...
"""),
            # hilt
            dict(at=(6, 12), grid="""
.y......
yy......
ywx.....
.wxx....
..wwxx.y
..xxwwyy
...xwyyg
...yyg..
"""),
            dict(on="head", at=(16, 19), grid="""
ttttttttttt.
ttttttttttt.
tsksssssksst
tsksssssksst
tsssssssssst
tsssssssssst
"""),
            dict(on="head", at=(12, 12), grid="""
....b.bbbbbb......
...ccbcccccccbb...
..bcbcccccccccbb..
.bcbccccbccccccc..
bccbcdcccccddcbcb.
abcccdcbccccccbbb.
abbccccbccccccbbbb
aabbc.bbbb.abbcaba
.aaba..aba...abbb.
.aaba...b.....aa..
aaab....ab....aa..
.aa............a..
"""),
            # cowlick and the lock by the cheek
            dict(on="head", at=(17, 11), wave=("bottom", 1, 1), grid="""
..b
bcc
"""),
            dict(on="head", at=(26, 19), wave=("top", 1, 1), grid="""
.ab
abb
aab
.ab
...
"""),
            dict(on="head", at=(13, 23), grid="""
.qr.........rrq
pqqrrrrrrqqqqqp
pprrqqqqqrrrqp.
.ppqqqqqqqppp..
"""),
        ]),
    # Ken, who keeps the museum: messy black hair, a plain hooded coat, and the headphones.
    "ken": dict(
        gait="walk",
        pal="a#161a24 b#272d3b c#3d4659 d#596680 s#b0744c t#7e4c37 u#5e3029 "
            "n#c3c8d2 m#7f8696 g#474c5a C#56e4f2 e#1d5468 "
            "o#122028 q#1c3743 r#2b5363 R#417487",
        eyes=shut(19, 24, 19, "#b0744c", "#5e3029"),
        layers=[
            dict(at=(13, 22), grid="""
.qqqqqqqqqqq..
.qqqqqqqqqqq..
.qqqqqqqqqqq..
.oqqqqqqCqqq..
.oqrrrrrCrrr..
.qrrrrrrCrrrq.
.qrrrrrrCrrrq.
.qrrrrrrCrrrq.
oqrrrrrqCrrrqo
oqqqqqqqqqqqqo
"""),
            dict(on="head", at=(16, 17), grid="""
tttttttttt.
tttttttttt.
ttsksssskst
ttsksssskst
ttssussuss.
ttsssuusss.
tttsssssst.
.tttttttt..
"""),
            dict(on="head", at=(11, 10), grid="""
.........bb.......
....bcccbcccbbb...
...bccccccccccbb..
..bccdcccbcddcccbb
..accddccccccdccb.
abbccddccbccbcccb.
..abbcccbbbccbccb.
..abbbbbabbccbbcbb
...abbab.bbbb.bbb.
...aab....a....ab.
...aaa.........aa.
...aa..........aa.
...aa.............
"""),
            # the hood, down on the shoulders
            dict(at=(13, 22), grid="""
.r...........r.
qRR.........RRq
qrrRRRRRRRRRrqq
.qqrrrrrCrrqqo.
.oooqqqqCqqoo..
"""),
            # headphones: the band sinks into the mop at the crown, the far cup is a sliver
            dict(on="head", at=(13, 11), grid="""
.....nnna
...nnnma.
.nnmaa...
.nma.....
.ma......
"""),
            dict(on="head", at=(26, 17), grid="""
.nn.
nmng
nmng
nmmg
.mg.
"""),
            dict(on="head", at=(11, 16), grid="""
.nnnn.
nnmmnn
nmCCmn
nCeeCm
nCeeCm
nmCCmm
.mmmm.
"""),
        ]),
}
