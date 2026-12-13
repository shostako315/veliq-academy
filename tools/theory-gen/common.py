import os, sys
from music import *

OUT = os.environ.get("GK_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content")
UPD = "2026-12-08"
VIEW = "閲覧日 2026-12-08"

ORDER = [
    ("note-names", "音名と階名"),
    ("staff-and-clefs", "五線と音部記号"),
    ("note-values-and-meter", "音価と拍子"),
    ("intervals", "音程"),
    ("scales", "音階"),
    ("keys-and-key-signatures", "調と調号"),
    ("chords", "和音"),
    ("harmonic-function-and-cadences", "和声の機能と終止"),
    ("non-chord-tones", "非和声音"),
    ("modulation", "転調"),
    ("musical-forms", "楽曲の形式"),
    ("tempo-dynamics-expression", "速度・強弱・発想の用語"),
    ("score-reading-and-transposing-instruments", "移調楽器とスコアの読み方"),
]
GUIDE = "/music/theory/theory-guide/"
FONT_NOTE = "譜例の音符と記号の字形は、Steinberg Media Technologies の楽譜用フォント Bravura（SIL Open Font License 1.1）の輪郭を用いた。"

SRC = {
    "omt_int": "Open Music Theory（Gotham ほか編、VIVA Pressbooks）「Intervals」 https://viva.pressbooks.pub/openmusictheory/chapter/intervals/ " + VIEW,
    "omt_clef": "Open Music Theory「Clefs」 https://viva.pressbooks.pub/openmusictheory/chapter/clefs/ " + VIEW,
    "omt_simple": "Open Music Theory「Simple Meter and Time Signatures」 https://viva.pressbooks.pub/openmusictheory/chapter/simple-meter-and-time-signatures/ " + VIEW,
    "omt_comp": "Open Music Theory「Compound Meters and Time Signatures」 https://viva.pressbooks.pub/openmusictheory/chapter/compound-meters-and-time-signatures/ " + VIEW,
    "omt_minor": "Open Music Theory「Minor Scales, Scale Degrees, and Key Signatures」 https://viva.pressbooks.pub/openmusictheory/chapter/minor-scales/ " + VIEW,
    "omt_keysig": "Open Music Theory 第1版（LibreTexts）「Key Signatures」 https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_1e_(Wharton_and_Shaffer_Eds)/01%3A_Fundamentals/1.10%3A_Key_Signatures " + VIEW,
    "omt_inv": "Open Music Theory「Inversion and Figured Bass」 https://viva.pressbooks.pub/openmusictheory/chapter/inversion/ " + VIEW,
    "omt_harm": "Open Music Theory「Introduction to Harmony, Cadences, and Phrase Endings」 https://viva.pressbooks.pub/openmusictheory/chapter/intro-to-harmony/ " + VIEW,
    "omt_emb": "Open Music Theory「Embellishing Tones」 https://viva.pressbooks.pub/openmusictheory/chapter/embellishing-tones/ " + VIEW,
    "omt_mod": "Open Music Theory「Extended Tonicization and Modulation to Closely Related Keys」 https://viva.pressbooks.pub/openmusictheory/chapter/extended-tonicization-and-modulation-to-closely-related-keys/ " + VIEW,
    "omt_binary": "Open Music Theory「Binary Form」 https://viva.pressbooks.pub/openmusictheory/chapter/binary-form/ " + VIEW,
    "omt_rondo": "Open Music Theory「Rondo」 https://viva.pressbooks.pub/openmusictheory/chapter/rondo/ " + VIEW,
    "cad_hms": "Harmony and Musicianship with Solfège（Pressbooks）「Authentic, Half, Plagal, and Deceptive Cadences」 https://pressbooks.pub/harmonyandmusicianshipwithsolfege/chapter/authentic-half-plagal-and-deceptive-cadences " + VIEW,
    "brit_cof": "Encyclopædia Britannica「circle of fifths」 https://britannica.com/art/circle-of-fifths " + VIEW,
    "brit_tempo": "Encyclopædia Britannica「tempo (music)」 https://www.britannica.com/art/tempo-music " + VIEW,
    "brit_cad": "Encyclopædia Britannica「cadence (music)」 https://www.britannica.com/art/cadence-music 閲覧日 2026-10-29",
    "brit_mode": "Encyclopædia Britannica「Mode: Plainchant」 https://www.britannica.com/art/mode-music/Plainchant 閲覧日 2026-11-04",
    "yale_glarean": "Yale University Library, Music Library exhibit「Glarean, Dodekachordon」 https://musiclib-exhibits.library.yale.edu/exhibits/histories/dodekachordon.html 閲覧日 2026-11-04",
    "brit_forms": "Encyclopædia Britannica「binary form」 https://www.britannica.com/art/binary-form 、「rondo」 https://www.britannica.com/art/rondo 、「sonata form」 https://www.britannica.com/art/sonata-form 、「fugue」 https://www.britannica.com/art/fugue 閲覧日 2026-10-29",
    "brit_fugue": "Encyclopædia Britannica「Fugue: Elements of the fugue」 https://britannica.com/art/fugue/Elements-of-the-fugue 閲覧日 2026-11-04",
    "hepokoski": "James Hepokoski and Warren Darcy『Elements of Sonata Theory』Oxford University Press, 2006, 第2章「Sonata Form as a Whole」 https://www.some.ox.ac.uk/wp-content/uploads/2020/08/31.-Hepokoski-and-Darcy-2006-Sonata-form-as-a-whole.pdf 閲覧日 2026-11-04",
    "riemann": "Gran enciclopèdia de la música（Enciclopèdia.cat）「funció」 https://www.enciclopedia.cat/EC-GEM-2678 閲覧日 2026-11-04",
    "kotobank_onmei": "コトバンク「音名」（デジタル大辞泉、日本大百科全書ほか） https://kotobank.jp/word/%E9%9F%B3%E5%90%8D-42039 閲覧日 2026-11-04",
    "cfm_allegro": "BBC Music Magazine（classical-music.com）「What does allegro mean in music?」 https://www.classical-music.com/apple-news-ingest/what-does-allegro-mean-in-music " + VIEW,
    "cfm_metro": "BBC Music Magazine（classical-music.com）「Who invented the metronome?」 https://www.classical-music.com/articles/who-invented-the-metronome " + VIEW,
    "classicfm_terms": "Classic FM「Musical terms: A glossary of useful terminology」 https://www.classicfm.com/discover-music/musical-italian-terms/ 閲覧日 2026-10-29",
    "henle_b2": "G. Henle Verlag, Beethoven, Symphony no. 2 op. 36（HN 9802）序文 https://www.henle.de/media/59/80/94/1697725884/9802-1697725884-sync.pdf 閲覧日 2026-10-29",
    "intmus_trans": "Mark Gotham ほか『Introduction to Music Theory』（intmus.github.io）「Instrumental Transpositions and Ranges」 https://intmus.github.io/inttheory/12-reading-scores/a1-insttransandrange.html " + VIEW,
    "lcm": "London College of Music Examinations（University of West London）「Theory of Music Information Booklet」2015年 https://lcme.uwl.ac.uk/media/pkqaf3bh/theory-of-music-information-booklet.pdf 閲覧日 2026-10-29",
    "mit_int": "MIT OpenCourseWare, 21M.301 Harmony and Counterpoint I（2005年春学期）講義資料「Intervals」 https://www.ocw.mit.edu/courses/21m-301-harmony-and-counterpoint-i-spring-2005/e8719c712f83b7e2ec647e1d0b0148a8_intervals_real.pdf " + VIEW,
    "bravura": "Steinberg Media Technologies「Bravura」（SMuFL 準拠の楽譜用フォント、SIL Open Font License 1.1） https://github.com/steinbergmedia/bravura " + VIEW,
}


def fig(res, label):
    b, w, h = res[0], res[1], res[2]
    return svg(w, h, b, label)


def tbl(head, rows):
    out = "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n"
    for r in rows:
        out += "| " + " | ".join(str(c) for c in r) + " |\n"
    return out


def nav(slug):
    i = [s for s, _ in ORDER].index(slug)
    parts = []
    if i > 0:
        parts.append(f"前：[{ORDER[i - 1][1]}](/music/theory/{ORDER[i - 1][0]}/)")
    if i + 1 < len(ORDER):
        parts.append(f"次：[{ORDER[i + 1][1]}](/music/theory/{ORDER[i + 1][0]}/)")
    parts.append(f"[楽典の目次]({GUIDE})")
    return "　／　".join(parts)


def head_line(slug):
    i = [s for s, _ in ORDER].index(slug)
    return f"[楽典の目次]({GUIDE})の{i + 1}番目の頁。"


def write_page(section, slug, title, summary, sources, body, extra_fm=""):
    os.makedirs(os.path.join(OUT, "music", section), exist_ok=True)
    srcs = "".join("  - '" + s.replace("'", "''") + "'\n" for s in sources)
    md = f"---\ntitle: {title}\nslug: {slug}\nsection: {section}\nsummary: {summary}\nupdated: {UPD}\n{extra_fm}sources:\n{srcs}---\n\n{body.strip()}\n"
    # 図（figure）は空行を含めず1行に。Markdown は前後の空行で HTML の塊として扱う
    p = os.path.join(OUT, "music", section, slug + ".md")
    open(p, "w", encoding="utf-8").write(md)
    return p


def P_(s):
    return P.parse(s)


def Ps(s):
    return [P.parse(x) for x in s.split()]
