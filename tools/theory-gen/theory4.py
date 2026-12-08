from common import *


# ================================================================ 12 速度・強弱・発想
def page_tempo():
    slug = "tempo-dynamics-expression"
    # メトロノーム記号
    st = Staff("g", top=0, x0=0, lines=False)
    b = []
    s, r = st.note(P.parse("A4"), 20, "quarter", stem=True)
    # 五線なしで4分音符だけを描く（位置を上に合わせる）
    b.append(f'<g transform="translate(0 6)">{s}</g>')
    b.append(text(r + 10, 50, "= 60", 16, anchor="start"))
    b.append(text(r + 120, 50, "1分間に4分音符60個", 11, anchor="start", color=MUTE))
    f_mm = svg(300, 64, "".join(b), "メトロノーム記号。音符の種類と、1分間にその音符をいくつ数えるかを示す")
    # クレッシェンドとディミヌエンド
    w = 150
    hp = [f'<path d="M14 30 L{w - 10} 18 M14 30 L{w - 10} 42" stroke="{INK}" stroke-width="1.1" fill="none"/>',
          text(14, 66, "p", 14, anchor="start", weight="700"), text(w - 10, 66, "f", 14, anchor="end", weight="700"),
          f'<path d="M{w + 30} 18 L{2 * w + 6} 30 L{w + 30} 42" stroke="{INK}" stroke-width="1.1" fill="none"/>',
          text(w + 30, 66, "f", 14, anchor="start", weight="700"), text(2 * w + 6, 66, "p", 14, anchor="end", weight="700")]
    f_hp = svg(2 * w + 20, 76, "".join(hp), "左：クレッシェンド（だんだん強く）の記号。右：ディミヌエンド（だんだん弱く）の記号")

    t_tempo = tbl(["速度標語", "読み", "もとの語の意味", "楽譜での指示"], [
        ["Grave", "グラーヴェ", "重い、重大な", "重々しく、遅く"],
        ["Largo", "ラルゴ", "幅の広い", "幅広く、遅く"],
        ["Lento", "レント", "遅い", "遅く"],
        ["Adagio", "アダージョ", "くつろいで（ad agio）", "ゆるやかに"],
        ["Andante", "アンダンテ", "歩いている（andare＝歩く、行く）", "歩くような速さで"],
        ["Moderato", "モデラート", "節度のある", "中ぐらいの速さで"],
        ["Allegretto", "アレグレット", "Allegro の縮小形", "やや速く"],
        ["Allegro", "アレグロ", "陽気な、快活な", "速く"],
        ["Vivace", "ヴィヴァーチェ", "生き生きとした", "活発に、速く"],
        ["Presto", "プレスト", "すばやい", "急速に"],
    ])
    t_chg = tbl(["用語", "意味"], [
        ["accelerando（accel.）", "だんだん速く"],
        ["ritardando（rit.）、rallentando（rall.）", "だんだん遅く"],
        ["a tempo", "もとの速さで"],
        ["Tempo I（tempo primo）", "最初の速さで"],
        ["più mosso / meno mosso", "今までより速く / 今までより遅く"],
        ["rubato", "速さを自由に伸び縮みさせて"],
        ["molto / poco / poco a poco", "非常に / 少し / 少しずつ"],
        ["ma non troppo", "しかし、はなはだしくなく（Allegro ma non troppo＝速く、しかし速すぎずに）"],
    ])
    t_dyn = tbl(["記号", "読み", "意味"], [
        ["ppp", "ピアニッシッシモ", "ピアニッシモよりさらに弱く"],
        ["pp", "ピアニッシモ", "とても弱く"],
        ["p", "ピアノ", "弱く"],
        ["mp", "メッゾ・ピアノ", "やや弱く"],
        ["mf", "メッゾ・フォルテ", "やや強く"],
        ["f", "フォルテ", "強く"],
        ["ff", "フォルティッシモ", "とても強く"],
        ["fff", "フォルティッシッシモ", "フォルティッシモよりさらに強く"],
        ["sf、sfz", "スフォルツァンド", "その音を特に強く"],
        ["fp", "フォルテピアノ", "強く、すぐ弱く"],
        ["crescendo（cresc.）", "クレシェンド", "だんだん強く"],
        ["diminuendo（dim.）、decrescendo（decresc.）", "ディミヌエンド、デクレシェンド", "だんだん弱く"],
    ])
    t_exp = tbl(["用語", "意味"], [
        ["cantabile", "歌うように"], ["dolce", "柔らかく、甘く"], ["espressivo（espress.）", "表情豊かに"],
        ["con brio", "生き生きと、活気をもって"], ["con fuoco", "火のように、激しく"], ["maestoso", "堂々と"],
        ["agitato", "せき立てるように、激しく"], ["grazioso", "優雅に"], ["scherzando", "おどけて"],
        ["sostenuto", "音の長さを十分に保って"], ["tranquillo", "静かに、落ち着いて"], ["sotto voce", "ひそやかに、声をひそめて"],
        ["legato", "音と音をなめらかにつないで"], ["staccato", "音を短く切って"], ["tenuto（ten.）", "音の長さを十分に保って"],
    ])
    body = f"""
{head_line(slug)}楽譜には音符のほかに、速さ・強さ・表情を指示する語や記号が書かれる。17世紀以降、これらの語はイタリア語で書く習慣が広まり、ほかの国の作曲家もイタリア語を使った。[（BBC Music Magazine）](https://www.classical-music.com/apple-news-ingest/what-does-allegro-mean-in-music) [（Britannica）](https://www.britannica.com/art/tempo-music)

## 要点

> 要点
> - 速度標語（Allegro、Andante など）は速さの目安と同時に曲の性格を示す。Allegro はもとは「陽気な」、Andante は「歩いている」という意味の語である。
> - 速度標語は数値を指定しない。数値で示すときはメトロノーム記号（♩＝60 など）を使う。
> - 強弱は p（弱く）と f（強く）を組み合わせた記号で示し、だんだん変えるときは cresc.・dim. やくさび形の記号を使う。

## 速度標語は性格も示す

速度標語の多くは、もとは速さそのものではなく、性格や動きを表すイタリア語の形容詞や分詞である。Allegro はイタリア語で「陽気な」「快活な」を意味し、楽譜では比較的速い速さを指示する。[（BBC Music Magazine）](https://www.classical-music.com/apple-news-ingest/what-does-allegro-mean-in-music) Andante は「歩く、行く」を意味する動詞 andare から来ている。そのため同じ Allegro でも、Allegro con brio（活気をもって）、Allegro maestoso（堂々と）のように性格の語を添えて、速さと表情を合わせて指示することが多い。

{t_tempo}
表の並びは遅いものから速いものへのおおよその順である。17世紀より前の音楽では速度標語はまれで、速さは基本の拍と、計量記譜の拍子と音価の関係で決まっていた。[（Britannica）](https://www.britannica.com/art/tempo-music)

## メトロノーム記号

メトロノームは、ヨハン・ネポムク・メルツェル（Johann Nepomuk Maelzel）が1815年から1816年にかけて製造したもので、オランダのディートリヒ・ヴィンケル（Dietrich Winkel）が考案した振り子の仕組みに手を加えたものだった。[（Britannica）](https://www.britannica.com/art/tempo-music) [（BBC Music Magazine）](https://www.classical-music.com/articles/who-invented-the-metronome) 楽譜の「M.M.」は「メルツェルのメトロノーム」の略と解されている。[（BBC Music Magazine）](https://www.classical-music.com/articles/who-invented-the-metronome)

メトロノーム記号は「音符＝数」の形で書き、1分間にその音符をいくつ数えるかを示す。♩＝60 なら4分音符が1秒に1つ、♩＝120 なら1秒に2つである。ベートーヴェンは1817年、それまでに書いた交響曲第1番から第8番のメトロノーム記号を、ライプツィヒの『一般音楽新聞』に発表した。[（G. Henle Verlag）](https://www.henle.de/media/59/80/94/1697725884/9802-1697725884-sync.pdf) [（BBC Music Magazine）](https://www.classical-music.com/articles/who-invented-the-metronome)

{f_mm}
## 速さの変化

{t_chg}
## 強弱記号

{t_dyn}
{f_hp}
## 発想と奏法の用語

曲や部分の表情、音の出し方を指示する語。速度標語に添えて書くことも多い。[（Classic FM）](https://www.classicfm.com/discover-music/musical-italian-terms/)

{t_exp}
{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "速度・強弱・発想の用語——Allegro は「陽気な」、メトロノーム記号、p と f",
               "速度標語（Grave から Presto まで）のもとのイタリア語の意味と、速さと同時に性格を示すこと、メルツェルのメトロノームとベートーヴェンの1817年のメトロノーム記号、速さの変化の用語、強弱記号、発想と奏法の用語を表で示す。",
               [SRC["cfm_allegro"], SRC["brit_tempo"], SRC["cfm_metro"], SRC["henle_b2"], SRC["classicfm_terms"], SRC["bravura"]], body)


# ================================================================ 13 移調楽器とスコア
TRANS = [
    ("ピッコロ", (8, "完全", True), "1オクターヴ上"),
    ("クラリネット（B♭管）", (2, "長", False), "長2度下"),
    ("クラリネット（A管）", (3, "短", False), "短3度下"),
    ("クラリネット（E♭管）", (3, "短", True), "短3度上"),
    ("バス・クラリネット（B♭管）", (9, "長", False), "長9度下"),
    ("イングリッシュ・ホルン", (5, "完全", False), "完全5度下"),
    ("ホルン（F管）", (5, "完全", False), "完全5度下"),
    ("トランペット（B♭管）", (2, "長", False), "長2度下"),
    ("ソプラノ・サクソフォーン（B♭管）", (2, "長", False), "長2度下"),
    ("アルト・サクソフォーン（E♭管）", (6, "長", False), "長6度下"),
    ("テナー・サクソフォーン（B♭管）", (9, "長", False), "長9度下"),
    ("バリトン・サクソフォーン（E♭管）", (13, "長", False), "長13度下"),
    ("コントラバス", (8, "完全", False), "1オクターヴ下"),
    ("ギター", (8, "完全", False), "1オクターヴ下"),
    ("コントラファゴット", (8, "完全", False), "1オクターヴ下"),
]


def sounding(p, t):
    n, q, up = t
    return transpose(p, n, q, up)


def written_key(concert_n, t):
    """実音の調（長調、調号 concert_n）→ 記譜の調の調号の数。記譜は実音と逆向きに移す"""
    n, q, up = t
    tonic = major_tonic(concert_n)
    w = transpose(tonic, n, q, not up)
    for k in range(-7, 8):
        mt = major_tonic(k)
        if mt.l == w.l and mt.a == w.a:
            return k, w
    return None, w


def page_score():
    slug = "score-reading-and-transposing-instruments"
    C4 = P.parse("C4")
    rows = []
    for name, t, lab in TRANS:
        s = sounding(C4, t)
        rows.append([name, lab, s.ja() + f"（{repr(s).replace('b', '♭')}）"])
    t_tr = tbl(["楽器", "実音は記譜より", "記譜の C4 が鳴る音"], rows)

    # 記譜と実音（B♭クラリネット、F管ホルン）
    def pair(t, cap, wnotes):
        wr = Ps(wnotes)
        snd = [sounding(p, t) for p in wr]
        r1 = note_row(wr, "g", labels=[p.ja() for p in wr], gap=16)
        r2 = note_row(snd, "g", labels=[p.ja() for p in snd], gap=16)
        h1 = r1[2]
        body = f'<g>{r1[0]}</g>' + text(6, h1 + 2, "", 1) + f'<g transform="translate(0 {h1})">{r2[0]}</g>'
        body += text(r1[1] - 4, 14, "記譜", 10, anchor="end", color=MUTE) + text(r1[1] - 4, h1 + 14, "実音", 10, anchor="end", color=MUTE)
        return svg(max(r1[1], r2[1]), h1 + r2[2], body, cap)
    f_cl = pair((2, "長", False), "B♭管クラリネット。上が楽譜に書く音（記譜音）、下が実際に鳴る音（実音）。実音は長2度下", "C4 D4 E4 F4 G4")
    f_hn = pair((5, "完全", False), "F管ホルン。実音は記譜より完全5度下", "C5 D5 E5 F5 G5")

    # 調の書き換えの例：実音ヘ長調（♭1）
    rows2 = []
    for name, t in [("クラリネット（B♭管）", (2, "長", False)), ("クラリネット（A管）", (3, "短", False)), ("アルト・サクソフォーン（E♭管）", (6, "長", False))]:
        for cn in (-1, -3, 2):
            k, w = written_key(cn, t)
            ct = major_tonic(cn)
            rows2.append([name, key_name_ja(ct), key_name_ja(w), ("なし" if k == 0 else ("♯" if k > 0 else "♭") + str(abs(k))) if k is not None else "—"])
    t_keys = tbl(["楽器", "実音の調", "パート譜の調", "パート譜の調号"], rows2)

    # スコアの並び
    groups = [("木管", ["フルート", "オーボエ", "クラリネット", "ファゴット"]),
              ("金管", ["ホルン", "トランペット", "トロンボーン", "テューバ"]),
              ("打楽器", ["ティンパニ", "そのほかの打楽器"]),
              ("", ["ハープ・鍵盤楽器"]),
              ("", ["独奏・独唱", "合唱"]),
              ("弦", ["第1ヴァイオリン", "第2ヴァイオリン", "ヴィオラ", "チェロ", "コントラバス"])]
    out, y = [], 8
    for g, items in groups:
        y0 = y
        for it in items:
            out.append(f'<line x1="176" x2="330" y1="{y + 9}" y2="{y + 9}" stroke="#C8C8CC" stroke-width="0.7"/>')
            out.append(text(66, y + 13, it, 11, anchor="start"))
            y += 20
        if g:
            out.append(f'<line x1="58" x2="58" y1="{y0 + 2}" y2="{y - 6}" stroke="{INK}" stroke-width="2"/>')
            out.append(text(50, (y0 + y) / 2 + 3, g, 10, anchor="end", color=MUTE))
        y += 8
    f_ord = svg(340, y, "".join(out), "管弦楽のスコアの段の並び（上から）。楽器群ごとに左端の括弧でまとめる")

    body = f"""
{head_line(slug)}管弦楽の総譜（スコア、score）は、すべての楽器のパートを縦にそろえて書いた楽譜である。スコアを読むには、段の並び方と、楽譜に書かれた音と実際に鳴る音が違う楽器（移調楽器）の扱いを知る必要がある。

## 要点

> 要点
> - スコアは上から木管・金管・打楽器・（ハープ・鍵盤）・独奏や合唱・弦の順に並ぶ。各楽器群の中ではおおむね高い楽器が上。
> - 移調楽器は、楽譜に書く音（記譜音）と実際に鳴る音（実音）が決まった音程だけずれる。B♭管の楽器で記譜のハを吹くと、実音は変ロ（長2度下）になる。
> - B♭管の楽器のパート譜は、実音より長2度高い調で書く。実音がヘ長調ならパート譜はト長調になる。

## スコアの段の並び

スコアの段は楽器群ごとにまとめ、上から木管楽器、金管楽器、打楽器、ハープや鍵盤楽器、独奏・独唱や合唱、弦楽器の順に並べる。各群の中は、おおむね音域の高い楽器から低い楽器の順だが、金管ではホルンをトランペットより上に書く。独奏協奏曲の独奏楽器や合唱は、弦楽器のすぐ上に置く。[（London College of Music Examinations）](https://lcme.uwl.ac.uk/media/pkqaf3bh/theory-of-music-information-booklet.pdf)

{f_ord}
ヴィオラはアルト記号で、チェロ・ファゴット・トロンボーンはヘ音記号を基本に、高い音域ではテノール記号でも書く（[五線と音部記号](/music/theory/staff-and-clefs/)）。

## 移調楽器

移調楽器では、楽器の「管の調」で、記譜のハを吹いたときに鳴る音を表す。B♭管なら記譜のハで変ロが、F管なら記譜のハでヘが、E♭管なら記譜のハで変ホが鳴る。下の表は、各楽器の移調の音程（Gotham ほかの教科書による）から、記譜の C4 が鳴る音を計算したものである。[（Introduction to Music Theory）](https://intmus.github.io/inttheory/12-reading-scores/a1-insttransandrange.html)

{t_tr}
{f_cl}
{f_hn}
### パート譜の調

移調楽器のパート譜は、実音の調から移調の音程だけ逆向きに移した調で書く。B♭管の楽器は実音が長2度下なので、パート譜は実音より長2度高い調になる。A管クラリネットは短3度高い調、E♭管のアルト・サクソフォーンは長6度高い調で書く。下の表は、実音の主音を移調して求めたパート譜の調である。

{t_keys}
## スコアを読む手順

1. 1ページ目の楽器名で、どの段が何の楽器か、移調楽器は何管かを確かめる。
2. 各段の音部記号と調号を確かめる。移調楽器の段には、ほかの段と違う調号が付く。
3. 旋律を受け持つ段を探し、弦の第1ヴァイオリンや木管の上の段から読む。
4. 和音は、低音（チェロとコントラバス、ファゴット）から根音と転回形を読み、上の段の音で和音の種類を確かめる。移調楽器の音は実音に直して数える。

{FONT_NOTE}

{nav(slug)}
"""
    write_page("theory", slug, "移調楽器とスコアの読み方——スコアの段の並び、記譜音と実音、パート譜の調",
               "管弦楽のスコアの段の並び（木管・金管・打楽器・弦）、移調楽器（B♭管・A管・E♭管のクラリネット、F管ホルン、サクソフォーン、オクターヴ移調の楽器）で記譜の C4 が鳴る音、パート譜の調の求め方、スコアを読む手順を、計算した表と譜例で示す。",
               [SRC["intmus_trans"], SRC["lcm"], SRC["omt_clef"], SRC["bravura"]], body)


# ================================================================ 目次
def page_guide():
    items = []
    summaries = {}
    import glob, yaml
    for s, n in ORDER:
        p = os.path.join(OUT, "music", "theory", s + ".md")
        raw = open(p, encoding="utf-8").read()
        fm = yaml.safe_load(raw.split("---")[1])
        summaries[s] = fm["summary"]
    groups = [("音を書き表す", ORDER[0:4]), ("音を組み立てる", ORDER[4:10]), ("曲を読む", ORDER[10:13])]
    body = """
楽典（がくてん）は、楽譜を読み書きするための約束ごとと、音の組み立ての基礎の理論をまとめたものをいう。この目次の頁は、前から順に読むと、前の頁で説明した語だけを使って次の頁を読めるように並べてある。各頁の譜例・鍵盤図・五度圏は、音の高さから五線上の位置を計算して描き、音程の半音数・調号・和音の構成音の表は、規則から計算して照合している。

## 要点

> 要点
> - 1〜4は楽譜の読み書き（音名、五線と音部記号、音価と拍子、音程）。
> - 5〜10は音の組み立て（音階、調と調号、和音、和声の機能と終止、非和声音、転調）。
> - 11〜13は曲を読むための知識（形式、速度・強弱・発想の用語、移調楽器とスコア）。

"""
    k = 0
    for g, lst in groups:
        body += f"## {g}\n\n"
        for s, n in lst:
            k += 1
            body += f"{k}. [{n}](/music/theory/{s}/)——{summaries[s]}\n"
            body = body.replace(f"{k}. [", f"{k}. [", 1)
        body += "\n"
    body += """## あわせて読む

- [楽典と理論の基礎——音名から総譜の読み方まで](/music/theory/music-theory-basics/)：上の13の項目を1頁にまとめた概要。
- [形式と概念](/music/concepts/)：ソナタ形式、フーガ、対位法、調性など、形式とジャンルの解説。
- [用語集](/music/glossary/)：音楽用語の短い説明。
- [音楽史の通史](/music/history/western-music-history-guide/)：時代ごとの様式と作曲家。
"""
    write_page("theory", "theory-guide", "楽典の目次——音名から和声、形式、スコアまで順に読む",
               "楽典の13の頁（音名と階名、五線と音部記号、音価と拍子、音程、音階、調と調号、和音、和声の機能と終止、非和声音、転調、楽曲の形式、速度・強弱・発想の用語、移調楽器とスコアの読み方）を、前から順に読めば理解できる順に並べた目次。",
               [SRC["omt_int"], SRC["omt_harm"], SRC["bravura"]], body,
               extra_fm="aliases: [\"楽典\", \"楽典の目次\"]\n")


if __name__ == "__main__":
    page_tempo()
    page_score()
    page_guide()
    print("ok")
