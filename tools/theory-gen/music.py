"""楽典の計算と譜例 SVG（外部ライブラリなし。記号の字形は Bravura の輪郭を埋め込む）"""
import json, os, re, math

HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(HERE, "glyphs.json")))

LET = "CDEFGAB"
PCS = [0, 2, 4, 5, 7, 9, 11]
JA = "ハニホヘトイロ"
IT = ["ド", "レ", "ミ", "ファ", "ソ", "ラ", "シ"]
ITR = ["Do", "Re", "Mi", "Fa", "Sol", "La", "Si"]


class P:
    """音高：幹音 l（0=C..6=B）、変化 a（-2..2）、オクターヴ o（C4＝中央ハ）"""

    def __init__(self, l, a=0, o=4):
        self.l, self.a, self.o = l, a, o

    @classmethod
    def parse(cls, s):
        m = re.match(r"^([A-G])(##|#|bb|b|x)?(-?\d)$", s)
        assert m, s
        acc = {"": 0, None: 0, "#": 1, "##": 2, "x": 2, "b": -1, "bb": -2}[m.group(2)]
        return cls(LET.index(m.group(1)), acc, int(m.group(3)))

    @property
    def dia(self):
        return self.o * 7 + self.l

    @property
    def midi(self):
        return 12 * (self.o + 1) + PCS[self.l] + self.a

    def __repr__(self):
        return LET[self.l] + {0: "", 1: "#", 2: "x", -1: "b", -2: "bb"}[self.a] + str(self.o)

    def __eq__(self, o):
        return (self.l, self.a, self.o) == (o.l, o.a, o.o)

    def __hash__(self):
        return hash((self.l, self.a, self.o))

    def en(self):
        return LET[self.l] + {0: "", 1: "♯", 2: "𝄪", -1: "♭", -2: "𝄫"}[self.a]

    def ja(self):
        return {0: "", 1: "嬰", 2: "重嬰", -1: "変", -2: "重変"}[self.a] + JA[self.l]

    def de(self):
        b = "CDEFGAH"[self.l]
        if self.a == 0:
            return b
        if self.a > 0:
            return b + "is" * self.a
        # 変化：E→Es, A→As, H→B, 他は -es
        if self.l == 6:
            return "B" if self.a == -1 else "Heses"
        if self.l in (2, 5):
            return b + "s" + "es" * (-self.a - 1)
        return b + "es" * (-self.a)

    def it(self):
        return ITR[self.l] + {0: "", 1: " diesis", 2: " doppio diesis", -1: " bemolle", -2: " doppio bemolle"}[self.a]


def from_dia(dia, midi):
    """幹音の位置と半音の高さから音高をつくる"""
    o, l = divmod(dia, 7)
    p = P(l, 0, o)
    p.a = midi - p.midi
    assert -2 <= p.a <= 2, (dia, midi)
    return p


# ---------------------------------------------------------------- 音程
MAJ_BASE = {1: 0, 2: 2, 3: 4, 4: 5, 5: 7, 6: 9, 7: 11}
PERFECT = {1, 4, 5}


def interval(p, q):
    """p から q（上）への音程。(度数, 質, 半音数)"""
    n = q.dia - p.dia
    semis = q.midi - p.midi
    assert n >= 0
    num = n + 1
    simple = n % 7 + 1
    octs = n // 7
    d = semis - 12 * octs - MAJ_BASE[simple]
    if simple in PERFECT:
        qual = {0: "完全", 1: "増", -1: "減", 2: "重増", -2: "重減"}[d]
    else:
        qual = {0: "長", -1: "短", 1: "増", -2: "減", 2: "重増", -3: "重減"}[d]
    return num, qual, semis


def iname(p, q):
    num, qual, _ = interval(p, q)
    return f"{qual}{num}度"


def transpose(p, num, qual, up=True):
    """p を音程（度数・質）だけ移す"""
    n = num - 1
    simple = n % 7 + 1
    base = MAJ_BASE[simple] + 12 * (n // 7)
    if simple in PERFECT:
        d = {"完全": 0, "増": 1, "減": -1}[qual]
    else:
        d = {"長": 0, "短": -1, "増": 1, "減": -2}[qual]
    s = base + d
    if up:
        return from_dia(p.dia + n, p.midi + s)
    return from_dia(p.dia - n, p.midi - s)


# ---------------------------------------------------------------- 音階と調
MAJOR = [2, 2, 1, 2, 2, 2, 1]
NAT_MIN = [2, 1, 2, 2, 1, 2, 2]
HAR_MIN = [2, 1, 2, 2, 1, 3, 1]
MEL_MIN = [2, 1, 2, 2, 2, 2, 1]


def scale(tonic, steps):
    out = [tonic]
    for s in steps:
        last = out[-1]
        out.append(from_dia(last.dia + 1, last.midi + s))
    return out


SHARP_ORDER = "FCGDAEB"
FLAT_ORDER = "BEADGCF"


def major_tonic(n):
    """調号の数 n（正＝♯、負＝♭）の長調の主音（オクターヴは 4）"""
    p = P(0, 0, 4)
    for _ in range(abs(n)):
        p = transpose(p, 5, "完全", up=n > 0)
        if p.o != 4:
            p = P(p.l, p.a, 4)
    return p


def signature_of(tonic, steps=MAJOR):
    """音階から調号（変化の付いた音の集合）を求める"""
    sc = scale(tonic, steps)[:-1]
    sh = [LET[x.l] for x in sc if x.a == 1]
    fl = [LET[x.l] for x in sc if x.a == -1]
    assert not any(abs(x.a) > 1 for x in sc)
    assert not (sh and fl)
    return sh, fl


def key_name_ja(tonic, minor=False):
    return tonic.ja() + ("短調" if minor else "長調")


def key_name_de(tonic, minor=False):
    d = tonic.de()
    return (d.lower() + "-Moll") if minor else (d + "-Dur")


def key_name_en(tonic, minor=False):
    return tonic.en() + (" minor" if minor else " major")


# ---------------------------------------------------------------- 和音
TRIADS = {"長三和音": ("長", "完全"), "短三和音": ("短", "完全"), "減三和音": ("短", "減"), "増三和音": ("長", "増")}
SEVENTHS = {
    "属七の和音": ("長", "完全", "短"),
    "長七の和音": ("長", "完全", "長"),
    "短七の和音": ("短", "完全", "短"),
    "減五短七の和音": ("短", "減", "短"),
    "減七の和音": ("短", "減", "減"),
}


def chord(root, quals):
    out = [root, transpose(root, 3, quals[0]), transpose(root, 5, quals[1])]
    if len(quals) > 2:
        out.append(transpose(root, 7, quals[2]))
    return out


def chord_semis(ch):
    return [x.midi - ch[0].midi for x in ch]


def diatonic_triad(sc, deg, seventh=False):
    """音階 sc（8音）の deg 度（1..7）の上の三和音／七の和音"""
    tones = sc[:-1] * 3
    tones = [from_dia(x.dia + 7 * (i // 7), x.midi + 12 * (i // 7)) for i, x in enumerate(tones)]
    i = deg - 1
    ch = [tones[i], tones[i + 2], tones[i + 4]]
    if seventh:
        ch.append(tones[i + 6])
    return ch


def triad_quality(ch):
    s = tuple(chord_semis(ch))
    return {(0, 4, 7): "長三和音", (0, 3, 7): "短三和音", (0, 3, 6): "減三和音", (0, 4, 8): "増三和音",
            (0, 4, 7, 10): "属七の和音", (0, 4, 7, 11): "長七の和音", (0, 3, 7, 10): "短七の和音",
            (0, 3, 6, 10): "減五短七の和音", (0, 3, 6, 9): "減七の和音", (0, 3, 7, 11): "短三長七の和音",
            (0, 4, 8, 11): "増三長七の和音"}[s]


CODE_SUFFIX = {"長三和音": "", "短三和音": "m", "減三和音": "dim", "増三和音": "aug", "属七の和音": "7", "長七の和音": "M7",
               "短七の和音": "m7", "減五短七の和音": "m7(♭5)", "減七の和音": "dim7", "短三長七の和音": "mM7", "増三長七の和音": "augM7"}


def code_name(ch):
    return ch[0].en() + CODE_SUFFIX[triad_quality(ch)]


ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"]


# ================================================================ SVG
SP = 10.0  # 譜線の間隔（px）
SC = SP / 250.0
INK = "#1A1A1A"
MUTE = "#8A8A8E"
ACC = "#B08A3E"   # 強調（金）：音符・線・鍵盤の印。ブランド色
ACCT = "#886A30"  # 強調の文字（白地で比 5.06）


def glyph(name, x, y, color=INK, scale=1.0):
    s = SC * scale
    return f'<path d="{G[name]["d"]}" transform="translate({x:.2f} {y:.2f}) scale({s:.4f} {-s:.4f})" fill="{color}"/>'


def gw(name, scale=1.0):
    return G[name]["adv"] * SC * scale


CLEF_BOTTOM = {"g": P.parse("E4").dia, "f": P.parse("G2").dia, "alto": P.parse("F3").dia, "tenor": P.parse("D3").dia,
               "soprano": P.parse("C4").dia - 0}
# ソプラノ記号：第1線がハ（C4）
CLEF_BOTTOM["soprano"] = P.parse("C4").dia


def clef_glyph(clef, x, top):
    bottom = top + 4 * SP
    if clef == "g":
        return glyph("gClef", x, bottom - SP)  # 第2線
    if clef == "f":
        return glyph("fClef", x, bottom - 3 * SP)  # 第4線
    line = {"alto": 2, "tenor": 3, "soprano": 0}[clef]
    return glyph("cClef", x, bottom - line * SP)


class Staff:
    """1段の五線。x は左から右へ詰めていく"""

    def __init__(self, clef="g", top=20.0, x0=8.0, width=300.0, lines=True):
        self.clef, self.top, self.x0, self.width = clef, top, x0, width
        self.parts = []
        self.bottom = top + 4 * SP
        self.lines = lines

    def y_of(self, p):
        pos = p.dia - CLEF_BOTTOM[self.clef]
        return self.bottom - pos * SP / 2, pos

    def y_pos(self, pos):
        return self.bottom - pos * SP / 2

    def draw_lines(self):
        if not self.lines:
            return ""
        return "".join(f'<line x1="{self.x0:.1f}" x2="{self.x0 + self.width:.1f}" y1="{self.top + i * SP:.2f}" y2="{self.top + i * SP:.2f}" stroke="{INK}" stroke-width="0.9"/>'
                       for i in range(5))

    def clef_at(self, x):
        return clef_glyph(self.clef, x, self.top)

    def ledgers(self, x, pos, w):
        out = []
        ext = 0.4 * SP
        if pos <= -2:
            for q in range(-2, pos - 1, -2):
                y = self.y_pos(q)
                out.append(f'<line x1="{x - ext:.1f}" x2="{x + w + ext:.1f}" y1="{y:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="1.1"/>')
        if pos >= 10:
            for q in range(10, pos + 1, 2):
                y = self.y_pos(q)
                out.append(f'<line x1="{x - ext:.1f}" x2="{x + w + ext:.1f}" y1="{y:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="1.1"/>')
        return "".join(out)

    def acc_glyph(self, a, x, y, color=INK, natural=False):
        name = {1: "sharp", 2: "dsharp", -1: "flat", -2: "dflat"}.get(a)
        if natural:
            name = "natural"
        if not name:
            return "", 0
        return glyph(name, x, y, color), gw(name) + 0.25 * SP

    def note(self, p, x, kind="whole", color=INK, show_acc=True, stem=None, natural=False, dots=0):
        """音符1つ。戻り値：(svg, 右端の x)"""
        y, pos = self.y_of(p)
        out = []
        ax = x
        if show_acc and (p.a != 0 or natural):
            g_, w = self.acc_glyph(p.a, ax, y, color, natural=natural and p.a == 0)
            out.append(g_)
            ax += w
        head = {"whole": "nhWhole", "half": "nhHalf", "quarter": "nhBlack", "eighth": "nhBlack", "16th": "nhBlack"}[kind]
        hw = gw(head)
        out.append(self.ledgers(ax, pos, hw))
        out.append(glyph(head, ax, y, color))
        if kind != "whole":
            up = stem if stem is not None else pos < 4
            if up:
                sx = ax + hw - 0.06 * SP
                y2 = y - 3.5 * SP
                if pos <= -3:
                    y2 = min(y2, self.y_pos(4))
                out.append(f'<line x1="{sx:.2f}" x2="{sx:.2f}" y1="{y - 0.17 * SP:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="1.2"/>')
                if kind in ("eighth", "16th"):
                    out.append(glyph("flag8up" if kind == "eighth" else "flag16up", sx - 0.6, y2, color))
            else:
                sx = ax + 0.06 * SP
                y2 = y + 3.5 * SP
                if pos >= 11:
                    y2 = max(y2, self.y_pos(4))
                out.append(f'<line x1="{sx:.2f}" x2="{sx:.2f}" y1="{y + 0.17 * SP:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="1.2"/>')
                if kind == "eighth":
                    out.append(glyph("flag8down", sx - 0.6, y2, color))
        dx = ax + hw
        for i in range(dots):
            dy = y if pos % 2 else y - SP / 2  # 線上の音符の付点は上の間へ
            out.append(glyph("dot", dx + 0.3 * SP + i * 0.5 * SP, dy, color))
        if dots:
            dx += 0.3 * SP + dots * 0.5 * SP
        return "".join(out), dx

    def chord(self, ps, x, kind="whole", color=INK, colors=None):
        """和音（同じ符幹）。臨時記号は縦にずらす"""
        ps = sorted(ps, key=lambda p: p.dia)
        out = []
        accs = [p for p in ps if p.a != 0]
        # 臨時記号の列：上から順に、6度以内に重なるものは左へずらす
        cols = []
        for p in reversed(accs):
            yv, _ = self.y_of(p)
            placed = False
            for c in cols:
                if all(abs(self.y_of(q)[1] - self.y_of(p)[1]) >= 6 for q in c):
                    c.append(p)
                    placed = True
                    break
            if not placed:
                cols.append([p])
        accn = {1: "sharp", 2: "dsharp", -1: "flat", -2: "dflat"}
        cw = [max(gw(accn[p.a]) for p in c) + 0.25 * SP for c in cols]
        aw = sum(cw)
        for ci, c in enumerate(cols):
            cx = x + aw - sum(cw[:ci + 1])
            for p in c:
                yv, _ = self.y_of(p)
                col = (colors or {}).get(repr(p), color)
                g_, _ = self.acc_glyph(p.a, cx, yv, col)
                out.append(g_)
        hx = x + aw
        head = {"whole": "nhWhole", "half": "nhHalf", "quarter": "nhBlack"}[kind]
        hw = gw(head)
        # 2度で隣り合う音符は右へずらす
        prev = None
        right = hx + hw
        for p in ps:
            y, pos = self.y_of(p)
            off = 0
            if prev is not None and pos - prev[1] in (0, 1) and not prev[2]:
                off = hw - 0.5
            out.append(self.ledgers(hx + off, pos, hw))
            col = (colors or {}).get(repr(p), color)
            out.append(glyph(head, hx + off, y, col))
            prev = (p, pos, off != 0)
            right = max(right, hx + off + hw)
        if kind != "whole":
            ys = [self.y_of(p)[0] for p in ps]
            avg = sum(self.y_of(p)[1] for p in ps) / len(ps)
            if avg < 4:
                sx = hx + hw - 0.06 * SP
                out.append(f'<line x1="{sx:.2f}" x2="{sx:.2f}" y1="{max(ys):.2f}" y2="{min(ys) - 3.5 * SP:.2f}" stroke="{color}" stroke-width="1.2"/>')
            else:
                sx = hx + 0.06 * SP
                out.append(f'<line x1="{sx:.2f}" x2="{sx:.2f}" y1="{min(ys):.2f}" y2="{max(ys) + 3.5 * SP:.2f}" stroke="{color}" stroke-width="1.2"/>')
        return "".join(out), right

    def keysig(self, n, x, color=INK, extra=0.08):
        """調号。n 正＝♯、負＝♭"""
        out = []
        if self.clef == "g":
            shp = ["F5", "C5", "G5", "D5", "A4", "E5", "B4"]
            flp = ["B4", "E5", "A4", "D5", "G4", "C5", "F4"]
        elif self.clef == "f":
            shp = ["F3", "C3", "G3", "D3", "A2", "E3", "B2"]
            flp = ["B2", "E3", "A2", "D3", "G2", "C3", "F2"]
        elif self.clef == "alto":
            shp = ["F4", "C4", "G4", "D4", "A3", "E4", "B3"]
            flp = ["B3", "E4", "A3", "D4", "G3", "C4", "F3"]
        else:  # tenor：♯の2つ目以降の型が違う
            shp = ["F3", "C4", "G3", "D4", "A3", "E4", "B3"]
            flp = ["B3", "E4", "A3", "D4", "G3", "C4", "F3"]
        lst = shp if n > 0 else flp
        name = "sharp" if n > 0 else "flat"
        for i in range(abs(n)):
            y, _ = self.y_of(P.parse(lst[i]))
            out.append(glyph(name, x, y, color))
            x += gw(name) + extra * SP
        return "".join(out), x

    def timesig(self, num, den, x):
        y1 = self.top + SP
        y2 = self.top + 3 * SP
        out = []
        w = 0
        for i, (s, yy) in enumerate(((str(num), y1), (str(den), y2))):
            ww = sum(gw("t" + c) for c in s)
            w = max(w, ww)
        for s, yy in ((str(num), y1), (str(den), y2)):
            ww = sum(gw("t" + c) for c in s)
            xx = x + (w - ww) / 2
            for c in s:
                out.append(glyph("t" + c, xx, yy))
                xx += gw("t" + c)
        return "".join(out), x + w

    def barline(self, x, final=False):
        if final:
            return (f'<line x1="{x - 4:.1f}" x2="{x - 4:.1f}" y1="{self.top:.1f}" y2="{self.bottom:.1f}" stroke="{INK}" stroke-width="1"/>'
                    f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{self.top:.1f}" y2="{self.bottom:.1f}" stroke="{INK}" stroke-width="3"/>')
        return f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{self.top:.1f}" y2="{self.bottom:.1f}" stroke="{INK}" stroke-width="1"/>'


def text(x, y, s, size=11, anchor="middle", color=INK, weight="400"):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">{s}</text>'


def svg(w, h, body, label):
    lab = label.replace('"', "'")
    return (f'<figure class="gk-fig" style="margin:8px 0 20px">'
            f'<svg viewBox="0 0 {w:.0f} {h:.0f}" width="100%" role="img" aria-label="{lab}" style="display:block;height:auto;max-width:{int(w * 1.3)}px">'
            f'{body}</svg><figcaption style="font-size:12px;color:#6B6B6B;margin-top:6px;line-height:1.6">{label}</figcaption></figure>')


def note_row(ps, clef="g", kind="whole", labels=None, label_y=None, gap=34.0, colors=None, keysig=0, time=None,
             first=24.0, bars=None, final=True, top=24.0, show_acc=True, sublabels=None, width=None, x_start=8.0):
    """音符を横に並べた1段の譜例。戻り値：(svg 本体, 幅, 高さ)"""
    st = Staff(clef, top=top, x0=x_start)
    body = [st.clef_at(x_start + 6)]
    x = x_start + 6 + gw({"g": "gClef", "f": "fClef"}.get(clef, "cClef")) + 6
    if keysig:
        k, x = st.keysig(keysig, x)
        body.append(k)
        x += 6
    if time:
        t, x = st.timesig(time[0], time[1], x)
        body.append(t)
        x += 6
    x += first - 18
    xs = []
    for i, p in enumerate(ps):
        col = (colors or [None] * len(ps))[i] or INK
        if isinstance(p, (list, tuple)):
            s, r = st.chord(p, x, kind, col)
        else:
            sa = show_acc
            if keysig:
                ks = {L: (1 if keysig > 0 else -1) for L in (SHARP_ORDER[:keysig] if keysig > 0 else FLAT_ORDER[:-keysig])}
                if ks.get(LET[p.l], 0) == p.a:
                    sa = False
                elif p.a == 0 and LET[p.l] in ks:
                    s, r = st.note(p, x, kind, col, natural=True)
                    xs.append((x, r)); body.append(s); x = r + gap
                    if bars and i in bars:
                        body.append(st.barline(x - gap / 2))
                    continue
            s, r = st.note(p, x, kind, col, show_acc=sa)
        xs.append((x, r))
        body.append(s)
        x = r + gap
        if bars and i in bars:
            body.append(st.barline(x - gap / 2))
    end = x - gap + 16
    if width:
        end = max(end, width)
    st.width = end - x_start
    if final:
        body.append(st.barline(end, final=True))
    body.insert(0, st.draw_lines())
    h = st.bottom + 30
    ly = label_y or (st.bottom + 3.4 * SP)
    lowest = max([st.y_of(q)[0] for p in ps for q in (p if isinstance(p, (list, tuple)) else [p])] + [st.bottom])
    ly = max(ly, lowest + 2.6 * SP)
    if labels:
        for (a, b), lab in zip(xs, labels):
            if lab:
                body.append(text((a + b) / 2, ly, lab, 11))
        h = ly + 8
    if sublabels:
        for (a, b), lab in zip(xs, sublabels):
            if lab:
                body.append(text((a + b) / 2, ly + 15, lab, 10, color=MUTE))
        h = ly + 23
    highest = min([st.y_of(q)[0] for p in ps for q in (p if isinstance(p, (list, tuple)) else [p])] + [st.top])
    note_row.xs = xs
    note_row.staff = st
    out = "".join(body)
    if highest - 2.2 * SP < 4:
        sh = 4 - (highest - 2.2 * SP)
        out = f'<g transform="translate(0 {sh:.1f})">{out}</g>'
        h += sh
    return out, end + 6, h + 4, highest


def keyboard(x0, y0, start="C4", n_white=15, ww=22.0, wh=86.0, marks=None, labels=None, blabels=None, mark_color=ACC):
    """鍵盤。marks：印を付ける midi の集合／labels：白鍵の下の文字（midi→文字）"""
    s = P.parse(start)
    out = []
    whites = []
    p = P(s.l, 0, s.o)
    for i in range(n_white):
        whites.append(P(p.l, 0, p.o))
        p = from_dia(p.dia + 1, P((p.l + 1) % 7, 0, p.o + (1 if p.l == 6 else 0)).midi)
    marks = marks or {}
    for i, w in enumerate(whites):
        x = x0 + i * ww
        fill = "#fff"
        out.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{ww:.1f}" height="{wh:.1f}" fill="{fill}" stroke="{INK}" stroke-width="0.8"/>')
        if w.midi in marks:
            out.append(f'<circle cx="{x + ww / 2:.1f}" cy="{y0 + wh - 12:.1f}" r="5" fill="{marks[w.midi] or mark_color}"/>')
        if labels and w.midi in labels:
            out.append(text(x + ww / 2, y0 + wh + 15, labels[w.midi], 11))
    bw, bh = ww * 0.6, wh * 0.6
    for i, w in enumerate(whites[:-1]):
        if w.l in (0, 1, 3, 4, 5):
            x = x0 + (i + 1) * ww - bw / 2
            out.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{INK}"/>')
            m = w.midi + 1
            if m in marks:
                out.append(f'<circle cx="{x + bw / 2:.1f}" cy="{y0 + bh - 10:.1f}" r="4.2" fill="{marks[m] or "#fff"}"/>')
            if blabels and m in blabels:
                out.append(text(x + bw / 2, y0 - 6, blabels[m], 10))
    return "".join(out), x0 + n_white * ww, whites


def white_x(whites, x0, ww, midi):
    for i, w in enumerate(whites):
        if w.midi == midi:
            return x0 + i * ww + ww / 2
        if w.midi + 1 == midi and w.l in (0, 1, 3, 4, 5):
            return x0 + (i + 1) * ww
    raise KeyError(midi)


def rest(st, kind, x, color=INK):
    name = {"whole": "restWhole", "half": "restHalf", "quarter": "restQuarter", "eighth": "rest8", "16th": "rest16"}[kind]
    y = st.top + SP if kind == "whole" else st.top + 2 * SP
    return glyph(name, x, y, color), x + gw(name)


def tie(x1, x2, y, up=False, color=INK):
    d = -1 if up else 1
    h = 5
    return (f'<path d="M{x1:.1f} {y + d * 3:.1f} Q{(x1 + x2) / 2:.1f} {y + d * (3 + 2 * h):.1f} {x2:.1f} {y + d * 3:.1f} '
            f'Q{(x1 + x2) / 2:.1f} {y + d * (3 + 2 * h - 2):.1f} {x1:.1f} {y + d * 3:.1f}Z" fill="{color}"/>')


def beamed(st, ps, x, gap, color=INK, colors=None, beams=1):
    """符尾を上にした8分音符（16分）の連桁。戻り値 (svg, 右端, 各音のx)"""
    hw = gw("nhBlack")
    out, xs = [], []
    ys = [st.y_of(p)[0] for p in ps]
    top = min(ys) - 3.2 * SP
    for i, p in enumerate(ps):
        col = (colors or {}).get(i, color)
        s, r = st.note(p, x, "quarter", col, stem=True)
        # 符幹を連桁の高さにそろえる：note() の符幹を描き直す
        s = re.sub(r'<line x1="[^"]+" x2="[^"]+" y1="[^"]+" y2="[^"]+" stroke="[^"]+" stroke-width="1.2"/>', "", s)
        ax = r - hw
        sx = ax + hw - 0.06 * SP
        y = st.y_of(p)[0]
        s += f'<line x1="{sx:.2f}" x2="{sx:.2f}" y1="{y - 0.17 * SP:.2f}" y2="{top:.2f}" stroke="{col}" stroke-width="1.2"/>'
        out.append(s)
        xs.append((x, r, sx))
        x = r + gap
    x1, x2 = xs[0][2] - 0.6, xs[-1][2] + 0.6
    for b in range(beams):
        yb = top + b * 0.75 * SP
        out.append(f'<rect x="{x1:.2f}" y="{yb:.2f}" width="{x2 - x1:.2f}" height="{0.5 * SP:.2f}" fill="{color}"/>')
    return "".join(out), x - gap, xs


def grand(chords, labels=None, sublabels=None, gap=40.0, keysig=0, width=None, colors=None):
    """大譜表に4声の和音を並べる。chords：[(低い2声, 高い2声)]"""
    up = Staff("g", top=24)
    lo = Staff("f", top=24 + 4 * SP + 7 * SP)
    x0 = 8.0
    body = [f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="{up.top:.1f}" y2="{lo.bottom:.1f}" stroke="{INK}" stroke-width="1"/>',
            f'<line x1="{x0 - 4:.1f}" x2="{x0 - 4:.1f}" y1="{up.top:.1f}" y2="{lo.bottom:.1f}" stroke="{INK}" stroke-width="3"/>',
            up.clef_at(x0 + 6), lo.clef_at(x0 + 6)]
    x = x0 + 6 + gw("gClef") + 8
    if keysig:
        a, x1 = up.keysig(keysig, x)
        b, x2 = lo.keysig(keysig, x)
        body += [a, b]
        x = max(x1, x2) + 6
    x += 6
    xs = []
    for i, (l, u) in enumerate(chords):
        cols = (colors or [None] * len(chords))[i] or {}
        a, r1 = up.chord(u, x, "whole", colors=cols)
        b, r2 = lo.chord(l, x, "whole", colors=cols)
        body += [a, b]
        xs.append((x, max(r1, r2)))
        x = max(r1, r2) + gap
    end = x - gap + 14
    if width:
        end = max(end, width)
    up.width = lo.width = end - x0
    body.insert(0, up.draw_lines() + lo.draw_lines())
    body.append(f'<line x1="{end:.1f}" x2="{end:.1f}" y1="{up.top:.1f}" y2="{lo.bottom:.1f}" stroke="{INK}" stroke-width="1"/>')
    lowest = max([lo.y_of(p)[0] for l, u in chords for p in l] + [lo.bottom])
    ly = lowest + 2.6 * SP
    h = lo.bottom + 10
    rows = [r for r in (labels, sublabels) if r]
    for k, row in enumerate(rows):
        for (a, b), lab in zip(xs, row):
            if lab:
                body.append(text((a + b) / 2, ly + 15 * k, lab, 11, color=INK if k == 0 else INK))
        h = ly + 15 * k + 6
    grand.xs = xs
    return "".join(body), end + 6, h + 4
