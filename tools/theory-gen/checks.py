"""楽典の表の検算。music.py の計算を、手で知っている値・別の計算方法と突き合わせる"""
from music import *

err = []


def ok(c, msg):
    if not c:
        err.append(msg)


C4 = P.parse("C4")
# 1. 音程：ハからの半音数（教科書の値）
known = {"完全1度": 0, "短2度": 1, "長2度": 2, "短3度": 3, "長3度": 4, "完全4度": 5, "増4度": 6, "減5度": 6, "完全5度": 7,
         "増5度": 8, "短6度": 8, "長6度": 9, "減7度": 9, "短7度": 10, "長7度": 11, "完全8度": 12, "増2度": 3, "減4度": 4, "増6度": 10, "減3度": 2}
for nm, s in known.items():
    m = re.match(r"(完全|長|短|増|減)(\d)度", nm)
    q = transpose(C4, int(m.group(2)), m.group(1))
    ok(q.midi - C4.midi == s, f"半音数 {nm}")
    ok(iname(C4, q) == nm, f"逆算 {nm} {q}")
# 半音数を幹音の差からも数える（別法：鍵盤を一つずつ数える）
for nm, s in known.items():
    m = re.match(r"(完全|長|短|増|減)(\d)度", nm)
    q = transpose(C4, int(m.group(2)), m.group(1))
    cnt = 0
    x = C4.midi
    while x < q.midi:
        x += 1
        cnt += 1
    ok(cnt == s, f"数え {nm}")
# 2. 転回：度数の和は9、長↔短・増↔減・完全↔完全、半音数の和は12
SW = {"長": "短", "短": "長", "増": "減", "減": "増", "完全": "完全"}
for root in ["C4", "D4", "E4", "F#4", "Bb4", "Ab4", "C#4"]:
    p = P.parse(root)
    for num in range(1, 9):
        for qual in (["完全", "増", "減"] if num in (1, 4, 5, 8) else ["長", "短", "増", "減"]):
            if num == 1 and qual == "減":
                continue
            try:
                q = transpose(p, num, qual)
            except AssertionError:
                continue  # 三重の変化記号になる組は除く
            up = P(p.l, p.a, p.o + 1)
            if q.dia > up.dia or (num == 8 and qual == "増"):
                continue
            n2, q2, s2 = interval(q, up)
            ok(num + n2 == 9, f"転回の度数 {p}{num}{qual}")
            ok(SW[qual] == q2, f"転回の質 {p} {num}{qual}→{n2}{q2}")
            ok((q.midi - p.midi) + s2 == 12, f"転回の半音 {p} {num}{qual}")
# 3. 調号：五度圏で求めた主音と、長音階を組んで出した調号の一致
exp_major = {0: "C", 1: "G", 2: "D", 3: "A", 4: "E", 5: "B", 6: "F#", 7: "C#", -1: "F", -2: "Bb", -3: "Eb", -4: "Ab", -5: "Db", -6: "Gb", -7: "Cb"}
exp_minor = {0: "A", 1: "E", 2: "B", 3: "F#", 4: "C#", 5: "G#", 6: "D#", 7: "A#", -1: "D", -2: "G", -3: "C", -4: "F", -5: "Bb", -6: "Eb", -7: "Ab"}
for n in range(-7, 8):
    t = major_tonic(n)
    ok(repr(t)[:-1] == exp_major[n], f"長調の主音 {n} {t}")
    sh, fl = signature_of(t)
    if n >= 0:
        ok(set(sh) == set(SHARP_ORDER[:n]) and not fl, f"♯の調号 {n} {sh}")
    else:
        ok(set(fl) == set(FLAT_ORDER[:-n]) and not sh, f"♭の調号 {n} {fl}")
    rel = transpose(t, 3, "短", up=False)
    ok(repr(rel)[:-1] == exp_minor[n], f"平行調 {n} {rel}")
    sh2, fl2 = signature_of(rel, NAT_MIN)
    ok(set(sh2) == set(sh) and set(fl2) == set(fl), f"短調の調号 {n}")
    # 属調＝調号が♯1つ多い（♭1つ少ない）、下属調＝その逆
    dom = transpose(t, 5, "完全")
    sub = transpose(t, 4, "完全")
    if n < 7:
        ok(repr(major_tonic(n + 1))[:-1] == repr(dom)[:-1], f"属調 {n}")
    if n > -7:
        ok(repr(major_tonic(n - 1))[:-1] == repr(sub)[:-1], f"下属調 {n}")
    # 主音の半音位置：n×7 mod 12
    ok((t.midi - 60) % 12 == (n * 7) % 12, f"五度圏の位置 {n}")
# 4. 和音の半音の型
pat = {"長三和音": [0, 4, 7], "短三和音": [0, 3, 7], "減三和音": [0, 3, 6], "増三和音": [0, 4, 8],
       "属七の和音": [0, 4, 7, 10], "長七の和音": [0, 4, 7, 11], "短七の和音": [0, 3, 7, 10], "減五短七の和音": [0, 3, 6, 10], "減七の和音": [0, 3, 6, 9]}
for root in ["C4", "D4", "F#4", "Bb3", "Eb4", "G#3", "Db4"]:
    for k, v in list(TRIADS.items()) + list(SEVENTHS.items()):
        ch = chord(P.parse(root), v)
        ok(chord_semis(ch) == pat[k], f"和音 {root} {k} {ch}")
        ok([x.dia - ch[0].dia for x in ch] == [0, 2, 4, 6][:len(ch)], f"三度の積み重ね {root} {k}")
        ok(triad_quality(ch) == k, f"和音の判定 {root} {k}")
# 5. 調の中の三和音の種類
maj = scale(C4, MAJOR)
ok([triad_quality(diatonic_triad(maj, d)) for d in range(1, 8)] == ["長三和音", "短三和音", "短三和音", "長三和音", "長三和音", "短三和音", "減三和音"], "長調の三和音")
ok([triad_quality(diatonic_triad(maj, d, True)) for d in range(1, 8)] == ["長七の和音", "短七の和音", "短七の和音", "長七の和音", "属七の和音", "短七の和音", "減五短七の和音"], "長調の七の和音")
hm = scale(P.parse("A3"), HAR_MIN)
ok([triad_quality(diatonic_triad(hm, d)) for d in range(1, 8)] == ["短三和音", "減三和音", "増三和音", "短三和音", "長三和音", "長三和音", "減三和音"], "和声的短音階の三和音")
ok(triad_quality(diatonic_triad(hm, 7, True)) == "減七の和音", "短調 VII7")
ok(triad_quality(diatonic_triad(hm, 5, True)) == "属七の和音", "短調 V7")
# 6. ドイツ音名
for s, d in {"Bb4": "B", "B4": "H", "Eb4": "Es", "Ab4": "As", "F#4": "Fis", "Cb4": "Ces", "Gb4": "Ges", "Db4": "Des", "Fb4": "Fes",
             "A#4": "Ais", "E#4": "Eis", "Bbb4": "Heses", "Ebb4": "Eses", "Abb4": "Ases", "C##4": "Cisis", "Dbb4": "Deses"}.items():
    ok(P.parse(s).de() == d, f"ドイツ音名 {s} {P.parse(s).de()}")
# 7. 音階
ok([repr(x) for x in scale(P.parse("A3"), MEL_MIN)] == ["A3", "B3", "C4", "D4", "E4", "F#4", "G#4", "A4"], "旋律的短音階")
ok([repr(x) for x in scale(P.parse("A3"), HAR_MIN)] == ["A3", "B3", "C4", "D4", "E4", "F4", "G#4", "A4"], "和声的短音階")
ok([repr(x) for x in scale(P.parse("Eb4"), MAJOR)] == ["Eb4", "F4", "G4", "Ab4", "Bb4", "C5", "D5", "Eb5"], "変ホ長調")
# 8. 移調楽器：記譜ハ→実音
for nm, (num, q, up), exp in [("B♭管クラリネット", (2, "長", False), "Bb3"), ("A管クラリネット", (3, "短", False), "A3"), ("F管ホルン", (5, "完全", False), "F3"),
                                ("E♭管アルト・サクソフォーン", (6, "長", False), "Eb3"), ("B♭管テナー・サクソフォーン", (9, "長", False), "Bb2"),
                                ("E♭管クラリネット", (3, "短", True), "Eb4"), ("D管トランペット", (2, "長", True), "D4"), ("イングリッシュ・ホルン", (5, "完全", False), "F3")]:
    ok(repr(transpose(C4, num, q, up)) == exp, f"移調 {nm}")
print("検算エラー", len(err))
for e in err:
    print(" ", e)
