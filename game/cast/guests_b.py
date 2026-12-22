"""Visitors, second half. The layer format is in ../build_cast.py."""

CAST = {
    # Boney, on holiday: a big weathered skull, a loud shirt left unbuttoned, a camera on a strap.
    "skeleton": dict(
        gait="strut",
        pal="a#5a4c45 b#97866c c#cbb993 d#e6d9b4 e#1f191f "
            "t#1f7f80 u#155457 v#0f3a42 y#dcae4c x#7a3f2c g#4a4d58 h#8b8f97 i#2b2c36 j#86c6cf",
        layers=[
            # shirt tail
            dict(at=(8, 25), wave=("top", 1, 1), run=((5, 25), """
....uuuuu
.uuuttttu
uuttttttu
uttyytuuu
.vvvvvvvv
"""), grid="""
...uuu
..uttu
..uttu
.uttuu
.uyytu
uttttu
.vvvvv
"""),
            dict(at=(11, 21), grid="""
..uuuuuuuuuuuuuu..
..uuuuuuuuuuuuuu..
..uuuuuuuuuuuuuu..
..utttttttaatttu..
..uyytttttbbtttu..
.utyyttttteettyyu.
.utttttttubbutyytu
.utttttttteetttttu
.uttttttttbbtttttu
.uttttttttbbtttttu
.vvvvvvvvveevvvvvv
"""),
            # strap and camera
            dict(at=(13, 22), grid="""
xx..........xx
.xx........xx.
..xx......xx..
...xx....xx...
"""),
            dict(at=(17, 26), wave=("top", 1, 1), grid="""
..hhi...
hhhhhhg.
hhkkkhg.
ggkjkgi.
.giiiii.
"""),
            dict(on="head", at=(10, 6), grid="""
......bccccccccc.....
....bccccddddcccc....
...bccccddddddcaccc..
..bbcccddddcccaacccc.
..bbcccddccccccacccc.
.abbccccccccccccacccc
.abbccccccccccccccccc
.abbcbeeeebcccbeeeebc
.abbbeeeeeeccceeeeeec
.aabbeeeeeeccceeeeeec
..abbeeeeeebcbeeeeeeb
..aabeeeeebeebbeeeeb.
...aabbbbcbeebcbbbb..
....aaabccccccccccb..
......bddaddaddaddb..
......bccaccaccaccb..
.......bbbbbbbbbbb...
"""),
        ]),
    # Prickly Pete: one fat ribbed column under a hat, arms out for the hug nobody takes.
    "cactus": dict(
        gait="strut",
        pal="a#1f3a33 b#35603f c#578446 d#7ea354 e#c9cf96 "
            "h#40281f i#6d4630 j#97683f l#bd8c55 p#54203a q#8a2f4e r#b94a63",
        layers=[
            dict(at=(5, 15), grid="""
..cc....
.bdcb...
bcdcb...
bcdcb...
bccbb...
bccbb...
bcccbbbb
abccccbb
.aabbbbb
...aaaa.
"""),
            dict(at=(27, 18), grid="""
.....cc.
....bdcb
....bdcb
....bccb
bbbbbccb
bccccccb
bbcccbb.
aaabb...
"""),
            dict(at=(11, 21), grid="""
..bccbcccbcccbc...
..bccbcccbcccbc...
..bccbcccbcccbc...
..bccbcccbcccbc...
..bccbcdcbccebc...
.abecbcdcbcccbcb..
.abccbcdcbcccbcb..
.abccbcdcbcccbcb..
.abccbcccbcccbcb..
.abbcbcccbcccbcb..
..aabbbbbbbbbbb...
"""),
            dict(on="head", at=(12, 12), grid="""
.aaaaaaaaaaaaaa.
.aaaaaaaaaaaaaa.
.aaaaaaaaaaaaaa.
.abbbbbbbbbbbbbb
.abdckcccccckccb
.abdckcccccckccb
.abdccccccccccdb
.abecccaaacccceb
.abccccccccccccb
"""),
            # bandana
            dict(at=(7, 24), wave=("right", 1, 2), grid="""
...qqqqq
.qqrrrrr
qrrrrqqq
qqqqpp..
ppp.....
"""),
            dict(on="head", at=(12, 21), grid="""
qrrrrrrrrrrrrrrq
qrrrrrrrrrrrrrqq
pqqqrrrrrrrqqqpp
..ppqqrrrqqpp...
....ppqrqpp.....
......pqp.......
"""),
            dict(on="head", at=(6, 4), grid="""
.........jjj...jjj.........
........ijlljjjlljj........
.......iijlllllllljj.......
.......hiijjjjjjjjji.......
.......hiiijjjjjjjii.......
.ijj...hhhhhhhhhhhhh....jj.
ijllji.hiiiiiiiiiiih..jjli.
.iijjjjiijjjjjjjjjjjjjjji..
..hiijjjjjjjjjjjjjjjjjii...
....hhiiiijjjjjjiiiihh.....
.......hhhhhhhhhhhh........
"""),
        ]),
    # Elder Cap: a wet, drooping cap that has nearly swallowed him, and the beard under it.
    "mushroom": dict(
        gait="hop",
        pal="a#351d2e b#5d283d c#87394a d#ab5355 e#cf8468 s#d6c49c t#a58a70 g#1f1420 "
            "f#d9b893 u#9c7463 w#cbc6b4 x#9c958c y#69636a o#352c34 n#54434a m#2b2230",
        layers=[
            dict(at=(11, 21), grid="""
..oooooooooooooo..
..oooooooooooooo..
..oooooooooooooo..
..onnnnnnnnnnnno..
..onnnnnnnnnnnno..
.oonnnnnnnnnnnnoo.
.onnnnnnnnnnnnnno.
.onnnnnnnnnnnnnno.
.onnnnnnnnnnnnnno.
oonnnnnnnnnnnnnnoo
.tttttttttttttttt.
"""),
            dict(on="head", at=(13, 17), grid="""
uuuuuuuuuuuuuu
uuuuuuuuuuuuuu
uufkfffffffkff
uufkfffffffkff
uuffffffffffff
uuffffffffffff
uuffffffffffff
"""),
            dict(on="head", at=(12, 20), wave=("top", 0, 1), grid="""
.....
.xwwx....xwwwx
"""),
            dict(on="head", at=(12, 22), wave=("top", 1, 2), grid="""
.xwwwwwwwwwwwwx.
xxwwwwwwwwwwwwwx
yxwwwwwwwwwwwwxx
yxxwwwwwwxwwwwx.
.yxwwwwwwxwwwxx.
.yxxwwwwxxwwwx..
..yxxwwwxwwwx...
...yxxwwxwwwx...
....yxwwxxwx....
.....yxx.xx.....
"""),
            # the tip flops about
            dict(on="head", at=(9, 3), wave=("bottom", 1, 1), grid="""
.bbccc....
bbcdddc...
bbccdddcc.
abbccdddcc
.abbccdddd
"""),
            dict(on="head", at=(5, 7), grid="""
......abcccdddddcccc.........
.....abbcccccddddddccc.......
....abbccssccddddddcssc......
...aabbcssssccccccccsstcc....
...abbccsssscccccccccttccc...
..aabbcccttcccccccccccccccc..
..abbbccccccccccsscccccccccb.
.aabssccccccccssstcccccccsscb
.aabsttcccccccsstcccccccccsbb
aabbbbbbcccccccccccccccbbbbbb
aaabbggbbbbbbbbbbbbbbbbgggbbb
aaabbg.ggggggggggggggggg.gbb.
.aabbg...................gbb.
.aaabg....................b..
..aab........................
...aa........................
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
            dict(at=(5, 23), wave=("right", 1, 2), grid="""
.......bbb
.....bbccc
...bbccccb
..bcccccbb
.bccccbbbb
.bccbbbbbb
bccb.bbbbb
bcb...bbbb
bb.....abb
"""),
            dict(at=(26, 24), wave=("left", 1, 2), grid="""
bbb.....
cccb....
bcccb...
bbccb...
bbbccb..
bbb.bcb.
bb...bcb
b.....bb
"""),
            # collar, behind the head
            dict(at=(6, 9), grid="""
bb..........................
bcb.........................
bccb........................
.bccb......................b
.bcccb....................bb
.bccwwb..................bcb
..bcwwwb................bccb
..bcwwwwb..............bwccb
..bccwwwwb............bwwcb.
...bcwwwwwb..........bwwwcb.
...bccwwwwwbbbbbbbbbbwwwcb..
....bccvvvvvvvvvvvvvvvvcb...
"""),
            dict(at=(11, 21), grid="""
..bbbbbbbbbbbbbb..
..bbbbbbbbbbbbbb..
..bbccccccbbccbb..
..bccddccccbbccb..
.bbccdccccccbccbb.
.bccddccccccbcccb.
.bccdcccccccbcccb.
.bccdcccccccbcccb.
abbccccccccbbcccbb
abbcccccccbbccccbb
aabbbabbbbabbbbabb
"""),
            # hair behind, and a pointed ear
            dict(on="head", at=(9, 9), wave=("right", 1, 1), grid="""
....mnnn
..mmnnnn
mmnnnnnn
..mmnnnn
...mmnnn
.mmnnnnn
...mmmnn
....mmnn
......mm
"""),
            dict(on="head", at=(16, 9), grid="""
uuuuuuuuuuu
tttssssssss
ttsssssssss
ttsssssssss
ttuusssssuu
ttsuusssuus
ttskssssskS
ttskssssskS
ttsssssssss
utsssssssss
uttsssuusst
.utttssssst
..uuttttt..
""".replace("S", "s")),
            dict(on="head", at=(12, 13), grid="""
.t....
tst...
.sst..
.tsst.
..tsut
...tut
"""),
            dict(on="head", at=(11, 4), grid="""
......nnnnnnnn...
....nnooopppoonn.
...nooopppooooon.
..nooopppooooooon
.nnooooooooooooon
mnnooonnooonooonn
mnnnnnoooonnn.nnm
mmnnnmmnnnmnn..mm
.mmmmm.mm..mn...m
.mmmm.......m....
"""),
            # collar, in front
            dict(at=(11, 20), grid="""
bbccb...........bcb
.bcccbb.......bbccb
.bbccccbbb.bbbccbb.
..bbcccccgggcccbb..
....bbbbbbgbbbb....
"""),
        ]),
    # Major Tab: a tired suit, a very big helmet, and a small flag in case anything needs claiming.
    "astronaut": dict(
        gait="hop",
        pal="a#4c4f5e b#777a85 c#a5a59f d#c8c4b4 e#e2dcc6 v#171e2f w#29374f x#4a6286 y#b9d3d6 "
            "o#d18a34 p#955027 q#e9b355 i#2b2d3b",
        layers=[
            # flag on the pack
            dict(at=(1, 4), wave=("right", 1, 1), grid="""
oooooooo
oooooooo
eeeeeeee
oooooooo
pppppppp
"""),
            dict(at=(8, 3), grid="""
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
b
b
b
b
"""),
            dict(at=(7, 21), grid="""
.aaaaa
abccba
abccba
abbbba
abbbba
abbbba
aabbaa
iiiiii
"""),
            dict(at=(11, 21), grid="""
..aaaaaaaaaaaaaa..
..aaaaaaaaaaaaaa..
..abbbbbbbbbbbba..
..abcdddddddcaba..
..abcddddddccacba.
.abacdiiiiidcacba.
.abacdioixidcacba.
.abacddddddccacba.
.aaaccccccccbacca.
.aaaccccccccbaaaa.
..apoooooooooopa..
"""),
            dict(on="head", at=(10, 5), grid="""
.......ccccccccc......
.....ccddddddddccc....
....cdddeeeedddddcc...
...cdddeeeddddddddcc..
..bcdddeedaaaaaaaaac..
..bcdddddavvvvvvvvvac.
.bbcddddavvvvvvvvvvvac
.bboocdavvvvvvvvyyvvva
.booqocavvvvvvvvvyywva
.booqocavvvvvvvvvvywva
.bpooocavvvvvvvvvvwwva
.bbppccavvvvvvvvvvwwva
..bbccccavwvvvvvwwwwac
..abbccccaawwwwwwwaac.
...abbbccccaaaaaaacc..
....aabbbbcccccccbb...
......aaaaaaaaaaa.....
"""),
        ]),
    # Hazel: the hat came with the job, in one size.
    "witch": dict(
        gait="glide",
        pal="a#121f27 b#1f3c40 c#325c53 d#4c8070 g#c79a45 h#7d5a2c w#7c3048 x#a44a5b z#521f38 "
            "l#4d2d2a m#7d4c30 n#a87246 s#ecbd94 t#b97f6c u#8c5a50",
        eyes=[(18, 22, 1, 1, "#ecbd94"), (22, 22, 1, 1, "#ecbd94"), (17, 23, 2, 1, "#8c5a50"), (22, 23, 2, 1, "#8c5a50")],
        layers=[
            # hair down the back
            dict(on="head", at=(6, 20), wave=("top", 1, 1), run=((4, 20), """
....lmmmmmm
.llmmmnnnmm
lmmmnnnmmmm
..llmmmmmmm
.lmmmnmmmll
llmmmmmll..
...llll....
"""), grid="""
.....lmmm
....lmmnm
...lmmnnm
...lmmnmm
..lmmnnmm
..lmnnmml
.lmmnnmml
lmmnnmll.
.lmmml...
lmmll....
.ll......
"""),
            dict(at=(10, 22), grid="""
...bbbbbbbbbbbbbb...
...bbbbbbbbbbbbbb...
...bbbbbbbbbbbbbb...
...bccccccccccbbb...
..bbccccccccccbcbb..
..bcccccccccccbccb..
..bcccccccccccbccb..
..bcccccccccccbccb..
.bbccccccccccbbccbb.
.xxxxxxxxxxxxxxxxxx.
"""),
            dict(on="head", at=(13, 17), grid="""
lluuuuuuuuuull
lmuuuuuuuuuull
lmuuuuuuuuuuml
lmtttttttttsml
lmttsssssssmnl
lmttsksssksmnl
lmmtsksssksmnl
.lmtsssuussmml
.lmmttssstsmm.
..lm......lml.
"""),
            # tip of the hat
            dict(on="head", at=(5, 5), wave=("right", 1, 2), grid="""
......bbbbb
...bbbcccdd
..bcccddccc
.bcccbbbbbb
.bccb......
bccb.......
bbb........
"""),
            dict(on="head", at=(6, 4), grid="""
.........bbbbb................
.......bbccdddb...............
......bccddddddb..............
......bbcccddddcb.............
.......abbccddddcb............
.........abccddddcb...........
.........abbccccdccb..........
.........abbbccccccbb.........
.........zwwxxxxxxxxw.........
.........zwwwxxxxgggwx........
...bbbb..zzwwwwwwghgwww.......
.bbcccccbbzzzzwwwgggwwbbb.....
bbccddcccccbbbbbbbbbbccccbb...
abcccdddccccccccccccccccccccb.
.abbccccccccccccccccccccccccbb
..aaabbbbbccccccccccccccccccbb
......aaaabbbbbbbbccccccccbbba
..........aaaaaaaabbbbbbbbbaa.
.................aaaaaaaaaa...
"""),
        ]),
    # Sir Flutter: a fuzzy ruff, two lamps for eyes, his wings folded round him like a cloak.
    "moth": dict(
        gait="walk",
        pal="a#5f4d4c b#948069 c#c2b18c d#e0d3ab f#211a26 g#3a2b38 i#54404a "
            "e#ef9f2c h#ffdf86 l#2b1f26 m#54343a n#7d4a40 o#4a2c34 q#d8bb84",
        layers=[
            # antennae
            dict(on="head", at=(5, 3), wave=("right", 1, 1), grid="""
..cccc.......
.c.b.bcc.....
.b.b.b.bc....
.b.b.b.b.c...
...b.b.b.bc..
.....b.b.b.c.
.......b.b.cc
............c
............c
"""),
            dict(on="head", at=(24, 3), wave=("left", 1, 1), grid="""
......cccc..
....ccb.b.c.
...cb.b.b.b.
..c.b.b.b.b.
.cb.b.b.b...
c.b.b.b.....
c.b.b.......
c...........
"""),
            # near wing, folded back
            dict(at=(4, 21), wave=("right", 1, 1), grid="""
........nnnnn
......nnnnnnn
.....nnnnnnnn
....nnnnnnnnn
...mnnnnnnnnn
..mmnnnnnnnnn
.mmnnnnnnnnnn
.mqmnnnnnnnnn
mmqqmmmmmmmmm
mlmmqqqqqqqqq
.lll.mmllmmll
"""),
            dict(at=(10, 21), grid="""
...nnnnnnnnnnnnnn...
...nnnnnnnnnnnnnn...
...nnnnnnnnlcnnnn...
...nnnnnnnmlcmnnnn..
..nnnooonnmlcmnnnn..
..nnoeeeonmlcmoonnn.
..nnoefeonmlbmeeonn.
..nnoeeeonmlbmeeonn.
..mnnooonnmlbmoonnm.
.mmmmmmmmmmlbmmmmmmm
.qqqqqqqqqqlbqqqqqqm
"""),
            # head
            dict(on="head", at=(12, 8), grid="""
.....cc.cc.......
...cccdccdccc....
..bccddcdddccc...
.bccdccccddcccc..
.bbcccfccfcccfcc.
bbccffffffcffffcb
bbcfffffffffffffb
bbffeeefffffeeefb
bbffehefffffehefg
bbffeeefffffeeefg
.bfgeeefffffeeegg
.bbfgggffffggggb.
..bbfggggggggfb..
"""),
            # ruff
            dict(on="head", at=(8, 17), grid="""
...cc...............cc..
.cccddcc........cccdccc.
bccdddddccccccccdddddcc.
bbccdddddddcdddddddccccc
.bbccccddcccccdddcccccb.
..abbcccccccccccccccbbb.
.abbbcccbbcccccbbccccbb.
..aabbbb.abbbcc.abbbb...
....aab....bbb....bb....
"""),
        ]),
}
