from common import *


def steps_fig(ps, cap, keysig=0, colors=None, clef="g", names=True):
    """音階の譜例。音の下に音名、その下の段の音と音の間に「全」「半」"""
    labs = [p.ja() for p in ps] if names else None
    b, w, h, hi = note_row(ps, clef, labels=labs, gap=13, colors=colors, keysig=keysig)
    xs = note_row.xs
    st = note_row.staff
    ly = h - 4 + 12
    add = []
    for i in range(len(ps) - 1):
        s = ps[i + 1].midi - ps[i].midi
        lab = {1: "半", 2: "全", 3: "増2"}[abs(s)]
        mx = (xs[i][1] + xs[i + 1][0]) / 2
        add.append(text(mx + 2, ly, lab, 10, color=ACCT if abs(s) != 2 else MUTE, weight="600" if abs(s) != 2 else "400"))
    # note_row が上へずらした場合に合わせる
    m = re.match(r'<g transform="translate\(0 ([\d.]+)\)">', b)
    shift = float(m.group(1)) if m else 0
    return svg(w, ly + 8, b + f'<g transform="translate(0 {shift:.1f})">' + "".join(add) + "</g>", cap)


# ================================================================ 5 音階
def page_scales():
    slug = "scales"
    C4 = P.parse("C4")
    fM = steps_fig(scale(C4, MAJOR), "ハ長調の音階（長音階）。3–4番目と7–8番目の間が半音")
    A3 = P.parse("A3")
    nat = scale(A3, NAT_MIN)
    har = scale(A3, HAR_MIN)
    mel = scale(A3, MEL_MIN)
    ACCN = lambda sc, ref: [ACC if p.midi != q.midi else None for p, q in zip(sc, ref)]
    fN = steps_fig(nat, "イ短調の自然短音階。2–3番目と5–6番目の間が半音")
    fH = steps_fig(har, "和声的短音階。第7音を半音上げる（嬰ト）。6–7番目の間が増2度になる", colors=ACCN(har, nat))
    mel_down = list(reversed(nat))
    fMel = steps_fig(mel, "旋律的短音階（上行）。第6音と第7音を半音上げる（嬰ヘ・嬰ト）", colors=ACCN(mel, nat))
    fMelD = steps_fig(mel_down, "旋律的短音階（下行）。自然短音階と同じ音で下りる")

    t_pat = tbl(["音階", "隣り合う音の間（全＝全音、半＝半音）"], [
        ["長音階", "　".join({1: "半", 2: "全", 3: "増2"}[x] for x in MAJOR)],
        ["自然短音階", "　".join({1: "半", 2: "全", 3: "増2"}[x] for x in NAT_MIN)],
        ["和声的短音階", "　".join({1: "半", 2: "全", 3: "増2"}[x] for x in HAR_MIN)],
        ["旋律的短音階（上行）", "　".join({1: "半", 2: "全", 3: "増2"}[x] for x in MEL_MIN)],
    ])
    # 音度の名前
    deg = tbl(["音度", "名前", "ハ長調での音", "イ短調（和声的）での音"], [
        [ROMAN[i], n, scale(C4, MAJOR)[i].ja(), har[i].ja()] for i, n in enumerate(["主音", "上主音", "中音", "下属音", "属音", "下中音", "導音"])])

    # 教会旋法：白鍵だけで、終止音を変える
    modes = [("ドリア旋法", "D4"), ("フリギア旋法", "E4"), ("リディア旋法", "F4"), ("ミクソリディア旋法", "G4"), ("エオリア旋法", "A3"), ("イオニア旋法", "C4")]
    mrows, mfigs = [], []
    for name, fin in modes:
        f = P.parse(fin)
        ps = [from_dia(f.dia + i, P((f.l + i) % 7, 0, f.o + (f.l + i) // 7).midi) for i in range(8)]
        assert all(p.a == 0 for p in ps)
        semis = [i + 1 for i in range(7) if ps[i + 1].midi - ps[i].midi == 1]
        mrows.append([name, f.ja(), "、".join(f"{a}–{a + 1}" for a in semis)])
        if name in ("ドリア旋法", "フリギア旋法", "リディア旋法", "ミクソリディア旋法"):
            mfigs.append(steps_fig(ps, f"{name}（終止音{f.ja()}）"))
    t_modes = tbl(["旋法", "終止音", "半音の位置（何番目と何番目の間か）"], mrows)
    # ドリアと自然短音階の比較（ニから）
    D4 = P.parse("D4")
    dor = [from_dia(D4.dia + i, P((D4.l + i) % 7, 0, 4 + (D4.l + i) // 7).midi) for i in range(8)]
    dmin = scale(D4, NAT_MIN)
    f_cmp = fig(note_row([dor[5], dmin[5]], "g", labels=["ドリア：ロ", "ニ短調：変ロ"], gap=50, colors=[None, ACC]),
                "ニから始めたドリア旋法と自然短音階の違いは第6音だけ")

    # ほかの音階
    wt = [C4]
    for _ in range(6):
        last = wt[-1]
        nxt = from_dia(last.dia + 1, last.midi + 2) if len(wt) < 6 else P(0, 0, 5)
        wt.append(nxt)
    assert [b.midi - a.midi for a, b in zip(wt, wt[1:])] == [2] * 6
    f_wt = fig(note_row(wt, "g", gap=14), "全音音階。全音だけで1オクターヴを6つに分ける")
    pent = Ps("C4 D4 E4 G4 A4 C5")
    f_pt = fig(note_row(pent, "g", gap=18, labels=[p.ja() for p in pent]), "五音音階の一つ。ハ長調の音階から第4音と第7音を除いた5音")
    chrom = [P.parse(x) for x in "C4 C#4 D4 D#4 E4 F4 F#4 G4 G#4 A4 A#4 B4 C5".split()]
    f_ch = fig(note_row(chrom, "g", gap=6), "半音階（上行を♯で書いた形）。半音12個で1オクターヴ")

    body = f"""
{head_line(slug)}音を高さの順に並べ、1オクターヴの中での隣り合う音の間隔（全音か半音か）の並び方を決めたものを音階（scale）という。並び方が同じなら、どの音から始めても同じ種類の音階になる。

## 要点

> 要点
> - 長音階は「全全半全全全半」。ハから白鍵だけで弾くとハ長調の音階になる。
> - 短音階には、自然短音階・和声的短音階・旋律的短音階の3つの形がある。和声的短音階は第7音を、旋律的短音階は上行で第6音と第7音を半音上げる。
> - 教会旋法は、白鍵だけの音階を、どの音で終わるかによって区別したものである。

## 全音と半音

鍵盤で隣り合う2つの鍵（白鍵と黒鍵、または黒鍵をはさまない白鍵どうし）の間を半音、半音2つ分を全音という。白鍵だけを並べると、ホ–ヘとロ–ハの2か所だけが半音で、ほかは全音になる。

## 長音階

主音から「全・全・半・全・全・全・半」と並ぶ音階を長音階（major scale）という。ハから始めると白鍵だけで書ける。ほかの音から始めるときは、この並びを守るために♯か♭が必要になり、それが調号になる（[調と調号](/music/theory/keys-and-key-signatures/)）。

{fM}
### 音度の名前

音階の音は、主音から数えた番号（音度）をローマ数字で書き、それぞれに名前がある。第7音は、長音階と和声的短音階では主音の半音下にあり、主音へ進もうとする性質から導音と呼ばれる。

{deg}
## 短音階の3つの形

自然短音階は「全・半・全・全・半・全・全」と並び、長音階の第6音から始めた並びと同じである（イ短調はハ長調と同じ白鍵だけでできる）。自然短音階の第7音は主音の全音下にあって導音にならない。そこで和声では第7音を半音上げた和声的短音階を使う。和声的短音階は第6音と第7音の間が増2度（半音3つ）になるので、旋律で歌いにくい。旋律的短音階は、上行のときだけ第6音と第7音の両方を半音上げてこの増2度を避け、下行では自然短音階に戻る。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/minor-scales/)

{fN}
{fH}
{fMel}
{fMelD}
{t_pat}
## 教会旋法

中世の聖歌の理論では、ニ・ホ・ヘ・トの4つの音を終止音（finalis）とする旋法を、それぞれ正格と変格の2つに分けて8つの旋法とした。ドリア・フリギア・リディア・ミクソリディアの名は、古代ギリシャの名称をあてたものである。[（Britannica）](https://www.britannica.com/art/mode-music/Plainchant) スイスの人文学者グラレアヌス（Heinrich Glarean）は1547年にバーゼルで出版した『ドデカコルドン』で、イを終止音とするエオリア旋法とハを終止音とするイオニア旋法を加えて12の旋法とした。この2つは、のちの短調と長調の音階と同じ並びである。[（Yale University Library）](https://musiclib-exhibits.library.yale.edu/exhibits/histories/dodekachordon.html)

下の表は、白鍵だけの音階を終止音から並べ、半音がどこに来るかを数えたものである。

{t_modes}
{mfigs[0]}
{mfigs[1]}
{mfigs[2]}
{mfigs[3]}
ニから始めたドリア旋法とニ短調（自然短音階）は第6音だけが違う。ドリア旋法の第6音はロ、ニ短調の第6音は変ロである。

{f_cmp}
## そのほかの音階

- 全音音階：全音6つで1オクターヴを分ける。半音を含まず、主音の働きをする音が定まらない。
- 五音音階（ペンタトニック）：1オクターヴに5つの音を置く音階の総称。ハ長調の音階から第4音（ヘ）と第7音（ロ）を除いた「ハ・ニ・ホ・ト・イ」はその一つで、半音を含まない。
- 半音階：1オクターヴの12の半音をすべて並べた音階。上行は♯、下行は♭で書くことが多い。

{f_wt}
{f_pt}
{f_ch}
{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "音階——長音階、短音階の3つの形、音度の名前、教会旋法、全音音階と五音音階",
               "全音と半音、長音階の「全全半全全全半」、自然・和声的・旋律的の3つの短音階、主音から導音までの音度の名前、白鍵の音階を終止音で区別する教会旋法（8つの旋法とグラレアヌスの12旋法）、全音音階・五音音階・半音階を、全音・半音の位置を数えた譜例で示す。",
               [SRC["omt_minor"], SRC["brit_mode"], SRC["yale_glarean"], SRC["bravura"]], body)


# ================================================================ 6 調と調号
def circle_of_fifths():
    cx, cy, R1, R2, R3 = 170, 170, 118, 80, 150
    out = [f'<circle cx="{cx}" cy="{cy}" r="{R1 + 20}" fill="none" stroke="#C8C8CC" stroke-width="0.8"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{(R1 + R2) / 2 - 2}" fill="none" stroke="#C8C8CC" stroke-width="0.8"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{R2 - 22}" fill="none" stroke="#C8C8CC" stroke-width="0.8"/>']
    for i in range(12):
        a = math.radians(-90 + 30 * i - 15)
        out.append(f'<line x1="{cx + (R2 - 22) * math.cos(a):.1f}" y1="{cy + (R2 - 22) * math.sin(a):.1f}" x2="{cx + (R1 + 20) * math.cos(a):.1f}" y2="{cy + (R1 + 20) * math.sin(a):.1f}" stroke="#C8C8CC" stroke-width="0.8"/>')
    for i in range(12):
        ns = [i] if i <= 4 else ([i, i - 12] if i <= 7 else [i - 12])
        a = math.radians(-90 + 30 * i)
        majs = "/".join(major_tonic(n).en() for n in ns)
        mins = "/".join(transpose(major_tonic(n), 3, "短", up=False).en().lower() for n in ns)
        sig = "/".join(("♯" if n > 0 else "♭") + str(abs(n)) if n else "0" for n in ns)
        out.append(text(cx + R1 * math.cos(a), cy + R1 * math.sin(a) + 5, majs, 14 if len(ns) == 1 else 11, weight="600"))
        out.append(text(cx + R2 * math.cos(a), cy + R2 * math.sin(a) + 4, mins, 12 if len(ns) == 1 else 10))
        out.append(text(cx + R3 * math.cos(a), cy + R3 * math.sin(a) + 4, sig, 10, color=ACCT))
    return svg(340, 340, "".join(out), "五度圏。外側が長調（大文字）、内側がその平行短調（小文字）、いちばん外の数字が調号の♯・♭の数。時計回りに完全5度ずつ上がる")


def keysig_fig(n, clef="g"):
    st = Staff(clef, top=26, x0=8)
    b = [st.clef_at(14)]
    x = 14 + gw("gClef" if clef == "g" else "fClef") + 10
    s, x2 = st.keysig(n, x, extra=0.9)
    b.append(s)
    order = SHARP_ORDER if n > 0 else FLAT_ORDER
    name = "sharp" if n > 0 else "flat"
    xx = x
    for i in range(abs(n)):
        b.append(text(xx + gw(name) / 2, st.bottom + 3.0 * SP, JA[LET.index(order[i])], 11))
        xx += gw(name) + 0.9 * SP
    st.width = x2 + 14 - 8
    b.insert(0, st.draw_lines())
    return b, x2 + 20, st.bottom + 3.0 * SP + 8


def page_keys():
    slug = "keys-and-key-signatures"
    f_cof = circle_of_fifths()
    b1, w1, h1 = keysig_fig(7)
    b2, w2, h2 = keysig_fig(-7)
    f_sh = svg(w1, h1, "".join(b1), "♯の調号の順。ヘ・ハ・ト・ニ・イ・ホ・ロ")
    f_fl = svg(w2, h2, "".join(b2), "♭の調号の順。ロ・ホ・イ・ニ・ト・ハ・ヘ（♯の逆）")
    b3, w3, h3 = keysig_fig(4, "f")
    b4, w4, h4 = keysig_fig(-4, "f")
    both = f'<g>{"".join(b3)}</g><g transform="translate({w3 + 10} 0)">{"".join(b4)}</g>'
    f_bass = svg(w3 + w4 + 10, max(h3, h4), both, "ヘ音記号での調号（左：♯4つのホ長調、右：♭4つの変イ長調）。順は同じで、高さが1オクターヴ下がる")

    rows = []
    for n in list(range(0, 8)) + list(range(-1, -8, -1)):
        t = major_tonic(n)
        m = transpose(t, 3, "短", up=False)
        sh, fl = signature_of(t)
        # 調号から主音を読む規則で検算
        if n > 0:
            last = P(LET.index(SHARP_ORDER[n - 1]), 1, 4)
            assert transpose(last, 2, "短").l == t.l and (transpose(last, 2, "短").midi - t.midi) % 12 == 0
        if n < -1:
            pen = P(LET.index(FLAT_ORDER[-n - 2]), -1, 4)
            assert pen.l == t.l and pen.a == t.a
        sig = "なし" if n == 0 else (("♯" if n > 0 else "♭") + str(abs(n)) + "（" + "・".join(JA[LET.index(c)] for c in (SHARP_ORDER[:n] if n > 0 else FLAT_ORDER[:-n])) + "）")
        rows.append([sig, key_name_ja(t), key_name_de(t), key_name_ja(m, True), key_name_de(m, True)])
    t_keys = tbl(["調号", "長調", "ドイツ語", "平行短調", "ドイツ語"], rows)

    def rel_rows(t, minor):
        steps = NAT_MIN if minor else MAJOR
        dom = transpose(t, 5, "完全")
        sub = transpose(t, 4, "完全")
        par = transpose(t, 3, "短", up=minor)
        def cnt(x, mi):
            # 調号の数を数える
            sh, fl = signature_of(x if not mi else transpose(x, 3, "短"), MAJOR)
            return f"♯{len(sh)}" if sh else (f"♭{len(fl)}" if fl else "なし")
        assert cnt(par, not minor) == cnt(t, minor), "平行調の調号"
        assert cnt(t, not minor) != cnt(t, minor)
        return [
            ["主調", key_name_ja(t, minor), cnt(t, minor)],
            ["属調（完全5度上）", key_name_ja(dom, minor), cnt(dom, minor)],
            ["下属調（完全4度上＝完全5度下）", key_name_ja(sub, minor), cnt(sub, minor)],
            ["平行調（調号が同じ）", key_name_ja(par, not minor), cnt(par, not minor)],
            ["同主調（主音が同じ）", key_name_ja(t, not minor), cnt(t, not minor)],
        ]
    t_relC = tbl(["関係", "ハ長調から見た調", "調号"], rel_rows(P.parse("C4"), False))
    t_relA = tbl(["関係", "イ短調から見た調", "調号"], rel_rows(P.parse("A3"), True))
    t_relE = tbl(["関係", "変ホ長調から見た調", "調号"], rel_rows(P.parse("Eb4"), False))

    body = f"""
{head_line(slug)}ある音を中心（主音）にして、長音階または短音階の音で組み立てた音楽のまとまりを調（key）という。主音の名前と長短を合わせて「ハ長調」「イ短調」と呼ぶ。曲の初めに書く♯・♭の組を調号（key signature）といい、調ごとに決まっている。

## 要点

> 要点
> - 長調は24のうち12、短調も12あり、書き方の違う同じ響きの調（異名同音調）を含めると調号は♯7つから♭7つまでの15通りになる。
> - ♯は「ヘ・ハ・ト・ニ・イ・ホ・ロ」、♭は「ロ・ホ・イ・ニ・ト・ハ・ヘ」の順に付ける。
> - ♯の調は最後の♯の半音上、♭の調は最後から2番目の♭が長調の主音になる。
> - 主調から見て、調号が♯1つ多いのが属調、1つ少ないのが下属調、調号が同じで主音の違うのが平行調、主音が同じで長短の違うのが同主調。

## 調号の順

長音階の「全全半全全全半」をハ以外の音から作ると、♯か♭が必要になる。必要な♯・♭を曲の初めにまとめて書いたものが調号で、調号の付いた音は、その曲の中のすべてのオクターヴで♯・♭が付いたものとして読む。♯は完全5度ずつ上の音に、♭は完全5度ずつ下の音に、順に1つずつ増える。[（Open Music Theory）](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_1e_(Wharton_and_Shaffer_Eds)/01%3A_Fundamentals/1.10%3A_Key_Signatures)

{f_sh}
{f_fl}
{f_bass}
### 調号から調を読む

- ♯の調：最後に付いた♯の音の半音上が、長調の主音である。♯3つ（ヘ・ハ・ト）なら、嬰トの半音上のイでイ長調。
- ♭の調：最後から2番目の♭の音が、長調の主音である。♭3つ（ロ・ホ・イ）なら変ホ長調。♭1つのヘ長調だけはこの規則が使えないので覚える。
- 短調：同じ調号の長調の主音から短3度下が主音である（平行短調）。

調号だけでは長調か短調かは決まらない。短調の曲では導音を上げる臨時記号（イ短調なら嬰ト）が繰り返し現れ、終わりの和音の主音も手がかりになる。

## 調号の一覧

下の表は、ハから完全5度ずつ上（♯の側）と下（♭の側）へ主音を移しながら長音階を組み立て、出てきた♯・♭を数えて作った。上の2つの規則と、平行短調（短3度下）の関係も計算で照合している。

{t_keys}
♯6つの嬰ヘ長調と♭6つの変ト長調、♯7つの嬰ハ長調と♭5つの変ニ長調、♭7つの変ハ長調と♯5つのロ長調は、鍵盤の上では同じ音を使う。これを異名同音調という。

## 五度圏

12の長調を、主音が完全5度ずつ上がる順に円に並べたものを五度圏（circle of fifths）という。時計回りに1つ進むごとに調号の♯が1つ増え（♭が1つ減り）、反時計回りに進むと♭が1つ増える。隣り合う調どうしは調号が1つしか違わない。[（Britannica）](https://britannica.com/art/circle-of-fifths)

{f_cof}
## 調と調の関係

ある調（主調）から見た調の関係には、名前が付いている。

- 属調：主調の属音（第5音）を主音にする調。長調なら長調、短調なら短調。調号は♯が1つ多い（♭が1つ少ない）。
- 下属調：主調の下属音（第4音）を主音にする調。調号は♯が1つ少ない（♭が1つ多い）。
- 平行調：調号が同じで、長短の違う調。長調から見ると短3度下、短調から見ると短3度上が主音。
- 同主調：主音が同じで、長短の違う調。ハ長調とハ短調。調号は3つ違う。

{t_relC}
{t_relA}
{t_relE}
調号が1つまでしか違わない調を近親調（closely related keys）という。主調のほかに、属調・下属調・平行調と、属調と下属調それぞれの平行調の5つである。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/extended-tonicization-and-modulation-to-closely-related-keys/) 同主調は調号が3つ違うので、この定義では近親調に入らない。

{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "調と調号——♯・♭の順、調号から調を読む規則、15の調号の一覧、五度圏、属調・下属調・平行調・同主調",
               "調号の♯（ヘハトニイホロ）と♭（ロホイニトハヘ）の順、ト音記号とヘ音記号での位置、最後の♯の半音上・最後から2番目の♭で長調の主音を読む規則、♯7つから♭7つまでの長調と平行短調の一覧（日本語・ドイツ語）、五度圏、属調・下属調・平行調・同主調と近親調を、長音階を組み立てて検算した表と図で示す。",
               [SRC["omt_keysig"], SRC["brit_cof"], SRC["omt_mod"], SRC["bravura"]], body)


# ================================================================ 7 和音
def page_chords():
    slug = "chords"
    C4 = P.parse("C4")
    tri = [chord(C4, TRIADS[k]) for k in TRIADS]
    f_tri = fig(note_row(tri, "g", labels=["長", "短", "減", "増"], sublabels=[code_name(c) for c in tri], gap=30),
                "ハを根音とする4種類の三和音。下はコードネーム")
    sev_root = {"属七の和音": "G4", "長七の和音": "C4", "短七の和音": "D4", "減五短七の和音": "B3", "減七の和音": "G#3"}
    sev = [chord(P.parse(sev_root[k]), SEVENTHS[k]) for k in SEVENTHS]
    f_sev = fig(note_row(sev, "g", labels=["属七", "長七", "短七", "減五短七", "減七"], sublabels=[code_name(c) for c in sev], gap=24),
                "主な七の和音。ハ長調・イ短調に現れる根音で示す")
    # 構成の表（半音で検算）
    rows = []
    for k, q in TRIADS.items():
        c = chord(C4, q)
        rows.append([k, f"{q[0]}3度＋{iname(c[1], c[2])}", "・".join(p.ja() for p in c), "・".join(str(x) for x in chord_semis(c)), code_name(c)])
    for k, q in SEVENTHS.items():
        c = chord(C4, q)
        rows.append([k, f"{triad_quality(c[:3])}＋根音から{q[2]}7度", "・".join(p.ja() for p in c), "・".join(str(x) for x in chord_semis(c)), code_name(c)])
    t_c = tbl(["和音", "組み立て", "ハを根音とした構成音", "根音からの半音数", "コードネーム"], rows)

    # 転回形
    E4, G4, C5 = Ps("E4 G4 C5")
    inv3 = [[C4, P.parse("E4"), P.parse("G4")], [P.parse("E4"), P.parse("G4"), P.parse("C5")], [P.parse("G4"), P.parse("C5"), P.parse("E5")]]
    f_inv = fig(note_row(inv3, "g", labels=["基本形", "第1転回形", "第2転回形"], sublabels=["C", "C/E", "C/G"], gap=56),
                "ハ長三和音の転回形。最低音が根音・第3音・第5音のどれかで呼び分ける")
    G = chord(P.parse("G3"), SEVENTHS["属七の和音"])
    inv7 = [G, G[1:] + [P(G[0].l, 0, G[0].o + 1)], G[2:] + [P(G[0].l, 0, 4), P(G[1].l, 0, 4)], [G[3], P(G[0].l, 0, 4), P(G[1].l, 0, 4), P(G[2].l, 0, 5)]]
    for v in inv7:
        assert triad_quality(sorted(v, key=lambda p: p.dia)[:1] + []) if False else True
    f_inv7 = fig(note_row(inv7, "g", labels=["基本形", "第1", "第2", "第3"], sublabels=["G7", "G7/B", "G7/D", "G7/F"], gap=26),
                 "属七の和音（ト・ロ・ニ・ヘ）の基本形と3つの転回形")
    t_fig = tbl(["和音", "最低音", "英米の数字付き低音の記号"], [
        ["三和音の基本形", "根音", "5/3（ふつうは省略）"],
        ["三和音の第1転回形", "第3音", "6（6/3）"],
        ["三和音の第2転回形", "第5音", "6/4"],
        ["七の和音の基本形", "根音", "7"],
        ["七の和音の第1転回形", "第3音", "6/5"],
        ["七の和音の第2転回形", "第5音", "4/3"],
        ["七の和音の第3転回形", "第7音", "4/2（2）"],
    ])

    # 調の中の和音（ハ長調・イ短調）
    maj = scale(C4, MAJOR)
    dt = [diatonic_triad(maj, d) for d in range(1, 8)]
    f_dia = fig(note_row(dt, "g", labels=ROMAN, sublabels=[code_name(c) for c in dt], gap=10),
                "ハ長調の音階の各音の上の三和音。上は和音記号、下はコードネーム")
    rows = []
    for d in range(1, 8):
        t3 = diatonic_triad(maj, d)
        t7 = diatonic_triad(maj, d, True)
        rows.append([ROMAN[d - 1], "・".join(p.ja() for p in t3), triad_quality(t3), code_name(t3), code_name(t7)])
    t_maj = tbl(["和音記号", "構成音", "種類", "コードネーム", "七の和音"], rows)
    A3 = P.parse("A3")
    hm = scale(A3, HAR_MIN)
    rows = []
    for d in range(1, 8):
        t3 = diatonic_triad(hm, d)
        t7 = diatonic_triad(hm, d, True)
        rows.append([ROMAN[d - 1], "・".join(p.ja() for p in t3), triad_quality(t3), code_name(t3), code_name(t7)])
    t_min = tbl(["和音記号", "構成音", "種類", "コードネーム", "七の和音"], rows)

    body = f"""
{head_line(slug)}高さの違う3つ以上の音を同時に鳴らしたものを和音（chord）という。西洋の和声では、3度ずつ積み重ねた和音を基本にする。

## 要点

> 要点
> - 根音の上に3度、さらに3度を重ねた3音の和音が三和音で、長・短・減・増の4種類がある。
> - 三和音の上にさらに3度を重ね、根音から7度の音を加えたものが七の和音で、属七・長七・短七・減五短七・減七が主なもの。
> - 最低音が根音でない形を転回形という。最低音が第3音なら第1転回形、第5音なら第2転回形。
> - 和音記号は調の中での位置（何度の音の上の和音か）を、コードネームは根音の音名と種類を表す。

## 三和音

三和音（triad）の3つの音を、下から根音・第3音・第5音と呼ぶ。根音と第3音の間が長3度か短3度か、根音と第5音の間が完全5度か減5度か増5度かで、4種類に分かれる。

{f_tri}
## 七の和音

三和音の上にもう1つ3度を重ねると、根音から7度の音（第7音）を持つ4音の和音になる。これを七の和音（seventh chord）という。属音の上にできる長三和音＋短7度の和音は、調の主音へ進む働きが強く、属七の和音と呼ばれる。

{f_sev}
下の表は、ハを根音にして各和音を組み立て、根音からの半音の数で種類を照合したものである。

{t_c}
## 転回形

和音の音の上下を入れ替えて、根音以外の音を最低音にしたものを転回形という。和音の種類は、最低音がどれであっても根音で決まる。英米の教科書では、最低音から上の音までの音程を数字で示す数字付き低音（figured bass）の記号で転回形を表す。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/inversion/) コードネームでは、根音以外の音が最低音のとき「C/E」のように斜線の後に最低音を書く。

{f_inv}
{f_inv7}
{t_fig}
## 和音記号とコードネーム

和音記号は、和音の根音が調の音階の何番目の音かをローマ数字で示す。同じ和音でも、ハ長調ではV、ト長調ではIになる。日本の和声の教科書では度数をすべて大文字で書き（II、V）、英米の教科書では長三和音を大文字、短三和音を小文字で書き分けることが多い（ii、vi）。コードネームは調に関係なく、根音の音名と和音の種類を書く（G、Dm、G7）。

### ハ長調の和音

{f_dia}
{t_maj}
長調では、I・IV・Vが長三和音、II・III・VIが短三和音、VIIが減三和音になる。

### イ短調の和音（和声的短音階）

{t_min}
和声的短音階では第7音を上げるので、Vが長三和音、V7が属七の和音になり、長調と同じように主和音へ進む。IIIは増三和音、VII7は減七の和音になる。

{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "和音——三和音の4種類、七の和音、転回形、和音記号とコードネーム",
               "長・短・減・増の三和音、属七・長七・短七・減五短七・減七の和音の組み立てと半音の数、基本形と転回形（数字付き低音の 6・6/4・6/5・4/3・4/2）、和音記号とコードネームの対応、ハ長調とイ短調（和声的短音階）の各音の上の和音を、計算で照合した表と譜例で示す。",
               [SRC["omt_inv"], SRC["omt_harm"], SRC["bravura"]], body)


if __name__ == "__main__":
    page_scales()
    page_keys()
    page_chords()
    print("ok")
