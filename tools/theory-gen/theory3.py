from common import *


def V(s):
    """「バス テノール アルト ソプラノ」→ (下の段, 上の段)"""
    b, t, a, so = Ps(s)
    return ([b, t], [a, so])


def check_voicing(chords_, harm):
    """各和音の音が和音の構成音に含まれるか、連続5度・8度がないかを調べる"""
    for (l, u), h in zip(chords_, harm):
        pcs = {p.midi % 12 for p in h}
        for p in l + u:
            assert p.midi % 12 in pcs, (p, h)
        v = l + u
        assert all(v[i].midi <= v[i + 1].midi for i in range(3)), v
    for (l1, u1), (l2, u2) in zip(chords_, chords_[1:]):
        a, b = l1 + u1, l2 + u2
        for i in range(4):
            for j in range(i + 1, 4):
                i1 = (a[j].midi - a[i].midi) % 12
                i2 = (b[j].midi - b[i].midi) % 12
                moved = a[i].midi != b[i].midi and a[j].midi != b[j].midi
                if moved and i1 == i2 and i1 in (0, 7):
                    raise AssertionError(f"連続 {i1} {a} {b}")


C4 = P.parse("C4")
CM = scale(C4, MAJOR)
I_, II_, IV_, V_, VI_ = (diatonic_triad(CM, d) for d in (1, 2, 4, 5, 6))
V7_ = diatonic_triad(CM, 5, True)


# ================================================================ 8 和声の機能と終止
def page_function():
    slug = "harmonic-function-and-cadences"
    # 機能の図（T・S・D の3つの箱と矢印）
    bx = []
    pos = {"T": (30, 40), "S": (150, 40), "D": (270, 40)}
    for k, (x, y) in pos.items():
        bx.append(f'<rect x="{x}" y="{y}" width="64" height="40" fill="#fff" stroke="{INK}" stroke-width="0.8"/>')
        bx.append(text(x + 32, y + 26, k, 16, weight="600"))
    def arrow(x1, y1, x2, y2, curve=0):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + curve
        ang = math.atan2(y2 - my, x2 - mx)
        ah = [(x2, y2), (x2 - 8 * math.cos(ang - 0.4), y2 - 8 * math.sin(ang - 0.4)), (x2 - 8 * math.cos(ang + 0.4), y2 - 8 * math.sin(ang + 0.4))]
        return (f'<path d="M{x1} {y1} Q{mx} {my} {x2} {y2}" fill="none" stroke="{INK}" stroke-width="1"/>'
                f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in ah)}" fill="{INK}"/>')
    bx.append(arrow(94, 54, 150, 54))
    bx.append(arrow(214, 54, 270, 54))
    bx.append(arrow(302, 80, 62, 80, 50))   # D → T
    bx.append(arrow(62, 40, 302, 40, -46))  # T → D
    bx.append(arrow(150, 68, 94, 68))       # S → T
    f_fn = svg(364, 140, "".join(bx), "機能の進み方。T→S→D→T、T→D→T、S→T の3つの型がある")

    # 終止の譜例（4声、検算つき）
    auth = [V("C3 G3 E4 C5"), V("F2 A3 F4 C5"), V("G2 G3 D4 B4"), V("C3 G3 E4 C5")]
    check_voicing(auth, [I_, IV_, V_, I_])
    half = [V("C3 G3 E4 C5"), V("F2 A3 F4 C5"), V("G2 G3 D4 B4")]
    check_voicing(half, [I_, IV_, V_])
    dec = [V("C3 G3 E4 C5"), V("G2 G3 D4 B4"), V("A2 E3 C4 C5")]
    check_voicing(dec, [I_, V_, VI_])
    plag = [V("C3 G3 E4 C5"), V("F2 A3 F4 C5"), V("C3 G3 E4 C5")]
    check_voicing(plag, [I_, IV_, I_])
    figs = {}
    for k, ch, lab, cap in [("auth", auth, ["I", "IV", "V", "I"], "全終止（V→I）。ハ長調"),
                            ("half", half, ["I", "IV", "V"], "半終止（Vで止まる）"),
                            ("dec", dec, ["I", "V", "VI"], "偽終止（V→VI）。VI では第3音（ハ）を重ねる"),
                            ("plag", plag, ["I", "IV", "I"], "変終止（IV→I）")]:
        b, w, h = grand(ch, labels=lab, gap=30)
        figs[k] = svg(w, h, b, cap)

    t_fn = tbl(["機能", "記号", "ハ長調の主な和音", "働き"], [
        ["主（トニック）", "T", "I（VI）", "安定して、曲の終わりに置ける"],
        ["下属（サブドミナント）", "S", "IV、II", "T から離れ、D へ向かう"],
        ["属（ドミナント）", "D", "V、V7（VII）", "T へ進もうとする"],
    ])
    t_cad = tbl(["終止", "英語", "和音の進み", "ハ長調の例"], [
        ["全終止", "authentic cadence", "V（V7）→I", "ト・ロ・ニ → ハ・ホ・ト"],
        ["半終止", "half cadence", "（I、IV、II など）→V", "→ ト・ロ・ニ"],
        ["偽終止", "deceptive cadence", "V→VI", "ト・ロ・ニ → イ・ハ・ホ"],
        ["変終止", "plagal cadence", "IV→I", "ヘ・イ・ハ → ハ・ホ・ト"],
    ])
    body = f"""
{head_line(slug)}調の中の和音は、主和音（I）を中心に、それぞれ決まった働きを持つ。この働きを和声の機能（function）という。フレーズの区切りで和音が決まった型で進むところを終止（cadence）といい、終わり方の強さで種類を分ける。

## 要点

> 要点
> - 和音の機能は、主（T）・下属（S）・属（D）の3つ。T は安定、D は T へ進もうとする、S は T から D への橋渡しをする。
> - 和音は T→S→D→T、T→D→T、S→T の順に進むのが基本の型である。
> - 終止は4種類。V→I の全終止、V で止まる半終止、V→VI の偽終止、IV→I の変終止。

## 3つの機能

T・S・D の記号は、ドイツの理論家フーゴー・リーマン（Hugo Riemann）が1893年の『簡約和声学』で用いた機能の考え方による。[（Gran enciclopèdia de la música）](https://www.enciclopedia.cat/EC-GEM-2678) 英米の教科書では S にあたる機能を predominant（属の前）と呼び、主機能を「安定して、中心や帰る場所の感じを与える和音」、属機能を「主和音へ解決しようとする緊張を与える和音」と説明する。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/intro-to-harmony/)

{t_fn}
V は導音（ハ長調ならロ）を含み、導音は半音上の主音へ進もうとする。V7 は導音に加えて第7音（ヘ）を含み、第7音は半音下のホへ進もうとする。V7→I では、この2つの音（ロ–ヘの減5度）が内側へ狭まって主和音の第3音と根音に解決する。

{f_fn}
## 終止の4つの型

フレーズの終わりの2つの和音の組み合わせで、終止を4つに分ける。[（Harmony and Musicianship with Solfège）](https://pressbooks.pub/harmonyandmusicianshipwithsolfege/chapter/authentic-half-plagal-and-deceptive-cadences) [（Britannica）](https://www.britannica.com/art/cadence-music)

{t_cad}
### 全終止

V（またはV7）から I へ進む終止。曲や大きな段落の終わりに置かれる。英米の教科書では、両方の和音が基本形で、最上声が主音で終わるものを perfect authentic cadence（PAC）、どちらかの条件を満たさないものを imperfect authentic cadence（IAC）として区別する。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/intro-to-harmony/)

{figs["auth"]}
### 半終止

V で止まる終止。続きがあることを示し、問いと答えの「問い」の側のフレーズの終わりに置かれることが多い。

{figs["half"]}
### 偽終止

V から、I のかわりに VI へ進む終止。V の後に I が来ると予想されるところで別の和音に進み、曲を先へ延ばす。VI はI と2つの音（ハ・ホ）を共有するので、T の代わりの和音として働く。

{figs["dec"]}
### 変終止

IV から I へ進む終止。全終止の後に付け足されることが多く、教会音楽の終わりの「アーメン」に使われることから、アーメン終止とも呼ばれる。

{figs["plag"]}
4声の譜例は、各声部の音がその和音の構成音であること、2つの声部が同じ向きに動いて完全5度や完全8度を続けて作らない（連続5度・連続8度の禁止）ことを、プログラムで調べて書いた。

{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "和声の機能と終止——T・S・D、全終止・半終止・偽終止・変終止",
               "調の中の和音の3つの機能（主・下属・属、T・S・D）とリーマンの機能和声、T→S→D→T の進み方、導音と第7音の解決、全終止・半終止・偽終止・変終止を、4声の譜例（構成音と連続5度・8度をプログラムで検査）と表で示す。",
               [SRC["riemann"], SRC["omt_harm"], SRC["cad_hms"], SRC["brit_cad"], SRC["bravura"]], body)


# ================================================================ 9 非和声音
def nct_fig(notes, chords, nct_idx, cap, tie_at=None):
    ps = Ps(notes)
    cols = [ACC if i in nct_idx else None for i in range(len(ps))]
    b, w, h, hi = note_row(ps, "g", kind="quarter", labels=chords, colors=cols, gap=26, first=30)
    if tie_at is not None:
        xs = note_row.xs
        st = note_row.staff
        i = tie_at
        y, _ = st.y_of(ps[i])
        b += tie(xs[i][0] + 2, xs[i + 1][1] - 2, y - 8, up=True)
    return svg(w, h, b, cap)


def tie_svg(x1, x2, y):
    return tie(x1, x2, y, up=False)


def page_nct():
    slug = "non-chord-tones"
    f_pt = nct_fig("E4 F4 G4", ["C", "", ""], {1}, "経過音（ヘ）。和音ハ・ホ・トのホとトの間を順次進行でつなぐ")
    f_nt = nct_fig("E4 F4 E4", ["C", "", ""], {1}, "刺繍音（ヘ）。ホから2度上へ出て、同じホに戻る")
    f_app = nct_fig("G4 C5 B4", ["C", "G", ""], {1}, "倚音（ハ）。跳躍で入り、強拍で鳴ってから2度下のロへ解決する")
    f_sus = nct_fig("C5 C5 B4", ["C", "G", ""], {1}, "掛留音（ハ）。前の和音の音をタイで残し、次の和音の上で2度下へ解決する", tie_at=0)
    f_ant = nct_fig("B4 C5 C5", ["G", "", "C"], {1}, "先取音（ハ）。次の和音の音を、和音が変わる前に先に鳴らす")
    f_et = nct_fig("B4 C5 G4", ["G", "", "C"], {1}, "逸音（ハ）。2度で離れ、反対の向きへ跳躍して次の和音の音に入る")
    # 保続音：バスのハを保ったまま上の和音が変わる
    ped = [([P_("C3")], Ps("E4 G4 C5")), ([P_("C3")], Ps("F4 A4 C5")), ([P_("C3")], Ps("D4 G4 B4")), ([P_("C3")], Ps("E4 G4 C5"))]
    g_, w, h = grand(ped, labels=["I", "IV", "V", "I"], gap=28, colors=[None, None, {"C3": ACC}, None])
    f_ped = svg(w, h, g_, "保続音（バスのハ）。上の和音が IV・V と変わってもバスはハを保ち、V の上では和音の外の音になる")

    t = tbl(["非和声音", "英語", "入り方", "出方", "拍"], [
        ["経過音", "passing tone", "2度（順次）", "同じ向きへ2度", "強拍・弱拍とも"],
        ["刺繍音", "neighbor tone", "2度", "反対の向きへ2度（もとの音に戻る）", "強拍・弱拍とも"],
        ["倚音", "appoggiatura", "跳躍", "反対の向きへ2度", "ふつうは強拍"],
        ["逸音", "escape tone", "2度", "反対の向きへ跳躍", "ふつうは弱拍"],
        ["掛留音", "suspension", "同じ高さ（前の和音から保つ）", "2度下", "強拍"],
        ["先取音", "anticipation", "2度など", "同じ高さ（次の和音の音になる）", "ふつうは弱拍"],
        ["保続音", "pedal tone", "和音の音として始まる", "和音が変わっても保つ", "—"],
    ])
    body = f"""
{head_line(slug)}旋律の音のうち、そのとき鳴っている和音の構成音でない音を非和声音（英米の教科書では embellishing tone、non-chord tone）という。非和声音は、入り方（前の音からどう来るか）と出方（次の音へどう進むか）、拍の強弱で種類を分ける。

## 要点

> 要点
> - 経過音と刺繍音は、2度で入って2度で出る。経過音は同じ向きへ通り過ぎ、刺繍音はもとの音に戻る。
> - 倚音は跳躍で入って2度で解決し、逸音は2度で入って跳躍で出る。
> - 掛留音は前の和音の音を残して次の和音とぶつけ、2度下へ解決する。先取音は次の和音の音を早めに鳴らす。

## 種類と見分け方

下の表と譜例は、Open Music Theory の分類に従った。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/embellishing-tones/) 譜例の色の付いた音が非和声音で、下の文字はその拍の和音（コードネーム）を示す。

{t}
### 経過音

{f_pt}
### 刺繍音

{f_nt}
### 倚音

{f_app}
### 逸音

{f_et}
### 掛留音

掛留音は3つの段階からなる。前の和音の構成音として鳴らす「予備」、次の和音に変わってもその音を保つ「掛留」、2度下の和音の音へ進む「解決」である。掛留の位置は強拍に来る。2度上へ解決するものは英語で retardation と呼んで区別する。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/embellishing-tones/)

{f_sus}
### 先取音

{f_ant}
### 保続音

保続音は、低音（バス）で同じ音を保ち続け、その上の和音が変わっていくものをいう。英語ではオルガンのペダルで低音を保つことから pedal tone と呼ぶ。主音や属音を保つことが多い。

{f_ped}
{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "非和声音——経過音、刺繍音、倚音、逸音、掛留音、先取音、保続音",
               "和音の構成音でない旋律の音（非和声音）を、入り方・出方・拍の強弱で分け、経過音・刺繍音・倚音・逸音・掛留音（予備・掛留・解決）・先取音・保続音をハ長調の譜例と表で示す。",
               [SRC["omt_emb"], SRC["bravura"]], body)


# ================================================================ 10 転調
def page_modulation():
    slug = "modulation"
    G4 = P.parse("G4")
    GM = scale(P.parse("G3"), MAJOR)
    Am = diatonic_triad(CM, 6)
    gII = diatonic_triad(GM, 2)
    assert {p.midi % 12 for p in Am} == {p.midi % 12 for p in gII}  # ハ長調の VI ＝ ト長調の II
    D7 = diatonic_triad(GM, 5, True)
    G_ = diatonic_triad(GM, 1)
    seq = [V("C3 G3 E4 C5"), V("A2 A3 E4 C5"), V("D3 A3 F#4 C5"), V("G2 G3 G4 B4")]
    check_voicing(seq, [I_, Am, D7, G_])
    b, w, h = grand(seq, labels=["ハ：I", "VI", "", ""], sublabels=["", "ト：II", "V7", "I"], gap=34,
                    colors=[None, {"A2": ACC, "A3": ACC, "E4": ACC, "C5": ACC}, None, None])
    f_piv = svg(w, h, b, "共通和音による転調（ハ長調→ト長調）。2つ目の和音（イ・ハ・ホ）は、ハ長調の VI であり、ト長調の II でもある")

    # 近親調の表（ハ長調・イ短調）
    def sigs(t, minor):
        sh, fl = signature_of(t if not minor else transpose(t, 3, "短"), MAJOR)
        return f"♯{len(sh)}" if sh else (f"♭{len(fl)}" if fl else "なし")
    rows = []
    C = P.parse("C4")
    rel = [("主調", C, False), ("属調", transpose(C, 5, "完全"), False), ("下属調", transpose(C, 4, "完全"), False),
           ("平行調", transpose(C, 3, "短", up=False), True), ("属調の平行調", transpose(transpose(C, 5, "完全"), 3, "短", up=False), True),
           ("下属調の平行調", transpose(transpose(C, 4, "完全"), 3, "短", up=False), True)]
    for name, t, mi in rel:
        rows.append([name, key_name_ja(t, mi), sigs(t, mi)])
        n = len(signature_of(t if not mi else transpose(t, 3, "短"))[0]) - len(signature_of(t if not mi else transpose(t, 3, "短"))[1])
        assert abs(n) <= 1
    t_rel = tbl(["関係", "ハ長調から", "調号"], rows)

    # 減七の和音の読み替え
    c_vii = chord(P.parse("B3"), SEVENTHS["減七の和音"])   # ハ短調の VII7
    a_vii = chord(P.parse("G#3"), SEVENTHS["減七の和音"])  # イ短調の VII7
    assert {p.midi % 12 for p in c_vii} == {p.midi % 12 for p in a_vii}
    f_dim = fig(note_row([c_vii, a_vii], "g", labels=["ハ短調 VII7", "イ短調 VII7"], sublabels=["ロ・ニ・ヘ・変イ", "嬰ト・ロ・ニ・ヘ"], gap=60),
                "減七の和音の異名同音による読み替え。鍵盤では同じ4つの音だが、綴りを変えると別の調の VII7 になる")

    body = f"""
{head_line(slug)}曲の途中で主音が別の音に移り、新しい調が定まることを転調（modulation）という。転調した先の調で全終止などの終止が置かれると、新しい調が確かになる。短い間だけほかの調の和音を借りてすぐ戻るものは、転調と区別して一時的な転調（tonicization）と呼ぶ。

## 要点

> 要点
> - 転調は、近親調（調号が1つまでしか違わない調）へ行くことが多い。
> - 最もよく使われるのは、両方の調に属する和音を橋渡しにする共通和音（ピボット・コード）による転調である。
> - 半音階の動き、同じ音を軸にした移り方、異名同音の読み替え（減七の和音など）によって、遠い調へも転調できる。

## 近親調

調号が1つまでしか違わない調どうしを近親調という。ハ長調から見ると、属調・下属調・平行調と、属調・下属調それぞれの平行調の5つである。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/extended-tonicization-and-modulation-to-closely-related-keys/) 調どうしの関係の名前は[調と調号](/music/theory/keys-and-key-signatures/)を参照。

{t_rel}
古典派のソナタ形式の提示部では、長調の曲は属調へ、短調の曲は平行調へ転調して第2主題を置くことが多い（[ソナタ形式](/music/concepts/concept-sonata-form/)）。

## 共通和音による転調

もとの調と新しい調の両方に属する和音を共通和音（pivot chord）という。「両方の調で全音階的な（調の音だけでできた）1つの和音」である。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/extended-tonicization-and-modulation-to-closely-related-keys/) 共通和音をもとの調の和音として聞かせ、次の和音から新しい調の和音として進めると、調が移る。

ハ長調からト長調への転調では、イ・ハ・ホの和音がハ長調の VI であり、同時にト長調の II である。この和音の後にト長調の V7（ニ・嬰ヘ・イ・ハ）を置くと、嬰ヘ（ト長調の導音）が現れ、続く I で新しい調が定まる。

{f_piv}
## そのほかの転調

- 半音階的な転調：ある音を半音上げ下げした声部の動きで、新しい調の導音などを導き入れる。
- 共通音による転調：2つの和音に共通する1つの音を保ったまま、遠い調の和音へ移る。
- 異名同音による転調：鍵盤で同じ音を別の名前に読み替え、別の調の和音として進む。減七の和音は4つの音がどれも短3度（増2度）で並ぶので、綴りを変えると4つの短調の VII7 になりうる。

{f_dim}
{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "転調——近親調、共通和音による転調、異名同音の読み替え",
               "曲の途中で調が移る転調と一時的な転調の違い、調号が1つまでしか違わない近親調、両方の調に属する共通和音（ピボット・コード）による転調（ハ長調の VI＝ト長調の II）、半音階的・共通音・異名同音（減七の和音）による転調を、4声の譜例と計算した表で示す。",
               [SRC["omt_mod"], SRC["omt_keysig"], SRC["bravura"]], body)


# ================================================================ 11 形式
def bars(rows, cap, W=340):
    """形式の図。rows：[(x比, 幅比, 文字, 下の文字, 濃さ)] の段の並び"""
    out = []
    y = 10
    for row in rows:
        for (x, w, lab, sub, hl) in row:
            X, Wd = 10 + x * (W - 20), w * (W - 20)
            out.append(f'<rect x="{X:.1f}" y="{y}" width="{Wd - 3:.1f}" height="34" fill="{"#EEF0F5" if hl else "#fff"}" stroke="{INK}" stroke-width="0.7"/>')
            out.append(text(X + (Wd - 3) / 2, y + 22, lab, 13 if len(lab) <= 3 else 11, weight="600" if len(lab) <= 2 else "400"))
            if sub:
                out.append(text(X + (Wd - 3) / 2, y + 50, sub, 10, color=MUTE))
        y += 64
    return svg(W, y, "".join(out), cap)


def fugue_fig():
    W = 340
    lanes = ["S", "A", "T", "B"]
    out = []
    ent = [("A", 0, "主唱"), ("S", 1, "答唱"), ("T", 2, "主唱"), ("B", 3, "答唱")]
    for i, l in enumerate(lanes):
        y = 12 + i * 30
        out.append(text(10, y + 17, l, 11, anchor="start", weight="600"))
        out.append(f'<line x1="30" x2="{W - 10}" y1="{y + 25}" y2="{y + 25}" stroke="#D8D8DC" stroke-width="0.7"/>')
    seg = (W - 40) / 5
    for v, k, lab in ent:
        i = lanes.index(v)
        y = 12 + i * 30
        x = 30 + k * seg
        out.append(f'<rect x="{x:.1f}" y="{y + 2}" width="{seg - 3:.1f}" height="22" fill="#EEF0F5" stroke="{INK}" stroke-width="0.7"/>')
        out.append(text(x + seg / 2, y + 17, lab, 11))
        if k < 4:
            out.append(f'<rect x="{x + seg:.1f}" y="{y + 2}" width="{seg - 3:.1f}" height="22" fill="#fff" stroke="{INK}" stroke-width="0.7"/>')
            out.append(text(x + seg * 1.5, y + 17, "対唱", 11, color=MUTE))
    out.append(text(30 + 4 * seg + seg / 2, 12 + 4 * 30 + 14, "→ 嬉遊部へ", 10, color=MUTE))
    return svg(W, 12 + 4 * 30 + 22, "".join(out), "4声のフーガの提示部の例。声部が順に主題（主唱）を出し、2番目は属調の答唱になる。先に入った声部は対唱を続ける")


def page_forms():
    slug = "musical-forms"
    f_bin = bars([[(0, .5, "A", "主調→属調", 1), (.5, .5, "B", "属調→主調", 0)]], "二部形式。前半と後半をそれぞれ繰り返す。前半は属調（短調では平行調）で終わり、後半で主調に戻る")
    f_rbin = bars([[(0, .4, "A", "主調→属調", 1), (.4, .3, "B", "", 0), (.7, .3, "A′", "主調", 1)]], "再現を含む二部形式。後半の終わりで前半の始まりが戻る")
    f_ter = bars([[(0, .33, "A", "主調", 1), (.33, .34, "B", "別の調・性格", 0), (.67, .33, "A", "主調", 1)]], "三部形式。対照的な中間部 B をはさんで A が戻る")
    f_mt = bars([[(0, .33, "メヌエット", "", 1), (.33, .34, "トリオ", "", 0), (.67, .33, "メヌエット", "", 1)]], "メヌエットとトリオ。各部分がそれぞれ二部形式でできた複合三部形式")
    f_ron = bars([[(0, .2, "A", "主調", 1), (.2, .2, "B", "", 0), (.4, .2, "A", "主調", 1), (.6, .2, "C", "", 0), (.8, .2, "A", "主調", 1)]], "ロンド形式（5部分）。主題 A が、異なる挿入部（B、C）をはさんで戻る")
    f_son = bars([[(0, .38, "提示部", "", 1), (.38, .22, "展開部", "", 0), (.6, .3, "再現部", "", 1), (.9, .1, "", "コーダ", 0)],
                  [(0, .15, "第1", "主調", 0), (.15, .08, "推", "", 0), (.23, .15, "第2", "属調", 0), (.38, .22, "", "転調", 0),
                   (.6, .12, "第1", "主調", 0), (.72, .06, "推", "", 0), (.78, .12, "第2", "主調", 0)]],
                 "ソナタ形式（長調の場合）。上の段が大きな区分、下の段が主題（第1＝第1主題、推＝推移、第2＝第2主題）", W=360)
    f_var = bars([[(0, .2, "主題", "", 1), (.2, .2, "1", "", 0), (.4, .2, "2", "", 0), (.6, .2, "3", "", 0), (.8, .2, "…", "", 0)]],
                 "変奏曲。主題の後に、主題の骨組みを保った変奏（数字）が続く")
    f_fug = fugue_fig()
    body = f"""
{head_line(slug)}楽曲の部分をどう並べ、どの部分が戻ってくるかの型を形式（form）という。形式は、旋律の素材（主題）がどこで繰り返され、調がどう移るかで見分ける。図では、同じ記号は同じ素材、′（ダッシュ）は少し変えた再現を表す。

## 要点

> 要点
> - 二部形式は前半と後半の2つの部分（A B）、三部形式は中間部をはさんで最初の部分が戻る形（A B A）。
> - ロンド形式は主題 A が挿入部をはさんで何度も戻る形（A B A C A）。
> - ソナタ形式は提示部・展開部・再現部からなり、提示部で主調と別の調に置いた2つの主題を、再現部で主調にそろえる。
> - 変奏曲は主題とその変奏の連なり、フーガは主題を声部が順に模倣していく書法である。

## 二部形式

前半と後半の2つの部分からなり、それぞれを繰り返す形。バロックの舞曲（アルマンド、クーラント、サラバンド、ジーグなど）に多い。長調の曲では前半が属調、短調の曲では平行調へ移って終わり、後半は主調に戻って終わる。後半の終わりで前半の冒頭の素材が主調で戻るものを、再現を含む二部形式（rounded binary）と呼んで区別する。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/binary-form/) [（Britannica）](https://www.britannica.com/art/binary-form)

{f_bin}
{f_rbin}
## 三部形式

A B A の3つの部分からなり、中間部 B は調や性格が A と対照的になる。最後の A は最初の A と同じか、少し変えて戻る。18世紀の交響曲や弦楽四重奏曲のメヌエット楽章は、メヌエット・トリオ・メヌエットの三部形式で、メヌエットとトリオのそれぞれが二部形式でできている。

{f_ter}
{f_mt}
## ロンド形式

最初の主題 A（ロンド主題）が、異なる挿入部（エピソード）をはさんで何度も主調で戻る形。A B A C A の5部分のものや、A B A C A B A の7部分のものがある。古典派の協奏曲やソナタの終楽章に多い。[（Open Music Theory）](https://viva.pressbooks.pub/openmusictheory/chapter/rondo/) [（Britannica）](https://www.britannica.com/art/rondo)

{f_ron}
## ソナタ形式

古典派の交響曲・協奏曲・ソナタ・弦楽四重奏曲の第1楽章に多い形。提示部で第1主題を主調に、第2主題を長調の曲なら属調、短調の曲なら平行調に置く。展開部では主題を分解し、いくつもの調を通る。再現部では提示部の主題を戻し、第2主題も主調で置き直す。最後にコーダ（終結部）を付けることが多い。提示部の前に序奏を置くこともある。「ソナタ形式」という語は、19世紀にアドルフ・ベルンハルト・マルクス（Adolf Bernhard Marx）らの理論書で使われるようになった。[（Hepokoski and Darcy）](https://www.some.ox.ac.uk/wp-content/uploads/2020/08/31.-Hepokoski-and-Darcy-2006-Sonata-form-as-a-whole.pdf) 詳しくは[ソナタ形式](/music/concepts/concept-sonata-form/)を参照。

{f_son}
## 変奏曲

主題を示した後、主題の旋律・和声・長さの骨組みを保ちながら、リズム・装飾・調（長調と短調）・テンポなどを変えた変奏を続ける形。ハイドンの交響曲第94番《驚愕》の第2楽章は変奏曲である（[ハイドン 交響曲第94番](/music/works/haydn-sym94/)）。

{f_var}
## フーガ

1つの主題を、複数の声部が順に模倣して入る書法。最初の声部が主調で主題（主唱）を出し、次の声部が属調で答える（答唱）。主題を出し終えた声部は、主題に対する旋律（対唱）を続ける。すべての声部が主題を出し終えるまでを提示部といい、その後は主題の出ない部分（嬉遊部）と、さまざまな調での主題の再登場が交互に続く。[（Britannica）](https://britannica.com/art/fugue/Elements-of-the-fugue) フーガは決まった区分の並びというより書法の名前で、詳しくは[フーガ](/music/concepts/concept-fugue/)と[対位法](/music/concepts/concept-counterpoint/)を参照。

{f_fug}
{nav(slug)}
"""
    write_page("theory", slug, "楽曲の形式——二部形式、三部形式、ロンド形式、ソナタ形式、変奏曲、フーガ",
               "二部形式（前半の属調・平行調への移行と再現を含む二部形式）、三部形式とメヌエット・トリオ、ロンド形式（A B A C A）、ソナタ形式（提示部・展開部・再現部・コーダと主題の調）、変奏曲、フーガの提示部（主唱・答唱・対唱）を、部分の並びの図で示す。",
               [SRC["omt_binary"], SRC["omt_rondo"], SRC["brit_forms"], SRC["brit_fugue"], SRC["hepokoski"]], body)


if __name__ == "__main__":
    page_function()
    page_nct()
    page_modulation()
    page_forms()
    print("ok")
