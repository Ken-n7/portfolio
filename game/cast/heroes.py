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
        eyes=shut(18, 25, 19, "#ecbd94", "#7d4c45"),
        layers=[
            # coat tail
            dict(at=(9, 26), wave=("right", 0, 1), run=((6, 25), """
...mmmmmmm
...mmmmmmm
..mmmnnnmm
mmnnnnmmmm
.oommmmooo
"""), grid="""
...mmm
..mnnm
.mmnnm
.mnnmm
omnnmm
omm.oo
"""),
            dict(at=(12, 22), grid="""
..mmmmmmmmmmmm...
..mmmmmmmmmmmm...
..mmmmmmmmmmmm...
..mmmmmmmmmmmm...
..mmmmmmmmlomm...
.omnnnnnnnlonnm..
.omnnnnnnnlonnnm.
.ommnnnnnllonnnm.
ommmnnnnmloonnnm.
oommmmmmmloommmmo
"""),
            dict(at=(7, 25), only="idle", wave=("top", 1, 1), grid="""
...qrr
..qqrr
..qrrq
.pqrrq
.pqrq.
pqrrq.
pq.r..
"""),
            dict(at=(1, 21), only="run", wave=("right", 0, 2), grid="""
..rrrrrrrrrrr
rrrrrrrrrrrrr
qqqqrrrrrrrqq
.qqqqqqqqqqpp
........qpppp
"""),
            # hair behind
            dict(on="head", at=(6, 9), wave=("right", 1, 1), run=((3, 14), """
.......bbbbbb
.bbbbbbbbbbbb
bbbbbbbbbbbbb
..aaaabbbbbbb
....aabbbbbbb
.aaaaabbbbbbb
aaaaaaaaaaaaa
...aaaaaaaaaa
......aaaaaaa
"""), grid="""
............
.....bbb....
....abbb....
...aabbb....
...aabbb....
....bbbb....
...abbbb....
....aabb....
...aabbb....
.aaabbbb....
...aaaab....
.aaaaaaa....
aaaaaaaa....
.aaaaaaa....
aaaaaaaa....
.aa.aaaa....
"""),
            # hilt
            dict(at=(2, 8), grid="""
.yy.......
yyyx......
yywwx.....
.xwwxx....
..xxwwx...
...xwwxx.y
....xxwwyy
.....xwyyg
......yyg.
.....yyg..
"""),
            dict(on="head", at=(15, 16), grid="""
ttttttttttttt
ttttttttttttt
ttttttttttttt
ttskssssssksst
ttskssssssksst
ttssssssssssst
ttssssssssssst
ttssssssssssst
"""),
            dict(on="head", at=(10, 8), grid="""
.....bb.bbbbbbb.......
...bccbbccccccccbb....
..bccbcccccccccccbb...
.bccbccccccbcccccccb..
bbccbcccccbbccdccccb..
bccbbccdccbcccddcbccb.
abcbccddcbbccccccbbcb.
abbbccdccbbccccccbbbbb
aabbbccbbbbcccbccbabbb
aabbbcb.bbbbb.abbcabba
.aabbab..abba...abbab.
.aabba....ab.....aab..
aaabb......ab....aab..
.aab..............aa..
"""),
            # cowlick and the lock by the cheek
            dict(on="head", at=(17, 6), wave=("bottom", 1, 1), grid="""
..bb
.bcc
bccc
"""),
            dict(on="head", at=(27, 17), wave=("top", 1, 1), grid="""
.abb
abbb
aabb
.aab
..a.
"""),
            dict(on="head", at=(11, 21), grid="""
.qrr...........rrq
qqrrrrrrrrrrrrrrqq
pqqqrrrrrrrrqqqqqp
ppqrrqqqqqqqrrrqp.
.pppqqqqqqqqqppp..
"""),
        ]),
    # Ken, who keeps the museum: messy black hair, a plain hooded coat, and the headphones.
    "ken": dict(
        gait="walk",
        pal="a#161a24 b#272d3b c#3d4659 d#596680 s#b0744c t#7e4c37 u#5e3029 "
            "n#c3c8d2 m#7f8696 g#474c5a C#56e4f2 e#1d5468 "
            "o#122028 q#1c3743 r#2b5363 R#417487",
        eyes=shut(18, 25, 18, "#b0744c", "#5e3029"),
        layers=[
            dict(at=(11, 21), grid="""
..qqqqqqqqqqqqqq..
..qqqqqqqqqqqqqq..
..qqqqqqqqqqqqqq..
..qqqqqqqqqqqqqq..
..oqqqqqqqCqqqqo..
..oqrrrrrrCrrrrq..
.oqrrrrrrrCrrrrrq.
.oqrrrrrrrCrrrrrq.
.oqrrrrrrrCrrrrrq.
oqqrrrrrrqCqrrrrqo
oqqqqqqqqqqqqqqqqo
"""),
            dict(on="head", at=(15, 15), grid="""
ttttttttttttt
ttttttttttttt
ttsssssssssst
ttskssssssksst
ttskssssssksst
ttsssusssusss
ttssssuuussss
tttssssssssst
.ttttttttttt.
.ttttttttttt.
"""),
            dict(on="head", at=(9, 5), grid="""
...........bbb........
......bbb.bccb...bb...
.....bcccbcccccbbcb...
...bbcccccccccccccbb..
.bbbccccccbccccccccb..
..bbccdccccbccddccccbb
..abccddcccccbccddccb.
abbbccddcccbcccbccccb.
.aabbcccccbbccccbcccbb
..abbbcccbbbbcccbbccb.
..aabbbbbabbbbccbabcbb
...aabbab.abbbbb.abbb.
..aaabba...abbb...abb.
...aaab.....ab.....ab.
...aaaa............aa.
...aaa.............aa.
....aa................
"""),
            # the hood, down on the shoulders
            dict(at=(11, 21), grid="""
.qr..............r.
qrRR............RRq
qrRRRR........RRRrq
qqrrRRRRRRRRRRRrrqq
.oqqrrrrrrCrrrqqqo.
..oooqqqqqCqqqooo..
"""),
            # headphones: the band sinks into the mop at the crown, the far cup is a sliver
            dict(on="head", at=(11, 7), grid="""
......nnnna.
....nnnmma..
...nnmmaa...
..nnmaa.....
.nnma.......
.nma........
.nma........
"""),
            dict(on="head", at=(28, 15), grid="""
.nn.
nmng
nmng
nmng
nmmg
.mg.
"""),
            dict(on="head", at=(9, 14), grid="""
.nnnnn.
nnmmmnn
nmCCCmn
nCeeeCm
nCeeeCm
nCeeeCm
nmCCCmm
.mmmmm.
"""),
        ]),
}
