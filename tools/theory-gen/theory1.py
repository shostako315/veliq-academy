from common import *

SRC["ebsco_guido"] = "EBSCO Research Starters「Guido d’Arezzo」 https://www.ebsco.com/research-starters/biography/guido-darezzo/ 閲覧日 2026-11-03"
SRC["omt_aspn"] = "Open Music Theory「American Standard Pitch Notation (ASPN)」 https://viva.pressbooks.pub/openmusictheory/chapter/aspn/ " + VIEW


# ================================================================ 1 音名と階名
def page_note_names():
    slug = "note-names"
    # 鍵盤：日本・英・独の音名
    x0, y0, ww = 10, 30, 26
    kb, end, wh = keyboard(x0, y0, "C4", 8, ww=ww, wh=96)
    lab = []
    for w in wh:
        cx = x0 + wh.index(w) * ww + ww / 2
        lab.append(text(cx, y0 + 96 + 16, w.ja(), 12))
        lab.append(text(cx, y0 + 96 + 32, w.en(), 11, color=MUTE))
        lab.append(text(cx, y0 + 96 + 47, w.de(), 11, color=MUTE))
    for i, w in enumerate(wh[:-1]):
        if w.l in (0, 1, 3, 4, 5):
            bx = x0 + (i + 1) * ww
            up = P(w.l, 1, w.o)
            lab.append(text(bx, y0 - 16, up.de(), 9, color=MUTE))
            lab.append(text(bx, y0 - 5, up.en(), 9, color=MUTE))
    f1 = svg(end + 10, y0 + 96 + 56, kb + "".join(lab), "鍵盤と音名。白鍵の下は上から日本・英・独、黒鍵の上は独・英（嬰の名で示す）")

    # 12の音の対応表（♯系と♭系）
    rows = []
    for s in ["C4", "C#4", "Db4", "D4", "D#4", "Eb4", "E4", "F4", "F#4", "Gb4", "G4", "G#4", "Ab4", "A4", "A#4", "Bb4", "B4"]:
        p = P.parse(s)
        rows.append([p.ja(), p.en(), p.de(), p.it()])
    t1 = tbl(["日本", "英語", "ドイツ語", "イタリア語"], rows)
    # ドイツ語の例外の表（計算で出す）
    ex = []
    for s in ["Eb4", "Ab4", "Bb4", "B4", "Ebb4", "Abb4", "Bbb4", "Fb4", "Cb4", "E#4", "B#4", "F##4"]:
        p = P.parse(s)
        ex.append([p.ja(), p.en(), p.de()])
    t2 = tbl(["日本", "英語", "ドイツ語"], ex)

    # 移動ドと固定ド：ト長調の音階
    g = scale(P.parse("G4"), MAJOR)
    fixed = [IT[p.l] + ("♯" if p.a == 1 else "") for p in g]
    mov = ["ド", "レ", "ミ", "ファ", "ソ", "ラ", "シ", "ド"]
    r = note_row(g, "g", kind="whole", labels=mov, sublabels=fixed, gap=12, keysig=1)
    f2 = fig(r, "ト長調の音階。上の段が移動ド（主音をドと読む）、下の段が固定ド（ハをドと読む）")

    # 中央ハとオクターヴの番号
    r = note_row(Ps("C3 C4 C5 A4"), "g", labels=["C3", "C4", "C5", "A4"], gap=30)
    # ト音記号で C3 は加線が多いので、ヘ音記号とあわせて示す
    st_b = note_row(Ps("C2 C3 C4"), "f", labels=["C2", "C3", "C4"], gap=30)
    f3 = fig(note_row(Ps("C4 C5 C6"), "g", labels=["C4（中央ハ）", "C5", "C6"], gap=40), "ト音記号の上のオクターヴ。中央ハは C4")
    f4 = fig(st_b, "ヘ音記号の下のオクターヴ。C4 は加線1本で上に出る")

    body = f"""
{head_line(slug)}音の高さそのものに付けた名前を音名、調の中での位置（何番目の音か）に付けた名前を階名という。音名は調が変わっても変わらず、階名は調が変わると付け替える。

## 要点

> 要点
> - 音名は絶対的な高さの名前。日本語はハ・ニ・ホ・ヘ・ト・イ・ロ、英語はC・D・E・F・G・A・B、ドイツ語はC・D・E・F・G・A・H を使う。
> - ♯の付いた音は日本語で「嬰」、♭は「変」を頭に付ける。ドイツ語は語尾に -is（♯）と -es（♭）を付ける。
> - 階名ドレミは、調の主音をドとする読み方（移動ド）と、ハを常にドとする読み方（固定ド）がある。

## 幹音と派生音

♯・♭の付かない7つの音を幹音（かんおん）、幹音に♯・♭・𝄪（ダブルシャープ）・𝄫（ダブルフラット）を付けて半音ずつ上げ下げした音を派生音という。鍵盤では、白鍵が幹音にあたり、黒鍵は隣り合う2つの幹音の派生音として、2つの名前を持つ（例：嬰ハ＝変ニ）。同じ鍵を指す異なる名前どうしを異名同音（enharmonic）という。

{f1}

## 各国語の音名の対応

日本では調名を「ハ長調」「イ短調」のように日本語の音名で呼ぶ。ドイツ語では調名に音名をそのまま使い、長調を Dur、短調を Moll で表す（C-Dur、a-Moll）。イタリアとフランスでは、ut（do）・re・mi などの階名の音節を音名として用いる。[（コトバンク）](https://kotobank.jp/word/%E9%9F%B3%E5%90%8D-42039)

{t1}
### ドイツ語の例外

ドイツ語では英語の B（ロ）を H と書き、B の一文字は変ロ（英語の B♭）を指す。[（コトバンク）](https://kotobank.jp/word/%E9%9F%B3%E5%90%8D-42039) 変化の語尾 -es は、母音で始まる E と A では「Es」「As」と縮める。変ロだけは「Hes」ではなく B と呼ぶ。下の表は、規則から機械的に組み立てた名前を例外とあわせて示す。

{t2}
## 階名——ドレミ

ドレミの音節のもとは、11世紀のグイード・ダレッツォ（Guido d'Arezzo）が歌の教育に用いた ut・re・mi・fa・sol・la で、洗礼者ヨハネの讃歌《ウト・クエアント・ラクシス》（Ut queant laxis）の各行の最初の音節から取られた。[（EBSCO）](https://www.ebsco.com/research-starters/biography/guido-darezzo/) 日本の学校教育ではイタリア式の音節をカタカナで書き、ド・レ・ミ・ファ・ソ・ラ・シと読む。

### 移動ドと固定ド

- 移動ド：調の主音をドと読む。ト長調ならトがド、ヘ長調ならヘがドになる。音階の中の位置（主音から何番目か）と音節が一致するので、旋律の機能や音程の関係を読むのに使う。
- 固定ド：調にかかわらず、ハをド、ニをレと読む。音節は音名と同じ働きをする。

短調では、移動ドで主音をラと読む方式（ラ・ベースの短調）と、主音をドと読む方式（ド・ベースの短調）がある。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/minor-scales/)

{f2}
## オクターヴの区別

同じ名前の音が何オクターヴ目にあるかを示すとき、英語圏ではピアノの中央のハを C4 とし、ハから上のロまでを同じ番号でくくる表記（American Standard Pitch Notation、ASPN）が使われる。C4 の1つ下のロは B3、C4 のオクターヴ上は C5 である。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/aspn/)

{f3}
{f4}
{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "音名と階名——ハニホヘトイロ、CDEFGAB、ドイツ語の H と B、移動ドと固定ド",
               "音の高さの名前（音名）と、調の中での位置の名前（階名）を区別し、日本・英・独・伊の音名の対応、ドイツ語の H・B・Es・As の例外、異名同音、ドレミの由来と移動ド・固定ド、C4 を中央ハとするオクターヴの番号を、鍵盤図と譜例で示す。",
               [SRC["kotobank_onmei"], SRC["ebsco_guido"], SRC["omt_minor"], SRC["omt_aspn"], SRC["bravura"]], body)


# ================================================================ 2 五線と音部記号
def page_staff():
    slug = "staff-and-clefs"
    # 五線の線と間の番号
    st = Staff("g", top=20, x0=40, width=150, lines=True)
    b = [st.draw_lines()]
    for i in range(5):
        y = st.bottom - i * SP
        b.append(text(30, y + 4, str(i + 1), 11, anchor="end"))
    for i in range(4):
        y = st.bottom - i * SP - SP / 2
        b.append(text(200, y + 4, str(i + 1), 10, anchor="start", color=MUTE))
    b.append(text(30, st.top - 8, "線", 10, anchor="end"))
    b.append(text(200, st.top - 8, "間", 10, anchor="start", color=MUTE))
    f0 = svg(225, st.bottom + 14, "".join(b), "五線。線は下から第1線〜第5線、線と線の間は下から第1間〜第4間と数える")

    # 4つの音部記号とその基準の音
    figs = []
    for clef, p, lab, cap in [("g", "G4", "G4（ト）", "ト音記号。渦の中心が第2線で、その線がト（G4）になる"),
                              ("f", "F3", "F3（ヘ）", "ヘ音記号。2つの点にはさまれた第4線がヘ（F3）になる"),
                              ("alto", "C4", "C4（ハ）", "アルト記号（ハ音記号）。記号の中央が第3線で、その線が中央ハになる"),
                              ("tenor", "C4", "C4（ハ）", "テノール記号（ハ音記号）。第4線が中央ハになる")]:
        r = note_row([P.parse(p)], clef, labels=[lab], colors=[ACC], gap=20, first=34)
        figs.append(fig(r, cap))

    # 同じ中央ハを4つの音部記号で
    parts, x = [], 0
    rows = []
    for clef in ["g", "alto", "tenor", "f"]:
        r = note_row([P.parse("C4")], clef, labels=["C4"], gap=20, first=30)
        rows.append(r)
    # 横に並べる
    body = ""
    ox = 0
    wmax = max(r[1] for r in rows)
    hmax = max(r[2] for r in rows)
    for k, r in enumerate(rows):
        body += f'<g transform="translate({(k % 2) * (wmax + 10)} {(k // 2) * hmax})">{r[0]}</g>'
    ox = 2 * wmax + 10
    f_same = svg(ox, 2 * hmax, body, "同じ中央ハ（C4）を、左からト音記号・アルト記号・テノール記号・ヘ音記号で書いたもの")

    # 加線
    r = note_row(Ps("A3 G3 F3 C4 A5 B5 C6 E6"), "g", labels=["A3", "G3", "F3", "C4", "A5", "B5", "C6", "E6"], gap=14)
    f_led = fig(r, "加線。五線の上下にはみ出す音は、短い線を足して書く")

    # 大譜表
    lo = [[P.parse("C3")], [P.parse("E3")], [P.parse("G3")], [P.parse("C4")]]
    up = [[P.parse("C4")], [P.parse("E4")], [P.parse("G4")], [P.parse("C5")]]
    g_ = grand([(l, u) for l, u in zip(lo, up)], labels=["", "", "", ""], gap=34)
    f_grand = svg(g_[1], g_[2], g_[0], "大譜表。ト音記号の段とヘ音記号の段を括って1組にする。中央ハは上の段では下第1加線、下の段では上第1加線に書く")

    use = tbl(["音部記号", "基準の線", "主に使う楽器・声部"], [
        ["ト音記号（高音部記号）", "第2線＝ト（G4）", "ヴァイオリン、フルート、オーボエ、クラリネット、トランペット、ソプラノ、ピアノの右手"],
        ["ヘ音記号（低音部記号）", "第4線＝ヘ（F3）", "チェロ、コントラバス、ファゴット、トロンボーン、テューバ、ティンパニ、ピアノの左手"],
        ["アルト記号（ハ音記号）", "第3線＝ハ（C4）", "ヴィオラ"],
        ["テノール記号（ハ音記号）", "第4線＝ハ（C4）", "チェロ・ファゴット・テナー・トロンボーンの高い音域"],
    ])

    body = f"""
{head_line(slug)}西洋音楽の楽譜は、5本の平行線（五線）の上下の位置で音の高さを、音符の形で長さを表す。五線だけでは高さが決まらず、行頭の音部記号（clef）がどの線を何の音にするかを決める。

## 要点

> 要点
> - 五線の線と間は下から数える。線は第1線〜第5線、間は第1間〜第4間。
> - 音部記号は「この線がこの音」という目印で、ト音記号は第2線をト、ヘ音記号は第4線をヘ、ハ音記号は記号の中央の線をハ（中央ハ）にする。
> - ハ音記号は動かして使い、第3線に置けばアルト記号、第4線に置けばテノール記号になる。

## 五線の線と間

{f0}
五線に収まらない音は、五線の上下に短い線（加線、ledger line）を足して書く。加線は五線と同じ間隔で、必要な本数だけ重ねる。

{f_led}
## 3種類の音部記号

音部記号は、もとはその線の音の文字（G・F・C）を図案化したものである。どの記号も、記号が示す1本の線から上下に線と間を数えて音を読む。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/clefs/)

### ト音記号

{figs[0]}
### ヘ音記号

{figs[1]}
### ハ音記号——アルト記号とテノール記号

ハ音記号は、記号の中央の切れ目が指す線を中央ハにする。第3線に置くアルト記号はヴィオラの楽譜に、第4線に置くテノール記号はチェロ・ファゴット・テナー・トロンボーンが高い音域を弾くときに使う。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/clefs/)

{figs[2]}
{figs[3]}
{use}
## 同じ音を4つの記号で読む

同じ高さの音でも、音部記号が変わると五線の上の位置が変わる。中央ハは、ト音記号では下第1加線、アルト記号では第3線、テノール記号では第4線、ヘ音記号では上第1加線に書く。

{f_same}
## 大譜表

ピアノやハープ、オルガンの楽譜では、ト音記号の段とヘ音記号の段を左端の括弧で1組にして使う。これを大譜表（grand staff）という。2つの段のあいだに中央ハがくる。

{f_grand}
{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "五線と音部記号——線と間の数え方、ト音・ヘ音・ハ音記号、加線、大譜表",
               "五線の線と間の数え方、加線、ト音記号（第2線＝G4）・ヘ音記号（第4線＝F3）・ハ音記号（アルト記号は第3線、テノール記号は第4線が中央ハ）の読み方、同じ中央ハを4つの音部記号で書いたときの位置、大譜表を、譜例で示す。",
               [SRC["omt_clef"], SRC["bravura"]], body)


# ================================================================ 3 音価と拍子
def page_values():
    slug = "note-values-and-meter"
    # 音符と休符
    st = Staff("g", top=24, x0=8)
    b = []
    x = 20
    xs = []
    for k in ["whole", "half", "quarter", "eighth", "16th"]:
        s, r = st.note(P.parse("A4"), x, k, stem=True)
        b.append(s)
        xs.append((x, r))
        x = r + 34
    st.width = x - 8
    b.insert(0, st.draw_lines())
    names = ["全音符", "2分音符", "4分音符", "8分音符", "16分音符"]
    for (a, r_), n in zip(xs, names):
        b.append(text((a + r_) / 2 + 2, st.bottom + 28, n, 10))
    st2 = Staff("g", top=24 + 80, x0=8, width=x - 8)
    b.append(st2.draw_lines())
    for (a, r_), k, n in zip(xs, ["whole", "half", "quarter", "eighth", "16th"], ["全休符", "2分休符", "4分休符", "8分休符", "16分休符"]):
        s, _ = rest(st2, k, a + 1)
        b.append(s)
        b.append(text((a + r_) / 2 + 2, st2.bottom + 28, n, 10))
    f1 = svg(x, st2.bottom + 36, "".join(b), "音符（上）と休符（下）。左から全・2分・4分・8分・16分")

    # 音価の表（4分音符＝1拍として計算）
    from fractions import Fraction as F
    vals = [("全音符", F(4)), ("2分音符", F(2)), ("4分音符", F(1)), ("8分音符", F(1, 2)), ("16分音符", F(1, 4))]
    rows = []
    for n, v in vals:
        rows.append([n, str(v), str(v * F(3, 2)), str(v * F(7, 4))])
    t_val = tbl(["音符", "拍の数（4分音符＝1）", "付点", "複付点"], rows)

    # 3/4 と 6/8：同じ6つの8分音符のまとめ方
    def meter_fig(num, den, groups, cap):
        st = Staff("g", top=26, x0=8)
        b = [st.clef_at(14)]
        x = 14 + gw("gClef") + 8
        t, x = st.timesig(num, den, x)
        b.append(t)
        x += 14
        ps = Ps("C5 B4 A4 G4 A4 B4")
        i = 0
        for gsz in groups:
            s, r, _ = beamed(st, ps[i:i + gsz], x, 12)
            b.append(s)
            x = r + 18
            i += gsz
        b.append(st.barline(x - 4, final=True))
        st.width = x - 4 - 8
        b.insert(0, st.draw_lines())
        return svg(x + 4, st.bottom + 16, "".join(b), cap)
    f34 = meter_fig(3, 4, [2, 2, 2], "4分の3拍子：8分音符を2つずつまとめ、1小節に3拍")
    f68 = meter_fig(6, 8, [3, 3], "8分の6拍子：8分音符を3つずつまとめ、1小節に2拍（付点4分音符が1拍）")

    # C と ¢
    st = Staff("g", top=24, x0=8, width=150)
    b = [st.draw_lines(), st.clef_at(14)]
    x = 14 + gw("gClef") + 12
    b.append(glyph("tC", x, st.top + 2 * SP))
    b.append(text(x + 10, st.bottom + 26, "4/4", 11))
    x += 70
    b.append(glyph("tCut", x, st.top + 2 * SP))
    b.append(text(x + 10, st.bottom + 26, "2/2", 11))
    f_c = svg(166, st.bottom + 34, "".join(b), "拍子記号の C（4分の4拍子）と、縦線を引いた ¢（2分の2拍子、アラ・ブレーヴェ）")

    meters = tbl(["種類", "拍子記号の例", "1拍の音価", "1小節の拍の数"], [
        ["単純拍子（2拍子）", "2/4、2/2", "4分音符、2分音符", "2"],
        ["単純拍子（3拍子）", "3/4、3/8", "4分音符、8分音符", "3"],
        ["単純拍子（4拍子）", "4/4", "4分音符", "4"],
        ["複合拍子（2拍子）", "6/8、6/4", "付点4分音符、付点2分音符", "2"],
        ["複合拍子（3拍子）", "9/8", "付点4分音符", "3"],
        ["複合拍子（4拍子）", "12/8", "付点4分音符", "4"],
    ])

    body = f"""
{head_line(slug)}音符の形は音の長さの比（音価、note value）を表す。何分音符が何拍になるかは、拍子記号（time signature）が決める。

## 要点

> 要点
> - 全音符を2つに分けると2分音符、4つに分けると4分音符になる。音価はすべて2倍・半分の関係にある。
> - 付点は音価を1.5倍にし、複付点は1.75倍にする。
> - 拍子記号の上の数字は1小節の中の単位の数、下の数字は単位にする音符（4なら4分音符、8なら8分音符）を表す。
> - 1拍が2つに分かれる拍子を単純拍子、3つに分かれる拍子を複合拍子という。

## 音符と休符

音符は、たま（符頭）・棒（符幹）・旗（符尾）からなる。全音符は白いたまだけ、2分音符は白いたまに符幹、4分音符は黒いたまに符幹を付け、8分音符で旗が1本、16分音符で2本になる。旗の付く音符が続くときは、旗のかわりに太い横線（連桁、beam）でまとめる。同じ長さの休みは、それぞれの休符で表す。

{f1}
### 付点と複付点

音符の右に付けた点（付点）は、その音符の半分の長さを足す。2つ目の点（複付点）は、さらにその半分を足す。下の表は、4分音符を1拍としたときの拍の数を、分数のまま計算したものである。

{t_val}
### タイと連符

同じ高さの2つの音符を弧線（タイ）でつなぐと、1つの音として長さを足し合わせる。小節線をまたぐ長さや、付点で書けない長さはタイで書く。高さの違う音符にかかる弧線はスラーで、長さを足すのではなく、なめらかにつなげて演奏することを示す。

ある音価を、決まった数とは違う数に等分するときは連符を使う。4分音符1拍を3つに等分した8分音符の組を3連符といい、数字の3を添えて書く。

## 拍子と拍子記号

拍子記号は、曲の初めの音部記号と調号の後ろに分数のように書く。上の数字が1小節の単位の数、下の数字が単位にする音符である。2分の2拍子は、4分の4拍子と同じ長さの小節を2拍に数える。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/simple-meter-and-time-signatures/)

{f_c}
### 単純拍子と複合拍子

1拍が2つ（4分音符の拍なら8分音符2つ）に分かれる拍子を単純拍子、1拍が3つ（付点4分音符の拍なら8分音符3つ）に分かれる拍子を複合拍子という。8分の6拍子は、8分音符6つを3つずつまとめて2拍に数える。同じ8分音符6つでも、4分の3拍子では2つずつまとめて3拍になる。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/compound-meters-and-time-signatures/)

{f34}
{f68}
{meters}
4分の5拍子や8分の7拍子のように、2拍と3拍のまとまりを組み合わせて数える拍子もある。

{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "音価と拍子——音符と休符、付点、タイと連符、単純拍子と複合拍子",
               "全音符から16分音符までの音符と休符、付点（1.5倍）と複付点（1.75倍）の長さ、タイとスラーの違い、3連符、拍子記号の読み方、C と ¢、4分の3拍子と8分の6拍子のまとめ方の違いを、譜例と計算した表で示す。",
               [SRC["omt_simple"], SRC["omt_comp"], SRC["bravura"]], body)


# ================================================================ 4 音程
def page_intervals():
    slug = "intervals"
    C4 = P.parse("C4")
    order = [(1, "完全"), (2, "短"), (2, "長"), (3, "短"), (3, "長"), (4, "完全"), (4, "増"), (5, "減"), (5, "完全"), (6, "短"), (6, "長"), (7, "短"), (7, "長"), (8, "完全")]
    rows = []
    for n, q in order:
        t = transpose(C4, n, q)
        rows.append([f"{q}{n}度", t.midi - C4.midi, f"{C4.ja()}–{t.ja()}", f"{C4.en()}–{t.en()}"])
    t_int = tbl(["音程", "半音の数", "例（日本語）", "例（英語）"], rows)

    def dy(lst, cap, labels):
        chords = [[C4, transpose(C4, n, q)] for n, q in lst]
        return fig(note_row(chords, "g", labels=labels, gap=16), cap)
    f_a = dy(order[:7], "ハから上の音程（1）。完全1度から増4度まで", [f"{q}{n}" for n, q in order[:7]])
    f_b = dy(order[7:], "ハから上の音程（2）。減5度から完全8度まで", [f"{q}{n}" for n, q in order[7:]])

    # 3度の4種類
    thirds = [(3, "減"), (3, "短"), (3, "長"), (3, "増")]
    f3 = fig(note_row([[C4, transpose(C4, n, q)] for n, q in thirds], "g", labels=[f"{q}3度" for n, q in thirds],
                      sublabels=[f"半音{transpose(C4, n, q).midi - 60}" for n, q in thirds], gap=26),
             "同じ3度でも、半音の数で4種類に分かれる")

    # 増4度と減5度
    a4, d5 = transpose(C4, 4, "増"), transpose(C4, 5, "減")
    f_en = fig(note_row([[C4, a4], [C4, d5]], "g", labels=["増4度", "減5度"], sublabels=["ハ–嬰ヘ", "ハ–変ト"], gap=40),
               "増4度と減5度。鍵盤では同じ6半音だが、書き方（度数）が違う")

    # 転回
    e4, c5 = P.parse("E4"), P.parse("C5")
    f_inv = fig(note_row([[C4, e4], [e4, c5]], "g", labels=["長3度", "短6度"], sublabels=["ハ–ホ", "ホ–ハ"], gap=44),
                "転回。下の音を1オクターヴ上げると、長3度は短6度になる")
    inv_rows = []
    for n, q in order[1:-1]:
        t = transpose(C4, n, q)
        up = P(C4.l, C4.a, C4.o + 1)
        n2, q2, s2 = interval(t, up)
        inv_rows.append([f"{q}{n}度", f"{q2}{n2}度", f"{t.midi - 60}＋{s2}＝12"])
    t_inv = tbl(["音程", "転回した音程", "半音の数の和"], inv_rows)

    # 複音程
    comp = []
    for n, q in [(9, "短"), (9, "長"), (10, "短"), (10, "長"), (11, "完全"), (12, "完全"), (13, "長"), (15, "完全")]:
        t = transpose(C4, n, q)
        simple = (n - 1) % 7 + 1
        comp.append([f"{q}{n}度", f"{q}{simple}度＋1オクターヴ" if n < 15 else "2オクターヴ", t.midi - 60, f"{C4.ja()}–{t.ja()}"])
    t_comp = tbl(["音程", "単音程に直すと", "半音の数", "例"], comp)

    body = f"""
{head_line(slug)}2つの音の高さの隔たりを音程（interval）という。日本の楽典では、音程を「度数」と「長・短・完全・増・減」の2つの語を組み合わせて呼ぶ。

## 要点

> 要点
> - 度数は、2つの音の幹音（♯・♭を外した音名）の数を、両端を含めて数える。同じ音は1度、隣は2度、ハからトは5度。
> - 1・4・5・8度は「完全」、2・3・6・7度は「長・短」で呼び、そこから半音広いと「増」、狭いと「減」になる。
> - 下の音を1オクターヴ上げる（転回）と、度数の和は9になり、長↔短、増↔減が入れ替わる。完全は完全のまま。

## 度数の数え方

度数は♯・♭に関係なく、音名だけで数える。ハ–ホも、ハ–変ホも、嬰ハ–ホも3度である。2つの音を五線に書いたとき、線と線（または間と間）なら奇数の度数、線と間なら偶数の度数になる。

## 長・短・完全・増・減

同じ度数の中で、半音の数の違いを長・短・完全・増・減で区別する。1・4・5・8度は1種類の基準の形を「完全」と呼び、2・3・6・7度は広い方を「長」、狭い方を「短」と呼ぶ。完全・長からさらに半音広いものが増、完全・短からさらに半音狭いものが減である。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/intervals/)

{f3}
下の表は、ハ（中央ハ）から上の音程を、度数と半音の数の規則から計算し、逆向きの計算（2音から音程名を求める）で照合したものである。

{t_int}
{f_a}
{f_b}
### 鍵盤では同じでも、名前が違う音程

増4度（ハ–嬰ヘ）と減5度（ハ–変ト）は、どちらも半音6つで、鍵盤では同じ2つの鍵を押す。それでも度数が違うので、楽譜の上では別の音程として扱う。調の中でどう解決するか（増4度は外へ広がり、減5度は内へ狭まる）が違うためである。増4度と減5度は、全音3つ分の幅なので三全音（トライトーン）とも呼ぶ。

{f_en}
## 転回

2つの音のうち下の音を1オクターヴ上げる（または上の音を1オクターヴ下げる）ことを、音程の転回という。転回すると、度数は「9から引いた数」になり、長は短に、短は長に、増は減に、減は増に変わる。完全音程は転回しても完全である。半音の数は、もとの音程と転回した音程とで合わせて12になる。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/intervals/)

{f_inv}
{t_inv}
## 複音程

1オクターヴを超える音程を複音程、1オクターヴ以内の音程を単音程という。複音程は、単音程に7を足した度数で呼ぶ（2度＋1オクターヴ＝9度）。8・11・12度は完全、9・10・13度は長・短で呼ぶ。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/intervals/)

{t_comp}
## 協和音程と不協和音程

音響の面からは、振動数の比が単純な完全1度（1：1）、完全8度（2：1）、完全5度（3：2）、完全4度（4：3）を完全協和音程、長短3度と長短6度を不完全協和音程、長短2度・長短7度・増4度・減5度を不協和音程とする分け方がある。ヨーロッパの古典的な書法では、完全4度は最低音との間に生じたときは不協和として扱い、上の2声の間に生じたときだけ協和とみなす。[（MIT OpenCourseWare）](https://www.ocw.mit.edu/courses/21m-301-harmony-and-counterpoint-i-spring-2005/e8719c712f83b7e2ec647e1d0b0148a8_intervals_real.pdf) どの音程を協和とみなすかは、時代と様式によって変わってきた。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/intervals/)

{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "音程——度数の数え方、長・短・完全・増・減、転回、複音程、協和と不協和",
               "2つの音の隔たりを、度数（幹音の数）と長・短・完全・増・減の組み合わせで呼ぶ規則、ハから上の各音程の半音の数の表、増4度と減5度の違い、転回で度数の和が9になり長短・増減が入れ替わる規則、複音程、協和音程と不協和音程の分け方を、計算で照合した表と譜例で示す。",
               [SRC["omt_int"], SRC["mit_int"], SRC["bravura"]], body)


if __name__ == "__main__":
    page_note_names()
    page_staff()
    page_values()
    page_intervals()
    print("ok")
