"""Museum visitors, first half. The layer format is in ../build_cast.py."""

CAST = {
    # Mags: a portrait that walked off its wall, still wearing the dust sheet.
    "painting": dict(
        pal="a#4a2f1c b#8a5a26 c#c08e3a d#e6c063 e#28303f f#3b4a5e h#5a3630 s#dcbf9f t#a97f6a u#8a4a42 K#1a1418 "
            "o#39425a m#5b6885 n#8491ac l#aab5c9",
        eyes=[(17, 15, 2, 1, "#a97f6a"), (22, 15, 2, 1, "#a97f6a")],
        layers=[
            # the sheet, hanging off the back corner
            dict(at=(5, 8), on="head", wave=(("top", "right"), 1, 1), run=((2, 9), """
.....mnnnnnn
...mmnnnnnnn
..mnnnnnnnnn
.mnnnnnnnnnn
.mmnnnnnnnnn
mmnnnnnnnnnn
mnnnnnmnnnnn
mmmnnnmmnnnn
..mmmnnmnnnn
....mmmmmnnn
......ommmnn
........oomm
"""), grid="""
.....nnnn
...mnnnnn
..mnnnnnn
..mnnnnnn
..mnnmnnn
..mnnmnnn
..mnnmnnn
.mmnnmnnn
.mnnnmmnn
.mnnnmmnn
.mnnmmmnn
.mnnmommn
.mnnmommn
mmnnmommn
mnnnmommn
mnnmmoomm
mnnmo.omm
mmmmo..om
.mmo.....
"""),
            dict(at=(11, 21), grid="""
..mmmmmmmmmmmmmmm..
..mmmmmmmmmmmmmmm..
..mmmmmmmmmmmmmmm..
..mmmmmmmmmmmmmmm..
..mnnnmnnnnnomnnm..
.ommnnmnnnnnomnnmo.
.omnnnmnnnnnomnnmo.
.omnnnmnnnnnomnnmo.
.omnnnmnnnnnomnnmo.
ommnnmmnnnnoomnnmmo
ommmmmmmmmmoommmmmo
"""),
            dict(on="head", at=(8, 5), grid="""
....................ccd.
............cccccccccddd
.....cccccccccccccccabcd
..dcccccccccaaaaaaaaeacc
.dddcaaaaaaaeeeeeeeeeacc
..dcbeeeeeeeeeeeeeeeeacc
..ccaeeeeeeeeeeeeeeeeacc
..ccaeeeeeeeeeeeeeeeeacc
..ccaeeeeeeeeeeeeeeeeacb
..ccaeeeeeeeeeeeeeeeacb.
..ccaeeeeeeeeeeeeeeeacb.
..bceeeeeeeeeeeeeeeeacb.
.bcaeeeeeeeeeeeeeeeeacb.
.bcaeeeeeeeeeeeeeeeeacb.
.bcaeeeeeeeeeeeeeeeeacb.
.bcaeeeeeeeeeeeeeeeabcb.
.bcaeeeeeeeaaaaaaaabddd.
.bcaaaaaaaaccccccccbbd..
.bcbbccccccbbbbbbbb.....
dddbbbbbbbb.............
.dbb....................
"""),
            # painted straight, hung crooked
            dict(on="head", at=(13, 9), grid="""
....hhhhhhh...
...hhhhhhhhh..
..hhhhhhhhhhh.
..hhhtttttthhh
..hhtsssssshhh
..hhtsssssssh.
..hhKKsssKKsh.
...htsssssssh.
...htssuuuss..
....ttsssst...
..ffftttttfff.
"""),
            # a corner of the sheet still caught on the frame
            dict(on="head", at=(8, 6), grid="""
.....llll...
...lllnnnn..
.llllnnnnm..
.llnnnnmm...
lllnnmm.....
lnnnm.......
lnnm........
nnm.........
nm..........
"""),
        ]),
    # Old Bert: a retired professor, some time dead.
    "mummy": dict(
        pal="a#4d3d2a b#85683f c#b79a63 d#d8c08a e#3a2a22 w#d3c8ab v#a3967a u#655a48 o#1d1a20 G#b5ee4e g#5f9a2f "
            "x#3a2c2a m#57413a n#77594b l#957462 h#86705c",
        eyes=[(24, 19, 2, 2, "#1d1a20"), (23, 20, 4, 1, "#5f9a2f")],
        layers=[
            dict(at=(12, 22), grid="""
.mmmmmmmmmmmmmm.
.mmmmmmmmmmmmmm.
.mmmmmmmmmmmmmm.
.mnnllwwwwwllnm.
.mnnnlwxxxwlnnm.
xmnnnnlwxwlnnnmx
xmnnnnnnnnnnnnmx
xmnnnnnnnnnnnnmx
xmmnnnnnmnnnnmmx
xxmmmmmmxmmmmmxx
"""),
            # the end that came loose
            dict(on="head", at=(3, 17), wave=("right", 1, 2), run=((3, 17), """
......wwww
..wwwwwvww
wwwwvv..ww
.vv..wwwwv
..wwwwvv..
...vv.....
"""), grid="""
.....wwwww
...wwwwvww
..wwwv.wwv
.wwv...wv.
.wv...wwv.
ww....wv..
w....wwv..
.....wv...
.....w....
"""),
            dict(on="head", at=(12, 16), grid="""
uuuuuuuuuuuuuuuuu
uvvvvvvvvvvvvvvvu
uvwwwwwwwwvooooov
uvvvwwwwwwooGGoov
uuuvvvwwwwooGGoow
uvwwwuvvvwwoooowv
uvwwwwwuhhhwhhhwv
.uvvwwwhhhhhhhhh.
.uuuvvwhhwwwwwhh.
..uuuuuuuuuuuuu..
"""),
            dict(on="head", at=(7, 5), grid="""
...........dd.............
........bccccccc..........
......bbccccccccccc.......
.....bbccccccddccccc......
....bbccccccdddcccccb.....
....bbccccccccccccccb.....
...abbccccccccccccccbb....
...eeeeeeeeeeeeeeeeeee....
..abbbccccccccccccccccb...
.abbbbcccccccccccccccccbb.
abbbbbbbbccccccccccccccccb
.aaaaaabbbbbbbbbbbbbbbbbbb
.......aaaaaaaaaaaaaaaaaa.
"""),
        ]),
    # Tad: a frog. He heard there were fireflies.
    "frog": dict(
        pal="a#1b4037 b#2c6a50 c#469160 d#7cc177 p#d6d39c q#9da56c y#e9b83f o#6b4a2c j#c2c9b4 J#6fa3a0 i#28434b "
            "G#fff0a0 g#f2c234",
        feet=".bb..\naccca",
        eyes=[(12, 14, 5, 4, "#469160"), (25, 14, 5, 4, "#469160"), (12, 16, 5, 1, "#1b4037"), (25, 16, 5, 1, "#1b4037")],
        layers=[
            # his lantern, on a reed over the shoulder
            dict(at=(5, 11), grid="""
oo......
.oo.....
..oo....
...oo...
....oo..
.....oo.
......oo
"""),
            dict(at=(2, 13), wave=("top", 1, 1), grid="""
...o...
...o...
.jjjjj.
.JJJJJ.
.JiiiJ.
JiigiiJ
JigGgiJ
JigGggJ
JiigiiJ
.JJJJJ.
"""),
            dict(at=(9, 22), grid="""
...bbbbbbbbbbbbbbbbb...
...bbbbbbbbbbbbbbbbb...
...bbbbbbbbbbbbbbbbb...
...bbbqpppppppppqbbb...
.abccbqpppppppppqbccba.
.bcccbbqpppppppqbbcccba
.bcccbbqpppppppqbbcccba
.bcccbbqpppppppqbbcccba
.abccbbbqqqqqqqbbbccbaa
"""),
            dict(on="head", at=(8, 12), grid="""
....bccb.........bccb...
...bccccb.......bccccb..
..bccyyycb.....bccyyycb.
..bcyykkyb.....bcyykkyb.
..bcyykkybbbbbbbcyykkyb.
..bbcyyyccccccccccyyycb.
.abbccccccddddccccccccb.
.abbbccccccccccaccaccccb
aabbbcccccccccccccccccca
aaabbcccccccccccccccccca
abbaaaaaaaaaaaaaaaaaaaa.
.abbqqppppppppppppppppq.
..abbqqpppppppppppppqq..
....aaqqqqqqqqqqqqqq....
"""),
        ]),
    # Bolt: the tour guide. The tour starts now.
    "robot": dict(
        pal="z#33334a s#5a5d74 m#8a8da2 l#b9bccb i#2a1c22 N#a85a24 M#eda23c L#ffd87c "
            "p#33234f q#51387c r#7354a3 y#ddac48 g#94642c",
        eyes=[(18, 16, 1, 2, "#ffd87c"), (24, 16, 1, 2, "#ffd87c"), (17, 17, 3, 1, "#a85a24"), (23, 17, 3, 1, "#a85a24")],
        layers=[
            # he brought his own plug
            dict(on="head", at=(3, 17), wave=(("top", "right"), 1, 1), run=((4, 15), """
..mll.....
yymll.....
..mllzz.zz
yymll.zzz.
..mll.....
"""), grid="""
....zzz
..zzz..
..z....
..zzz..
...zz..
....z..
...zzz.
.lllll.
.lllll.
.mmmmm.
..y.y..
..y.y..
"""),
            dict(at=(12, 22), grid="""
..qqqqqqqqqqqq..
..qqqqqqqqqqqq..
.yqqqqqqqqqqqqy.
yyqrrrrrrrrrqqyy
.pqrrrrryrrrrqp.
.pqrrrrryrrrrqp.
.pqrrrrryrrrrqp.
.pqrrrrryrrrrqp.
ppqqrrrryrrrqqpp
yyyyyyyyyyyyyyyy
"""),
            dict(on="head", at=(8, 11), grid="""
...mmllllllllllllllmm..
..mmmmmmmmmmmmmmmmmmmm.
..smmiiiiiiiiiiiiiiimm.
..smiNMMMMMMMMMMMMNims.
zzsmiMLLLLLLLLLLLLMims.
smsmiMLLLkLLLLLkLLMimsz
smsmiMLLLkLLLLLkLLMimsz
zzsmiMLLLLLLLLLLLLMims.
..smiMLLLLkLLLkLLLMims.
..smiNMMMMMkkkMMMMNims.
..ssmiiiiiiiiiiiiiiims.
..zssssssssssssssssssz.
....zzzzzzzzzzzzzzzz...
"""),
            dict(on="head", at=(12, 5), grid="""
.....yy.......
..qrrrrrrqq...
.qrrrrrrrrqq..
.pqqrrrrrqqp..
.yyyyyyyyyyyy.
..ggggggggggg.
"""),
        ]),
    # Dr. Beak: he is only here to look. Probably.
    "doctor": dict(
        pal="a#141c22 b#23333b c#38525b d#567a82 w#e2d5b4 v#b3a07d u#75644f o#2a2024 L#ffab38 l#ffe39a",
        eyes=[(18, 16, 2, 2, "#2a2024"), (24, 16, 2, 2, "#2a2024")],
        layers=[
            # coat tail
            dict(at=(7, 24), wave=("right", 1, 1), run=((4, 24), """
.......bbbb
....bbbccbb
.bbbccccbbb
bbccccbbbbb
.abbbbbaaaa
..aaaaa....
"""), grid="""
....bbb
...bccb
..bbccb
..bccbb
.bbccbb
.bccbbb
abccbba
aabb.aa
"""),
            dict(at=(12, 21), grid="""
..bbbbbbbbbbbb..
..bbbbbbbbbbbb..
..bbbbbbbbbbbb..
..bbbbbbbbbbbb..
.abccccccvcccba.
.abccccccvcccba.
.abccccccvcccba.
.abccccccvcccba.
.abccccccvcccba.
aabbccccbvccbbaa
aabbbbbbbvbbbbaa
"""),
            dict(on="head", at=(12, 12), grid="""
...bbbbbbbbbbbb.........
..aabuvvvvvvvvvv........
.aabuvwwwwwwwwwwv.......
.abbuvoowwwwoowwvv......
.abbuollowwollowwwwv....
.abbuoLLowwoLLowwwwwwv..
.abbuvoowwwwoowwwwwwwwv.
.abbuvvwwwwwwwwwwwwwwwwv
.aabbuvvvwwvuuuuvvwwwwwv
..abbbuuvvvu.....uuvwwwv
..aabbbbuuu.........uvwv
...aaabbbbbb.........uv.
"""),
            # a short cape
            dict(at=(10, 22), grid="""
...bcccccccccccb...
..bccddccccccccbb..
.bbcdccccccccccbbb.
.bbccccccccccccbbb.
.aabbbbccccbbbbbaa.
..aaaaaabbbaaaaa...
"""),
            dict(on="head", at=(7, 4), grid="""
.......bbccccccc........
......bbcccddcccc.......
......bbccddccccc.......
......abbcccccccb.......
......abbcccccccb.......
......uuvvvvvvvvu.......
...bbbbbcccccccccbbb....
.bbbbccccccccccccccccbb.
abbbbbbbbccccccccccccccb
.aaaabbbbbbbbbbbbbbbbbb.
"""),
        ]),
    # Vix: a thief, on her evening off.
    "fox": dict(
        pal="a#57271c b#94431f c#c8622a d#e79446 w#eadcc3 v#b59c86 m#231d2c n#332d3a o#4b4450 y#ffe07a "
            "r#6e4b2c q#a3773f p#c99f5c k#000000",
        eyes=[(16, 15, 2, 2, "#231d2c"), (24, 15, 2, 2, "#231d2c")],
        layers=[
            dict(at=(2, 14), wave=(("bottom", "right"), 2, 2, 3), run=((1, 19), """
....wwbbbb....
.wwwwwccccbb..
wwwwwcccccccbb
wwwwwwcccccccc
vwwwwcccccccbb
.vvwwwbccbbbb.
...vvbbbbb....
"""), grid="""
...www.......
..wwwww......
.wwwwwww.....
.wwwwwwv.....
.vwwcwcv.....
.bccccccb....
.bcccccccb...
.bbccccccb...
..bcccccccb..
..bbccccccbb.
...bbccccccbb
....bbbccccbb
......bbbbbbb
"""),
            dict(at=(13, 21), grid="""
.nnnnnnnnnnnnn.
.nnnnnnnnnnnnn.
.nnnnnnnnnnnnn.
.nnoooooooonnn.
.nooooooooonnn.
mnooooooooonnnm
mnooooooooonnnm
mnooooooooonnnm
mnooooooooonnnm
mnnnooooonnnnmm
mmmmmmmmmmmmmmm
"""),
            dict(on="head", at=(9, 5), grid="""
..bb.........bb..........
..bcb.......bccb.........
.bccc.......bcccb........
.bcaccb....bccaccb.......
.bcaaccbbbbbccaaccb......
.bccaaccccccccaaccb......
.bbccccccccccccccccb.....
.abbcccccddccccccccbb....
aabbccccdddcccccccccb....
aabmmmmmmmmmmmmmmmmmmb...
abbmmmmyymmmmmmyymmmmcb..
aabmmmmyymmmmmmyymmmccccb
.aabmmmmmmccccmmmmcccckkk
.awwwbbcccccccccccccccckk
.vwwwwwwcccccccwwwwwwwww.
..vwwwwwwwwwwwwwwkkkkkv..
...vvwwwwwwwwwwwwwwwv....
.....vvvvvvvvvvvvvv......
"""),
            # tonight's takings
            dict(at=(24, 23), wave=("top", 1, 1), grid="""
.krrk....
..kyyk...
.krrrrk..
krqqqqrk.
krqppqqrk
krqpqqqrk
krqqqqqrk
.krrrrrk.
..kkkkk..
"""),
        ]),
    # Brokk: a smith, mostly beard.
    "dwarf": dict(
        pal="a#23262f b#3f4553 c#666e80 d#969fae z#14141a s#d99a78 t#a8644f y#dba43f g#8f6426 "
            "o#514a47 m#79706a n#a69c91 l#cbc2b4 e#ee8433 r#a8431f h#5b3b28",
        eyes=[(17, 17, 2, 1, "#14141a"), (25, 17, 2, 1, "#14141a")],
        layers=[
            # hammer
            dict(at=(3, 11), grid="""
.bbbbbb...
bccccddb..
bcccccdb..
bcccccdb..
abbbbbba..
.aahhaa...
....hh....
....hhh...
.....hh...
.....hhh..
......hh..
"""),
            dict(at=(10, 22), grid="""
.bbbbbbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbbbbbb.
.bbbbbbbbbbbbbbbbbbb.
aabbbbbbbbbbbbbbbbbaa
"""),
            dict(on="head", at=(11, 10), grid="""
......bbbbbbbb......
....bbcccccccccb....
...bbccccdddccccb...
..bbcccccddcccccbb..
..bbccccccccccccccb.
.gyyyyyyyyyyyyyyyyyg
.gggggggggggggggggg.
bbzzzzzzzzzzzzzzzzb.
.bzzzzeezzzzzzeezzb.
.bbzzzzzzsssszzzzbb.
"""),
            dict(on="head", at=(8, 19), wave=("top", 1, 2), grid="""
...mmnnnnnnnnnnnnnnmm...
.mmnnnnnlllllllnnnnnnmm.
mmnnnnlllllllllllnnnnnmm
mnnnnllllmlllllmlllnnnnm
mnnnlllmmlllllllmmlnnnnm
mnnnllmnnlllllllnnmlnnnm
omnnnlmnnllnllllnnmnnnmo
omnnnnmnnnlnlllnnnmnnnmo
.omnnnomnnnmnnnnnmonnmo.
..omnmoomnnmnnnnmoomnmo.
...eoo..eenmmnnee..oeo..
...r....reee.eer....r...
"""),
            dict(on="head", at=(20, 18), grid="""
.sss.
sssst
sssst
.ttt.
"""),
        ]),
    # Fen: a tracker. The trail led to the gift shop.
    "ranger": dict(
        gait="walk",
        pal="a#262f1e b#43522d c#667640 d#8a9a55 l#cdc08f e#1d1a18 g#3a2a22 h#5a3f2e s#cf8d62 t#96593f "
            "p#5c3f1d q#94692a r#cf9f3f w#e6dcc4 v#a99c84 i#40291c j#6b452b m#8f633c",
        eyes=[(21, 19, 1, 1, "#cf8d62"), (27, 19, 1, 1, "#cf8d62"), (21, 20, 2, 1, "#5e3029"), (26, 20, 2, 1, "#5e3029")],
        layers=[
            # arrows
            dict(at=(2, 7), grid="""
....w.w....
....www....
....wvw.w.w
w.w.wvw.www
www..v..wvw
wvw..h..wvw
wvw..h...v.
.v...h...h.
.hh.hh..h..
..hjjjjjjj.
..jmmmmmmj.
..ijjjjjjj.
...ijjjjjj.
...ijjjjjj.
....ijjjjj.
....rrrrrr.
....ijjjjj.
.....ijjjj.
"""),
            # cloak tail
            dict(at=(7, 24), wave=(("top", "right"), 1, 1), run=((5, 24), """
......bbbb
...bbbccbb
.bbccccbbb
bbccccbbbb
.aabbbbbaa
...aaaaa..
"""), grid="""
....bb
...bcb
..bbcb
..bccb
.bbccb
.bccbb
abccbb
aabbaa
"""),
            dict(at=(9, 22), grid="""
....bbbbbbbbbbbbbbb...
....bbbbbbbbbbbbbbb...
....bbbbbbbbbbbbbbb...
....bbbbbbbbbbbbbbb...
...aabbbbbbbbbbbbbb...
..aabbbccccccblebccb..
..aabbccccccblgebccb..
..abbccccccblggebccb..
.aabbbccccbblgggebccb.
.bbbbbbbbbbbbeeebbbbb.
"""),
            dict(on="head", at=(10, 7), grid="""
.......bbbbbb........
.....bbccccccbb......
...bbccccccccccbb....
..bbcccccccccccccb...
.abbccccddcccbccccb..
.abbcccddcccbbccccdb.
abbbcccddccbbllllldb.
abbbbccccblllhhheellb
aabbbcccbllehhhhhhelb
aabbbbccbleghhhghhhl.
aabbbbccblghhghhthhl.
aaabbbccblghttttttgl.
.aabbbbcbltksssssksl.
.aabbbbcbltksssssksl.
.aaabbbbbltsssssssss.
..aaabbbbltssssssss..
...aabbbbbbbbbbbbbb..
"""),
            dict(on="head", at=(12, 21), grid="""
.qrr............rq
qqrrrrrrrrrrrrrrqq
pqqqrrrrrrrrqqqqqp
ppqrrqqqqqqqrrrqp.
.pppqqqqqqqqqppp..
"""),
        ]),
    # Rhea: here for the final boss. There isn't one.
    "girl": dict(
        gait="walk",
        pal="a#5a4330 b#8d6d42 c#bb9a5e d#d9bd80 f#e0a53a g#9a6526 i#251a26 h#3f2b3d j#5c4058 "
            "s#f0c39c t#bd8470 u#8c5a50 p#5d2040 q#a2386a r#d65c8c m#35293f n#4d3b58 o#63506d",
        eyes=[(18, 20, 1, 1, "#f0c39c"), (25, 20, 1, 1, "#f0c39c"), (17, 21, 2, 1, "#7d4c45"), (25, 21, 2, 1, "#7d4c45")],
        layers=[
            dict(at=(9, 23), grid="""
...nnnnnnnnnnnnnnn...
...nnnnnnnnnnnnnnn...
...mmmmmmmmmmmmmmm...
..mmnnnnnnnnnnmnnm...
..mmnnnnnnnnnnmnnmm..
..mmnnnnnnnnnnmnnmm..
.mmmnnnnnnnnnmmnnnmm.
.qrrrrrrrrrrrrrrrrrq.
...mmmmmmmmmmmmmmm...
"""),
            dict(on="head", at=(11, 16), grid="""
.iiiiuuuuuuuuuuhhi.
.iiiiuuuuuuuuuuhhi.
.iiihuuuuuuuuuuuhi.
iiihhtttttttttttth.
iiihhtkksssssskksh.
.iihhttksssssskssi.
.iiihttsssssssssi..
..ii.ttsssuussss...
.....ttsssssssss...
"""),
            dict(on="head", at=(11, 24), grid="""
.qrr...........rrq
qqrrrrrrrrrrrrrrqq
pqqqrrrrrrrrqqqqqp
.pppqqqqqqqqqppp..
"""),
            # hair over the scarf, both sides
            dict(on="head", at=(7, 17), wave=("top", 1, 2), run=((5, 17), """
.....hhhh
....hhjjh
...hhjjjh
..ihjjjhh
..ihjjhhi
.ihjjhhi.
.ihjjhhi.
ihjjhhi..
ihjhhi...
.ihhi....
.ii......
"""), grid="""
...hhhh
..hhjjh
..hjjjh
.ihjjhh
.ihjjhi
.ihjjhi
ihjjhhi
ihjjhi.
ihjjhi.
ihjjhi.
ihhjhi.
.ihhi..
.ihi...
..i....
"""),
            dict(on="head", at=(26, 19), wave=("top", 1, 1, 3), grid="""
.hj.
.hjh
.hjh
.hjh
ihjh
ihjh
ihhi
.hi.
"""),
            dict(on="head", at=(6, 5), grid="""
...............ff...........
...............gf...........
.............bbccd..........
...........bbccccdd.........
.........bbbcccccccd........
.......rrrccccccccccd.......
.....qrrrrrrrcccccccdd......
...bbqqqqrrrrrrrrcccdd......
.abbbccccqqqqqrrrrrrrrdd....
abbbccccccccccqqqqqqrrrrrd..
aabbbbccccccccccccccqqqqccc.
..aaabbbbbcccccccccccccccccc
.....aaaaabbbbbbbccccccccccb
..........aaaaaaabbbbbbbbbb.
....................aaaaaa..
"""),
            # ribbon
            dict(on="head", at=(3, 11), wave=(("top", "right"), 1, 2, 2), run=((1, 9), """
..rrrrrr....
rrrrrrrrrrrr
.qqqq.qqqrrr
.........qqq
"""), grid="""
.......rrr
.....rrrrq
...rrrrq..
..rrrq....
.rrrq.....
.rrq......
rrrq......
rrq.......
.rq.......
"""),
        ]),
}
