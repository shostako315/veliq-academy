"""glyphs.json（譜例に埋め込む字形の輪郭）を Bravura から作り直す。

  music.py が読む glyphs.json を作る（リポジトリに入れてある。字形を足すときや作り直すときに使う）。
  字形は Steinberg Media Technologies の楽譜用フォント Bravura（SIL Open Font License 1.1）。
  フォントは npm の @vexflow-fonts/bravura（OFL-1.1）に入っている bravura.otf を使う。

    mkdir /tmp/bravura && cd /tmp/bravura && npm pack @vexflow-fonts/bravura@1.0.2 && tar xzf *.tgz
    pip install --break-system-packages fonttools
    python3 tools/theory-gen/make_glyphs.py /tmp/bravura/package/bravura.otf

  形式：{名前: {"d": SVG の path（フォントの単位。1000 で1em、五線の間隔は 250。y は上向き）, "adv": 送り幅}}
"""
import json, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

# music.py・theory*.py が使う名前 → SMuFL の符号位置
NAMES = {
    "gClef": 0xE050, "cClef": 0xE05C, "fClef": 0xE062,
    "t0": 0xE080, "t1": 0xE081, "t2": 0xE082, "t3": 0xE083, "t4": 0xE084,
    "t5": 0xE085, "t6": 0xE086, "t7": 0xE087, "t8": 0xE088, "t9": 0xE089,
    "tC": 0xE08A, "tCut": 0xE08B,
    "nhWhole": 0xE0A2, "nhHalf": 0xE0A3, "nhBlack": 0xE0A4,
    "dot": 0xE1E7,
    "flag8up": 0xE240, "flag8down": 0xE241, "flag16up": 0xE242,
    "flat": 0xE260, "natural": 0xE261, "sharp": 0xE262, "dsharp": 0xE263, "dflat": 0xE264,
    "restWhole": 0xE4E3, "restHalf": 0xE4E4, "restQuarter": 0xE4E5, "rest8": 0xE4E6, "rest16": 0xE4E7,
}


def main(font_path):
    f = TTFont(font_path)
    assert f["head"].unitsPerEm == 1000, f["head"].unitsPerEm
    cmap, gs, hmtx = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]
    out = {}
    for name, cp in NAMES.items():
        g = cmap[cp]
        pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
        gs[g].draw(pen)
        out[name] = {"d": pen.getCommands(), "adv": hmtx[g][0]}
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "glyphs.json")
    json.dump(out, open(dst, "w"), ensure_ascii=False, separators=(",", ":"))
    print(dst, len(out), "字形", os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main(sys.argv[1])
