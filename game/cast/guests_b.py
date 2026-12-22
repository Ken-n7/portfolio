"""Visitors, second half. The layer format is in ../build_cast.py."""

CAST = {
    # Boney, on holiday: a big weathered skull, a loud shirt left unbuttoned, a camera on a strap.
    "skeleton": dict(
        gait="strut",
        pal="a#5a4c45 b#97866c c#cbb993 d#e6d9b4 e#1f191f "
            "t#1f7f80 u#155457 v#0f3a42 y#dcae4c x#7a3f2c g#4a4d58 h#8b8f97 i#2b2c36 j#86c6cf",
        layers=[
            # shirt tail
            dict(at=(11, 25), wave=("top", 1, 1), run=((8, 25), """
....uuu
.uuuttu
uuttttu
uttytuu
.vvvvvv
"""), grid="""
..uu
.utu
.utu
.ttu
.yyu
uttu
.vvv
"""),
            dict(at=(13, 22), grid="""
.uuuuuuuuuuuu.
.uuuuuuuuuuuu.
.uttttttaattu.
.uyyttttbbttu.
.tyytttteetyy.
.ttttttubbtyyu
.ttttttteetttu
.tttttttbbtttu
.tttttttbbtttu
.vvvvvvveevvvv
"""),
            # strap and camera
            dict(at=(14, 23), grid="""
xx........xx
..xx.....x..
...x....x...
"""),
            dict(at=(18, 26), wave=("top", 1, 1), grid="""
.hhi..
hhhhh.
hkkkh.
gkjkg.
giiii.
"""),
            dict(on="head", at=(12, 11), grid="""
.....bccccccc....
...bcccddddccc...
..bcccdddccaaccc.
..bcccdcccccaccc.
.abccccccccccaccc
.abcbeeebccbeeebc
.abbeeeeecceeeeec
..bbeeeeebceeeeeb
..abeeeebeebeeeb.
..aabbbcbeecbbb..
.....bdaddadadb..
.....bcaccacacb..
......bbbbbbbb...
"""),
        ]),
    # Prickly Pete: one fat ribbed column under a hat, arms out for the hug nobody takes.
    "cactus": dict(
        gait="strut",
        pal="a#1f3a33 b#35603f c#578446 d#7ea354 e#c9cf96 "
            "h#40281f i#6d4630 j#97683f l#bd8c55 p#54203a q#8a2f4e r#b94a63",
        layers=[
            dict(at=(7, 17), grid="""
..c...
.bdb..
bcdb..
bcdb..
bccb..
bccbbb
abcccb
.aabbb
"""),
            dict(at=(25, 20), grid="""
....c.
...bcb
...bcb
bbbbcb
bccccb
aabb..
"""),
            dict(at=(12, 22), grid="""
.bccbccbccbc..
.bccbccbccbc..
.bccbccbccbc..
.bccbccbcebc..
abecbccbccbcb.
abccbccbccbcb.
abccbccbccbcb.
abccbccbccbcb.
abbcbccbccbcb.
.aabbbbbbbbb..
"""),
            dict(on="head", at=(12, 15), grid="""
.aaaaaaaaaaaa.
.aaaaaaaaaaaa.
.abbbbbbbbbbbb
.abdckcccckccb
.abdckcccckccb
.abdccccccccdb
.abeccaaaccceb
"""),
            # bandana
            dict(at=(9, 25), wave=("right", 1, 2), grid="""
.qrrrr
qrrqqq
qqqp..
pp....
"""),
            dict(on="head", at=(12, 22), grid="""
qrrrrrrrrrrrrq
qrrrrrrrrrrrqq
pqqqrrrrrqqqpp
....pprqp.....
......qp......
"""),
            dict(on="head", at=(8, 8), grid="""
.......jjj..jj.......
......ijlljjljj......
.....hiijjjjjjji.....
.....hiiijjjjjii.....
.ij..hhhhhhhhhhh...jj
ijlj.hiiiiiiiiih..jli
.ijjjiijjjjjjjjjjjji.
...hiiiijjjjjiiihh...
.....hhhhhhhhhh......
"""),
        ]),
    # Elder Cap: a wet, drooping cap that has nearly swallowed him, and the beard under it.
    "mushroom": dict(
        gait="hop",
        pal="a#351d2e b#5d283d c#87394a d#ab5355 e#cf8468 s#d6c49c t#a58a70 g#1f1420 "
            "f#d9b893 u#9c7463 w#cbc6b4 x#9c958c y#69636a o#352c34 n#54434a m#2b2230",
        layers=[
            dict(at=(12, 23), grid="""
..ooooooooooo.
..ooooooooooo.
..onnnnnnnnno.
..onnnnnnnnno.
.onnnnnnnnnnno
.onnnnnnnnnnno
.onnnnnnnnnnno
oonnnnnnnnnnno
.ttttttttttttt
"""),
            dict(on="head", at=(14, 19), grid="""
uuuuuuuuuuu
uuuuuuuuuuu
uufkffffkff
uufkffffkff
uufffffffff
uufffffffff
"""),
            dict(on="head", at=(13, 22), wave=("top", 0, 1), grid="""
...........
.xwwx..xwwx
"""),
            dict(on="head", at=(13, 24), wave=("top", 1, 2), grid="""
.xwwwwwwwwwx.
yxwwwwwwwwwxx
yxxwwwwxwwwx.
.yxxwwwxwwx..
..yxxwwwwx...
...yxwwwwx...
....ywwxw....
.....xxxx....
"""),
            # the tip flops about
            dict(on="head", at=(10, 9), wave=("bottom", 1, 1), grid="""
.bbccc...
bbcdddc..
abbccdddc
.abbccddd
"""),
            dict(on="head", at=(7, 12), grid="""
.....abcccdddccc.......
...abbccsscddddcssc....
..aabbcsssscccccsstc...
.aabbcccttcccccccccccc.
.abbbccccccccssccccccc.
.absscccccccsstcccccssb
.absttccccccstcccccccsb
aabbggbbbbbbbbbbbbbggbb
aabbg.ggggggggggggg.gb.
.abbg...............gb.
.aabg................b.
.aab...................
..aa...................
"""),
        ]),
    # Count Merge: wrapped to the chin in midnight blue, silver hair combed flat, bored since 1897.
    "vampire": dict(
        gait="glide",
        pal="a#12162b b#1d2747 c#2c3b69 d#435894 v#34274b w#574273 "
            "g#cfa24a s#c9bcbc t#91839a u#665871 "
            "m#474c63 n#767e98 o#a4abbd p#cfd3d8",
        layers=[
            # wing tips of the cape
            dict(at=(8, 24), wave=("right", 1, 2), grid="""
.....bb
....bcc
..bbccc
.cccbbb
.ccbbbb
bcb.bbb
bb..bbb
b....ab
"""),
            dict(at=(24, 25), wave=("left", 1, 2), grid="""
bbb....
cccb...
bbccb..
bbbccb.
bbb.bc.
bb...bb
b.....b
"""),
            # collar, behind the head
            dict(at=(9, 12), grid="""
b.....................
cb....................
ccb...................
bcc..................b
bccb.................b
bccwb...............bb
.bcwww............bwcb
.bcwwwb..........bwwc.
..bcwwwwbbbbbbbbwwwcb.
...ccvvvvvvvvvvvvvcb..
"""),
            dict(at=(12, 22), grid="""
..bbbbbbbbbbb..
..bbbbbbbbbbb..
..bcccccbbcbb..
..bcddcccbccb..
.bbcdcccccccbb.
.bcdcccccccccb.
.bcdcccccccccb.
abbccccccbcccbb
abbcccccbbcccbb
aabbabbbabbbabb
"""),
            # hair behind, and a pointed ear
            dict(on="head", at=(11, 12), wave=("right", 1, 1), grid="""
...mnn
.mmnnn
mnnnnn
.mmnnn
..mmnn
.mnnnn
...mnn
....mm
"""),
            dict(on="head", at=(16, 12), grid="""
uuuuuuuuu
tttssssss
ttsssssss
ttsssssss
ttuusssuu
ttsussuus
ttskssskS
ttsssssss
uttssusst
.uttsssst
..uuttt..
""".replace("S", "s")),
            dict(on="head", at=(13, 16), grid="""
.t...
ts...
.tst.
..sut
"""),
            dict(on="head", at=(12, 9), grid="""
.....nnnnnn...
...oooppoooon.
..noopppooooon
mnnoonnoonoonn
mnnnnooonn.nnm
mmnnmmnnmn..mm
.mmmm.mm.m...m
.mmm..........
"""),
            # collar, in front
            dict(at=(12, 21), grid="""
bbcb.........bcb
.bccbb.....bbccb
.bbcccbb.bbccbb.
..bcccccggccbb..
...bbbbbgbbb....
"""),
        ]),
    # Major Tab: a tired suit, a very big helmet, and a small flag in case anything needs claiming.
    "astronaut": dict(
        gait="hop",
        pal="a#4c4f5e b#777a85 c#a5a59f d#c8c4b4 e#e2dcc6 v#171e2f w#29374f x#4a6286 y#b9d3d6 "
            "o#d18a34 p#955027 q#e9b355 i#2b2d3b",
        layers=[
            # flag on the pack
            dict(at=(5, 10), wave=("right", 1, 1), grid="""
oooooo
oooooo
eeeeee
oooooo
pppppp
"""),
            dict(at=(10, 9), grid="""
q
b
b
b
b
b
b
b
b
b
b
b
b
b
b
b
"""),
            dict(at=(9, 24), grid="""
abcba
abcba
abbba
aabaa
iiiii
"""),
            dict(at=(12, 24), grid="""
..aaaaaaaaaaa..
..abbbbbbbbba..
..abdddddcacba.
.abadioiidacba.
.abadddddcacba.
.aaaccccccacca.
.aaaccccccaaaa.
..apooooooopa..
"""),
            dict(on="head", at=(12, 11), grid="""
.....ccccccc......
....cddddddccc....
...cddeeeddddcc...
..cddeeeddddddcc..
.bcddeedaaaaaaac..
bbcdddavvvvvvvvvac
bboodavvvvvvyyvvva
booqcavvvvvvvvywva
bpoocavvvvvvvvwwva
.bbcccavvvvvwwwwac
.abbcccawwwwwwaac.
..abbcccaaaaaacc..
...abbbbcccccbb...
"""),
        ]),
    # Hazel: the hat came with the job, in one size.
    "witch": dict(
        gait="glide",
        pal="a#121f27 b#1f3c40 c#325c53 d#4c8070 g#c79a45 h#7d5a2c w#7c3048 x#a44a5b z#521f38 "
            "l#4d2d2a m#7d4c30 n#a87246 s#ecbd94 t#b97f6c u#8c5a50",
        eyes=[(19, 22, 1, 1, "#ecbd94"), (22, 22, 1, 1, "#ecbd94"), (18, 23, 2, 1, "#8c5a50"), (22, 23, 2, 1, "#8c5a50")],
        layers=[
            # hair down the back
            dict(on="head", at=(8, 20), wave=("top", 1, 1), run=((6, 20), """
....lmmmmm
.llmmmnnnm
lmmmnnnmmm
..llmmmmmm
.lmmmnmmml
llmmmmmll.
...llll...
"""), grid="""
.....lmm
....lmmm
...lmmnm
...lmmnm
..lmmnnm
..lmnnml
.lmmnnml
lmmnnml.
.lmmml..
lmmll...
.ll.....
"""),
            dict(at=(12, 22), grid="""
...bbbbbbbbbbb..
...bbbbbbbbbbb..
...bbbbbbbbbbb..
...cccccccccbb..
..bccccccccccbb.
..bcccccccccccb.
..bcccccccccccb.
..bcccccccccccb.
.bbccccccccbccbb
.xxxxxxxxxxxxxxx
"""),
            dict(on="head", at=(15, 18), grid="""
luuuuuuuull
muuuuuuuuml
mttttttttml
mttssssssnl
mttskssksnl
mmtskssksnl
lmtsssussml
lmmttsstsm.
.lm.....ll.
"""),
            # tip of the hat
            dict(on="head", at=(7, 9), wave=("right", 1, 2), grid="""
......bbbb
..bcccddcc
.bcccbbbbb
.bccb.....
bbb.......
"""),
            dict(on="head", at=(8, 8), grid="""
........bbbbb...........
.......bccddd...........
......bcccdddcb.........
.......bbccdddcb........
........abccdddc........
........abbbccccbb......
........zwwxxxxxxw......
...bbbb.zzwwwwwggwww....
.bbccccbbzzzzwwggwwbb...
bbccddccccbbbbbbbbcccb..
abcccddcccccccccccccccc.
..aaabbbbccccccccccccccb
......aaabbbbbbbcccccbba
.........aaaaaaabbbbbba.
...............aaaaaaa..
"""),
        ]),
    # Sir Flutter: a fuzzy ruff, two lamps for eyes, his wings folded round him like a cloak.
    "moth": dict(
        gait="walk",
        pal="a#5f4d4c b#948069 c#c2b18c d#e0d3ab f#211a26 g#3a2b38 i#54404a "
            "e#ef9f2c h#ffdf86 l#2b1f26 m#54343a n#7d4a40 o#4a2c34 q#d8bb84",
        layers=[
            # antennae
            dict(on="head", at=(7, 8), wave=("right", 1, 1), grid="""
..cc.......
.c.bcc.....
.b.b.b.c...
...b.b.bc..
...b.b.b.c.
.....b.b.cc
..........c
"""),
            dict(on="head", at=(22, 8), wave=("left", 1, 1), grid="""
.....ccc..
....c.b.c.
..c.b.b.b.
.cb.b.b...
c.b.b.....
c.b.b.....
c.........
"""),
            # near wing, folded back
            dict(at=(6, 22), wave=("right", 1, 1), grid="""
......nnnnn
....nnnnnnn
....nnnnnnn
...mnnnnnnn
..mmnnnnnnn
.mmnnnnnnnn
.mqmnnnnnnn
mmqqmmmmmmm
mlmmqqqqqqq
.lllmllmmll
"""),
            dict(at=(10, 22), grid="""
...nnnnnnnnnnnn..
...nnnnnnnnnnnn..
...nnnnnnlcmnnnn.
..nnnooonlcmnnnn.
..nnoeeeolcmoonnn
..nnoefeolbmeeonn
..nnoeeeolbmeeonn
..mnnooonlbmoonnmm
.mmmmmmmmlbmmmmmmm
.qqqqqqqqlbqqqqqqq
"""),
            # head
            dict(on="head", at=(12, 12), grid="""
.....ccc.......
...cccddccc....
..bccddddccc...
.bbcccffcccfcc.
bbccffffcffffcb
bbffeeefffeeefb
bbffehefffehefg
bbffeeefffeeefg
.bfgeeefffeeegg
.bbfgggffggggb.
"""),
            # ruff
            dict(on="head", at=(10, 19), grid="""
.cc.............c..
ccddcc......cccdcc.
cdddddccccccdddddcc
bccccddcccdddccccb.
abbcccccccccccccb.
aabbbb.abcc.abbbb.
..aab....b....bb..
"""),
        ]),
}
