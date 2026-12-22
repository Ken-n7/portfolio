"""Museum visitors, first half. The layer format is in ../build_cast.py."""

CAST = {
    # Mags: a portrait that walked off its wall, still wearing the dust sheet.
    "painting": dict(
        pal="a#4a2f1c b#8a5a26 c#c08e3a d#e6c063 e#28303f f#3b4a5e h#5a3630 s#dcbf9f t#a97f6a u#8a4a42 K#1a1418 "
            "o#39425a m#5b6885 n#8491ac l#aab5c9",
        eyes=[(17, 17, 2, 1, "#a97f6a"), (20, 17, 2, 1, "#a97f6a")],
        layers=[
            # the sheet, hanging off the back corner
            dict(at=(7, 12), on="head", wave=(("top", "right"), 1, 1), run=((4, 13), """
.....mnnnnn
..mnnnnnnnn
.mnnnnnnnnn
mmnnnnnnnnn
mnnnnnmnnnn
mmmnnnmmnnn
..mmmnnmnnn
......ommmn
........oom
"""), grid="""
.....nnn
...mnnnn
..mnnnnn
..mnnmnn
..mnnmnn
.mmnnmnn
.mnnnmmn
.mnnnmmn
.mnnmomm
.mnnmomm
mmnnmomm
mnnnmomm
mnnmmoom
mnnmo.om
mmmmo..o
"""),
            dict(at=(13, 22), grid="""
..mmmmmmmmmm..
..mmmmmmmmmm..
..mmmmmmmmmm..
..mmmmmmmmmm..
..nnmnnnomnm..
.onnmnnnomnmo.
.onnmnnnomnmo.
.onnmnnnomnmo.
omnnmnnoomnmmo
ommmmmmoommmmo
"""),
            dict(on="head", at=(10, 9), grid="""
...............ccd.
.........cccccccddd
.....ccccccccccabcd
..dccccccaaaaaaeacc
.dddcaaaaeeeeeeeacc
..ccaeeeeeeeeeeeacc
..ccaeeeeeeeeeeeacc
..ccaeeeeeeeeeeacb.
..ccaeeeeeeeeeeacb.
..bceeeeeeeeeeeacb.
.bcaeeeeeeeeeeeacb.
.bcaeeeeeeeeeeeacb.
.bcaeeeeeeeeeeabcb.
.bcaeeeeeaaaaabddd.
.bcaaaaaacccccbbd..
.bcbbccccbbbbb.....
dddbbbbbb..........
.dbb...............
"""),
            # painted straight, hung crooked
            dict(on="head", at=(15, 13), grid="""
..hhhhh..
.hhhhhhh.
.hhtttthh
.htsssss.
.hKKsKKs.
..tsssss.
..tsuuss.
.fftttff.
"""),
            # a corner of the sheet still caught on the frame
            dict(on="head", at=(10, 10), grid="""
.....ll..
...llnnn.
.llllnnm.
.llnnnm..
lnnnm....
lnnm.....
nm.......
"""),
        ]),
    # Old Bert: a retired professor, some time dead.
    "mummy": dict(
        pal="a#4d3d2a b#85683f c#b79a63 d#d8c08a e#3a2a22 w#d3c8ab v#a3967a u#655a48 o#1d1a20 G#b5ee4e g#5f9a2f "
            "x#3a2c2a m#57413a n#77594b l#957462 h#86705c",
        eyes=[(22, 20, 2, 2, "#1d1a20"), (21, 21, 4, 1, "#5f9a2f")],
        layers=[
            dict(at=(13, 23), grid="""
.mmmmmmmmmmm.
.mmmmmmmmmmm.
.mmmmmmmmmmm.
.mnnwxxwlnnm.
xmnnlwxlnnnmx
xmnnnnnnnnnmx
xmnnnnnnnnnmx
xmnnnnmnnnmmx
xxmmmmxmmmmxx
"""),
            # the end that came loose
            dict(on="head", at=(6, 18), wave=("right", 1, 2), run=((6, 18), """
....wwww
.wwwwvww
wwwv..ww
.v.wwwwv
.wwwvv..
..v.....
"""), grid="""
...wwwww
..wwwvww
.wwv.wwv
.wv..wv.
.v..wwv.
w...wv..
w..wwv..
...wv...
"""),
            dict(on="head", at=(13, 17), grid="""
uuuuuuuuuuuuuu
uvvvvvvvvvvvvu
uvwwwwwvooooov
uvvwwwwooGGoov
uuvvwwwooGGoow
uvwwvvvwoooowv
uvwwwuhhwhhhwv
.uvwwhhhhhhhh.
.uuvwhhwwwwhh.
"""),
            dict(on="head", at=(9, 10), grid="""
........dd...........
......bccccc.........
....bbccccdccccc.....
...bbcccccccccccb....
..eeeeeeeeeeeeeeee...
.abbbcccccccccccccb..
bbbbbbbcccccccccccccb
aaaaaabbbbbbbbbbbbbbb
......aaaaaaaaaaaaaa.
"""),
        ]),
    # Tad: a frog. He heard there were fireflies.
    "frog": dict(
        pal="a#1b4037 b#2c6a50 c#469160 d#7cc177 p#d6d39c q#9da56c y#e9b83f o#6b4a2c j#c2c9b4 J#6fa3a0 i#28434b "
            "G#fff0a0 g#f2c234",
        feet=".bb..\naccca",
        eyes=[(13, 17, 5, 4, "#469160"), (23, 17, 5, 4, "#469160"), (13, 19, 5, 1, "#1b4037"), (23, 19, 5, 1, "#1b4037")],
        layers=[
            # his lantern, on a reed over the shoulder
            dict(at=(8, 15), grid="""
oo....
..o...
..oo..
...oo.
....o.
.....o
"""),
            dict(at=(6, 16), wave=("top", 1, 1), grid="""
..o..
..o..
.jjj.
.JJJ.
.iii.
JigiJ
JgGgJ
JigiJ
.JJJ.
"""),
            dict(at=(11, 24), grid="""
..bbbbbbbbbbbbbb...
..bbbbbbbbbbbbbb...
..bbbqppppppqbbb...
.bccbbqppppqbbcccba
.bccbbqppppqbbcccba
.bccbbqppppqbbcccba
.accbbbqqqqbbbccbaa
"""),
            dict(on="head", at=(10, 16), grid="""
...ccccb....bccccb..
..bcyyycb..bccyyycb.
..byykkyb..bcyykkyb.
..byykkybbbbcyykkyb.
..bcyyycccccccyyycb.
.abccccccddcccccccb.
aabbccccccccccccccca
aaabccccccccccccccca
abbaaaaaaaaaaaaaaaa.
..abqqppppppppppqq..
...aaqqqqqqqqqqq....
"""),
        ]),
    # Bolt: the tour guide. The tour starts now.
    "robot": dict(
        pal="z#33334a s#5a5d74 m#8a8da2 l#b9bccb i#2a1c22 N#a85a24 M#eda23c L#ffd87c "
            "p#33234f q#51387c r#7354a3 y#ddac48 g#94642c",
        eyes=[(17, 18, 1, 2, "#ffd87c"), (22, 18, 1, 2, "#ffd87c"), (17, 19, 2, 1, "#a85a24"), (21, 19, 2, 1, "#a85a24")],
        layers=[
            # he brought his own plug
            dict(on="head", at=(6, 19), wave=(("top", "right"), 1, 1), run=((7, 18), """
yymll....
..mllz.zz
yymllzzz.
..mll....
"""), grid="""
....zz
..zzz.
..z...
..zzz.
....z.
...zzz
.lllll
.mmmmm
..y.y.
..y.y.
"""),
            dict(at=(14, 23), grid="""
..qqqqqqqq..
..qqqqqqqq..
.yqqqqqqqqy.
.prrrryrrqp.
.prrrryrrqp.
.prrrryrrqp.
.prrrryrrqp.
ppqrrryrrqpp
yyyyyyyyyyyy
"""),
            dict(on="head", at=(11, 14), grid="""
..mmllllllllllmm..
.mmmmmmmmmmmmmmmm.
.smmiiiiiiiiiiimm.
.smiNMMMMMMMMNims.
ssmiMLkLLLLkLMimsz
ssmiMLkLLLLkLMimsz
zsmiMLLLLLLLLMims.
.smiMLLkLLkLLMims.
.smiNMMMkkMMMNims.
.zssssssssssssssz.
...zzzzzzzzzzzz...
"""),
            dict(on="head", at=(14, 10), grid="""
...yy.....
..rrrrrq..
.pqrrrrqp.
.yyyyyyyy.
"""),
        ]),
    # Dr. Beak: he is only here to look. Probably.
    "doctor": dict(
        pal="a#141c22 b#23333b c#38525b d#567a82 w#e2d5b4 v#b3a07d u#75644f o#2a2024 L#ffab38 l#ffe39a",
        eyes=[(17, 18, 2, 2, "#2a2024"), (22, 18, 2, 2, "#2a2024")],
        layers=[
            # coat tail
            dict(at=(9, 25), wave=("right", 1, 1), run=((6, 25), """
......bbb
.bbbccbbb
bbcccbbbb
.abbbbaaa
..aaaa...
"""), grid="""
...bb
.bbcb
.bcbb
.bcbb
.ccbb
accba
abbaa
"""),
            dict(at=(12, 23), grid="""
..bbbbbbbbbb..
..bbbbbbbbbb..
..bbbbbbbbbb..
.abcccccvccba.
.abcccccvccba.
.abcccccvccba.
.abcccccvccba.
aabccccbvcbbaa
aabbbbbbvbbbaa
"""),
            dict(on="head", at=(12, 15), grid="""
..abuvvvvvvvvv......
.aauvwwwwwwwww......
.abuvoowwwoowwv.....
.abuollowollowwwv...
.abuoLLowoLLowwwwv..
.abuvoowwwoowwwwwwv.
.abuvvwwwwwwwwwwwwwv
.aabuvvvwvuuuuvwwwwv
..abbuuvvu....uuvwwv
...aabbbbb.......uv.
"""),
            # a short cape
            dict(at=(11, 24), grid="""
.bccdcccccccbb.
.bcdccccccccbbb
.abbbccccbbbbaa
.aaaaabbbaaaa..
"""),
            dict(on="head", at=(9, 9), grid="""
.....bcccccc.......
....bbcddcccc......
....abccccccb......
....uuvvvvvvu......
..bbbbcccccccbbb...
.bbccccccccccccccb.
.aabbbbbbbbbbbbbbb.
"""),
        ]),
    # Vix: a thief, on her evening off.
    "fox": dict(
        pal="a#57271c b#94431f c#c8622a d#e79446 w#eadcc3 v#b59c86 m#231d2c n#332d3a o#4b4450 y#ffe07a "
            "r#6e4b2c q#a3773f p#c99f5c k#000000",
        eyes=[(17, 16, 2, 2, "#231d2c"), (23, 16, 2, 2, "#231d2c")],
        layers=[
            dict(at=(6, 15), wave=(("bottom", "right"), 2, 2, 3), run=((5, 20), """
...wwbbb...
.wwwwcccbb.
wwwwccccccb
wwwwwcccccc
vwwwccccccb
.vvwwccbbbb
...vbbbb...
"""), grid="""
..ww......
..www.....
.wwwww....
.wwwwv....
.vwccv....
.bccccb...
.bcccccb..
.bcccccb..
..ccccccb.
..bcccccbb
..bbcccccb
...bbccccb
"""),
            dict(at=(15, 22), grid="""
.nnnnnnnnnn.
.nnnnnnnnnn.
.nnnnnnnnnn.
.noooooonnn.
.ooooooonnn.
mooooooonnnm
mooooooonnnm
mooooooonnnm
mnnoooonnnmm
mmmmmmmmmmmm
"""),
            dict(on="head", at=(11, 10), grid="""
..bb.......b.........
.bccc.....bccb.......
.bcacb...bcaccb......
.bccaccccccaaccb.....
.abbccccdcccccccbb...
aabmmmmmmmmmmmmmmmb..
abbmmmyymmmmyymmmmcb.
aabmmmyymmmmyymmmcccb
.aabmmmmcccmmmmcccckk
.awwwbcccccccccccccck
.vwwwwwcccccwwwwwwww.
..vwwwwwwwwwwwkkkkkv.
...vvwwwwwwwwwwwwv...
.....vvvvvvvvvvv.....
"""),
            # tonight's takings
            dict(at=(23, 24), wave=("top", 1, 1), grid="""
.krrk...
..kyyk..
.krrrrk.
krqppqqr
krqpqqqr
krqqqqqr
.krrrrrk
..kkkkk.
"""),
        ]),
    # Brokk: a smith, mostly beard.
    "dwarf": dict(
        pal="a#23262f b#3f4553 c#666e80 d#969fae z#14141a s#d99a78 t#a8644f y#dba43f g#8f6426 "
            "o#514a47 m#79706a n#a69c91 l#cbc2b4 e#ee8433 r#a8431f h#5b3b28",
        eyes=[(18, 19, 2, 1, "#14141a"), (24, 19, 2, 1, "#14141a")],
        layers=[
            # hammer
            dict(at=(7, 15), grid="""
.bbbb...
bcccdb..
abbbba..
.ahaa...
...h....
...hh...
...hh...
...hhh..
....hh..
"""),
            dict(at=(12, 24), grid="""
.bbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbb.
aabbbbbbbbbbbbbaa
"""),
            dict(on="head", at=(13, 14), grid="""
.....bbbbbb.....
....bcccccccb...
..bbcccddccccb..
.gyyyyyyyyyyyyyg
.gggggggggggggg.
bbzzzzzzzzzzzzb.
.bzzzeezzzzeezb.
.bbzzzzssszzzbb.
"""),
            dict(on="head", at=(10, 21), wave=("top", 1, 2), grid="""
...mmnnnnnnnnnnnm...
.mmnnnnlllllnnnnnmm.
mmnnnnllllllllnnnnmm
mnnnnlllmlllmlllnnnm
mnnnllmnlllllnnmnnnm
omnnnlmnlllllnnmnnmo
.omnnnonnnnnnnmonmo.
..omnmomnnnnnmoonmo.
...eoo.eenmnee..eo..
...r...ree.er...r...
"""),
            dict(on="head", at=(20, 20), grid="""
.ss.
ssst
ssst
.tt.
"""),
        ]),
    # Fen: a tracker. The trail led to the gift shop.
    "ranger": dict(
        gait="walk",
        pal="a#262f1e b#43522d c#667640 d#8a9a55 l#cdc08f e#1d1a18 g#3a2a22 h#5a3f2e s#cf8d62 t#96593f "
            "p#5c3f1d q#94692a r#cf9f3f w#e6dcc4 v#a99c84 i#40291c j#6b452b m#8f633c",
        eyes=[(21, 20, 1, 1, "#cf8d62"), (25, 20, 1, 1, "#cf8d62"), (21, 21, 2, 1, "#5e3029"), (24, 21, 2, 1, "#5e3029")],
        layers=[
            # arrows
            dict(at=(6, 11), grid="""
...w.w...
...wvw.w.
ww.wvw.ww
ww..v..wv
ww..h...v
....h...h
.h.hh..h.
.jmmmmmmj
.ijjjjjjj
..ijjjjjj
..ijjjjjj
...ijjjjj
...rrrrrr
...ijjjjj
....ijjjj
"""),
            # cloak tail
            dict(at=(10, 25), wave=(("top", "right"), 1, 1), run=((8, 25), """
......bbb
.bbccccbb
bbccccbbb
.aabbbbaa
...aaaa..
"""), grid="""
....b
..bbc
..bcc
.bbcc
.bccb
abccb
aabba
"""),
            dict(at=(12, 23), grid="""
...bbbbbbbbbbb...
...bbbbbbbbbbb...
...bbbbbbbbbbb...
...abbbbbbbbbb...
..abbcccccbeccb..
..abbccccbleccb..
..abccccblgeccb..
.aabbccbblggbccb.
.bbbbbbbbbeebbbb.
"""),
            dict(on="head", at=(13, 11), grid="""
.....bbbbb......
..bbcccccccb....
..bcccccccccb...
.abcccdccccccb..
abbccdccbbllldb.
abbbccblllheellb
aabbccllehhhhelb
aabbcclghhhthhl.
aabbcclghttttgl.
.abbbcltksssksl.
.abbbcltksssksl.
.aabbbltsssssss.
..aabbltssssss..
..aabbbbbbbbbb..
"""),
            dict(on="head", at=(15, 22), grid="""
qr.........rq
qrrrrrrrrrrqq
qqrrrrrrqqqqp
pqrqqqqqrrqp.
"""),
        ]),
    # Rhea: here for the final boss. There isn't one.
    "girl": dict(
        gait="walk",
        pal="a#5a4330 b#8d6d42 c#bb9a5e d#d9bd80 f#e0a53a g#9a6526 i#251a26 h#3f2b3d j#5c4058 "
            "s#f0c39c t#bd8470 u#8c5a50 p#5d2040 q#a2386a r#d65c8c m#35293f n#4d3b58 o#63506d",
        eyes=[(18, 22, 1, 1, "#f0c39c"), (23, 22, 1, 1, "#f0c39c"), (17, 23, 2, 1, "#7d4c45"), (23, 23, 2, 1, "#7d4c45")],
        layers=[
            dict(at=(11, 25), grid="""
...nnnnnnnnnnn...
...mmmmmmmmmmm...
..mmnnnnnnnnnmm..
..mmnnnnnnnnnmm..
.mmmnnnnnnmnnnmm.
.qrrrrrrrrrrrrrq.
...mmmmmmmmmmm...
"""),
            dict(on="head", at=(13, 18), grid="""
.iiiuuuuuuuhhi.
.iiiuuuuuuuhhi.
.iihuuuuuuuuhi.
iihhttttttttth.
iihhkksssskksh.
.ihhtksssskssi.
.iihtsssssssi..
..i.tssuusss...
"""),
            dict(on="head", at=(13, 26), grid="""
qqrrrrrrrrrrqq
.ppqqqqqqppp..
"""),
            # hair over the scarf, both sides
            dict(on="head", at=(9, 19), wave=("top", 1, 2), run=((7, 19), """
.....hhh
....hhjj
...hhjjj
..ihjjjh
..ihjjhh
.ihjjhhi
.ihjjhhi
ihjhhi..
.ii.....
"""), grid="""
...hhh
..hhjj
..hjjj
.ihjjh
.ihjjh
.ihjjh
ihjjhh
ihjjhi
ihhjhi
.ihhi.
.ihi..
..i...
"""),
            dict(on="head", at=(24, 21), wave=("top", 1, 1, 3), grid="""
.hj.
.hjh
.hjh
.hjh
ihjh
ihhi
"""),
            dict(on="head", at=(8, 10), grid="""
............ff.........
...........bcc.........
.........bbcccd........
.......rrcccccccd......
.....qrrrrrcccccdd.....
.abbbcccqqqrrrrrrrdd...
abbbcccccccqqqqqrrrrd..
aabbbbccccccccccqqqqcc.
..aaabbbbcccccccccccccc
.....aaaabbbbbccccccccb
.........aaaaabbbbbbbb.
................aaaaa..
"""),
            # ribbon
            dict(on="head", at=(6, 14), wave=(("top", "right"), 1, 2, 2), run=((4, 13), """
rrrrrrrrrrr
.qqq.qqqrrr
"""), grid="""
......rrr
..rrrrq..
.rrrq....
.rrq.....
.rq......
rrq......
rq.......
.q.......
"""),
        ]),
}
