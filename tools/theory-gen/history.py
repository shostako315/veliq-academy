from common import *

V_ = VIEW
HS = {
    "ring": "Encyclopædia Britannica「Der Ring des Nibelungen」 https://www.britannica.com/topic/Der-Ring-des-Nibelungen 閲覧日 2026-11-03",
    "wagner_last": "Encyclopædia Britannica「Richard Wagner – Last years in Bayreuth」 https://www.britannica.com/biography/Richard-Wagner-German-composer/Last-years-in-Bayreuth 閲覧日 2026-11-03",
    "brahms_mat": "Encyclopædia Britannica「Johannes Brahms – Maturity and fame」 https://www.britannica.com/biography/Johannes-Brahms/Maturity-and-fame 閲覧日 2026-11-03",
    "mahler": "Encyclopædia Britannica「Gustav Mahler summary」 https://www.britannica.com/summary/Gustav-Mahler 閲覧日 2026-11-03",
    "gutmann": "Gustav Mahler Foundation「Emil Gutmann (1877-1938)」 https://mahlerfoundation.org/mahler/contemporaries/emil-gutmann/ 閲覧日 2026-11-03",
    "strauss": "Encyclopædia Britannica「Richard Strauss summary」 https://www.britannica.com/summary/Richard-Strauss 閲覧日 2026-11-03",
    "verismo": "Encyclopædia Britannica「verismo」 https://www.britannica.com/art/verismo 閲覧日 2026-11-03",
    "five": "Encyclopædia Britannica「The Five」 https://www.britannica.com/topic/The-Five 閲覧日 2026-11-04",
    "rubinstein": "Tchaikovsky Research「Anton Rubinstein」 https://en.tchaikovsky-research.net/pages/Anton 閲覧日 2026-10-30",
    "tch6": "Boston Symphony Orchestra「Tchaikovsky: Symphony No. 6, Pathétique」 https://www.bso.org/works/tchaikovsky-symphony-no-6 閲覧日 2026-11-04",
    "tristan": "Boston Symphony Orchestra「Prelude and Liebestod from Tristan und Isolde」 https://www.bso.org/works/wagner-prelude-and-liebestod-from-tristan-und-isolde 閲覧日 2026-11-07",
    "bruckner7": "Robin Golding, essay on Bruckner Symphony No. 7（abruckner.com） https://www.abruckner.com/down/articles/articlesEnglish/goldingrobinessayo/golding_b7.pdf 閲覧日 2026-11-07",
    "donjuan": "Konzerthaus Berlin, Programmheft 2./3. September 2022（R. シュトラウス《ドン・ファン》） https://www.konzerthaus.de/media/filer_public/2e/15/2e15d74a-dbe9-46d0-8b8d-cb94f75d2472/220902-g27-web.pdf 閲覧日 2026-11-08",
    "dvorak9": "Steven Ledbetter「Dvořák: Symphony No. 9 in E minor, Opus 95, From the New World」Aspen Music Festival and School https://www.aspenmusicfestival.com/program_notes/view/dvoak-symphony-no.-9-in-e-minor-opus-95-from-the-new-world 閲覧日 2026-11-07",
    "brahms1": "Robert Pascall, Preface. Johannes Brahms, Symphonie Nr. 1 c-moll op. 68, G. Henle Verlag HN 9851 https://www.henle.de/media/97/5d/49/1690899702/9851-1690899702-sync.pdf 閲覧日 2026-10-29",
    "verdi": "Encyclopedia.com（Baker's Biographical Dictionary of Musicians）「Verdi, Giuseppe」 https://encyclopedia.com/arts/dictionaries-thesauruses-pictures-and-press-releases/verdi-giuseppe-fortunino-francesco-0 閲覧日 2026-11-04",
    "admv": "James Deaville et al.「Tabular History of the Allgemeiner Deutscher Musikverein (1859–1937)」Carleton University https://www3.carleton.ca/admv/tabular.html 閲覧日 2026-10-30",
}


def page_late_romantic():
    t_works = tbl(["年", "作品", "初演の場所", "作曲家"], [
        ["1865", "[《トリスタンとイゾルデ》](/music/works/wagner-tristan/)", "ミュンヘン、宮廷・国民劇場", "[ワーグナー](/music/composers/wagner/)"],
        ["1876", "[《ニーベルングの指環》](/music/works/wagner-ring-walkure/)全4部", "バイロイト祝祭劇場", "ワーグナー"],
        ["1876", "[交響曲第1番](/music/works/brahms-sym1/)", "カールスルーエ", "[ブラームス](/music/composers/brahms/)"],
        ["1884", "[交響曲第7番](/music/works/bruckner-sym7/)", "ライプツィヒ", "[ブルックナー](/music/composers/bruckner/)"],
        ["1887", "[《オテロ》](/music/works/verdi-otello/)", "ミラノ、スカラ座", "[ヴェルディ](/music/composers/verdi/)"],
        ["1889", "[《ドン・ファン》](/music/works/strauss-r-don-juan/)", "ヴァイマル", "[R. シュトラウス](/music/composers/strauss-r/)"],
        ["1889", "[交響曲第1番](/music/works/mahler-symphony-1/)", "ブダペスト", "[マーラー](/music/composers/mahler/)"],
        ["1893", "[交響曲第6番《悲愴》](/music/works/tchaikovsky-symphony-6/)", "サンクトペテルブルク", "[チャイコフスキー](/music/composers/tchaikovsky/)"],
        ["1893", "[交響曲第9番《新世界より》](/music/works/dvorak-sym9/)", "ニューヨーク", "[ドヴォルザーク](/music/composers/dvorak/)"],
        ["1896", "[《ラ・ボエーム》](/music/works/puccini-boheme/)", "トリノ、レージョ劇場", "[プッチーニ](/music/composers/puccini/)"],
        ["1910", "交響曲第8番", "ミュンヘン", "マーラー"],
        ["1911", "[《ばらの騎士》](/music/works/strauss-rosenkavalier/)", "ドレスデン", "R. シュトラウス"],
    ])
    body = f"""
19世紀の後半から20世紀の初めにかけて、ワーグナーとリストの影響のもとで和声と管弦楽が拡大し、交響曲・楽劇・交響詩が大きくなった時期を、後期ロマン派と呼ぶことが多い。この頁では、[ロマン派の幕開け](/music/history/early-romantics/)（1820〜40年代）に続く時期として、1850年代から第一次世界大戦の前までを扱う。各作曲家と作品の詳細は、リンク先の記事にある。

## 要点

> 要点
> - 劇場と演奏会の制度が大きくなった。ワーグナーは自作のためにバイロイトに劇場を建て、1876年に《ニーベルングの指環》4部を続けて上演した。
> - 和声は半音階の動きを増し、主題を担う短い動機（ライトモティーフ）が劇と交響曲の両方で使われた。
> - 交響曲の伝統を守る側（ブラームス）と、標題音楽と楽劇を進める側（リスト、ワーグナー）が、批評の上で対立した。
> - 各国では自国の題材による音楽（国民楽派）が、イタリアでは日常の人物を描くヴェリズモのオペラが生まれた。

## 社会と制度

### 劇場と音楽祭

ワーグナーは自作の上演のための劇場をバイロイトに建てた。定礎は1872年で、資金はドイツ各地の演奏会と、バイエルン王ルートヴィヒ2世の援助で集めた。1876年8月13・14・16・17日に、《ニーベルングの指環》の4部が続けて上演された。[（Britannica）](https://www.britannica.com/topic/Der-Ring-des-Nibelungen) [（Britannica）](https://www.britannica.com/biography/Richard-Wagner-German-composer/Last-years-in-Bayreuth)

### 批評と協会

リストとワーグナーを支持する批評家ブレンデルらは、雑誌のほかに作曲家の協会と音楽祭を組織し、全ドイツ音楽協会（Allgemeiner Deutscher Musikverein）を1859年から1861年にかけて設立した。[（Carleton University）](https://www3.carleton.ca/admv/tabular.html) ブラームスはバッハ、ベートーヴェンと並ぶ「3つのB」に数えられる一方、リストとワーグナーの支持者からは古いとみなされた。[（Britannica）](https://www.britannica.com/biography/Johannes-Brahms/Maturity-and-fame) この論争の経緯は[ロマン派の音楽](/music/history/romantic-era-music/)と[ワーグナーとブラームス](/music/history/wagner-and-brahms/)にある。

### 音楽院と指揮者

ロシアでは、アントン・ルビンシテインが1859年にロシア音楽協会を、1862年にサンクトペテルブルク音楽院を設立し、チャイコフスキーはその最初の学生の一人だった。[（Tchaikovsky Research）](https://en.tchaikovsky-research.net/pages/Anton) 同じころ、音楽院の外ではバラキレフのまわりに集まった5人（「力強い一団」）がロシアの題材による作品を書いた。[（Britannica）](https://www.britannica.com/topic/The-Five)

指揮が専門の職業になったのもこの時期である。マーラーは1897年にウィーンの宮廷歌劇場の監督となり、1908年にニューヨークのメトロポリタン歌劇場へ移った。[（Britannica）](https://www.britannica.com/summary/Gustav-Mahler) R. シュトラウスは1885年、マイニンゲンの宮廷楽団でハンス・フォン・ビューローの後任となった。[（Britannica）](https://www.britannica.com/summary/Richard-Strauss) 2人とも、指揮者として働きながら作曲した（[マーラーとR.シュトラウス](/music/history/mahler-and-strauss/)）。

## 様式・形式・楽器

### 和声とライトモティーフ

《ニーベルングの指環》では、くり返し現れる短い旋律の断片が人物・物・感情を担い、文脈によって意味を変える。これをライトモティーフ（示導動機）という。[（Britannica）](https://www.britannica.com/topic/Der-Ring-des-Nibelungen) 《トリスタンとイゾルデ》は1857年から1859年にかけて作曲され、1865年6月10日にミュンヘンでビューローの指揮により初演された。[（Boston Symphony Orchestra）](https://www.bso.org/works/wagner-prelude-and-liebestod-from-tristan-und-isolde)

### 交響曲と交響詩

ブラームスは4つの交響曲を1876年から1885年までに書き、第1番は1876年11月4日にカールスルーエで初演された。[（G. Henle Verlag）](https://www.henle.de/media/97/5d/49/1690899702/9851-1690899702-sync.pdf) ブルックナーの交響曲第7番は1884年12月30日にライプツィヒでアルトゥール・ニキシュの指揮により初演された。[（abruckner.com）](https://www.abruckner.com/down/articles/articlesEnglish/goldingrobinessayo/golding_b7.pdf)

リストが名付けた交響詩（標題をもつ単一楽章の管弦楽曲）は、R. シュトラウスに受け継がれた。《ドン・ファン》は1889年11月11日にヴァイマルで作曲者の指揮で初演された。[（Konzerthaus Berlin）](https://www.konzerthaus.de/media/filer_public/2e/15/2e15d74a-dbe9-46d0-8b8d-cb94f75d2472/220902-g27-web.pdf)

### 大編成

マーラーの作品は大きな管弦楽に合唱と独唱を加えることが多い。交響曲第8番は1910年9月12日にミュンヘンで初演され、《千人の交響曲》の名は初演の興行主エミール・グートマンが宣伝のために付けたもので、マーラーはこの名を好まなかった。[（Gustav Mahler Foundation）](https://mahlerfoundation.org/mahler/contemporaries/emil-gutmann/)

### 国民楽派とヴェリズモ

ロシア・ボヘミア・北欧では、自国の歴史・風景・劇・舞曲を題材にした作品が書かれた（[国民楽派](/music/history/national-schools/)）。ドヴォルザークはニューヨークのナショナル音楽院の院長だった時期に交響曲第9番《新世界より》を書き、1893年12月にニューヨークで初演された。[（Aspen Music Festival and School）](https://www.aspenmusicfestival.com/program_notes/view/dvoak-symphony-no.-9-in-e-minor-opus-95-from-the-new-world) チャイコフスキーの交響曲第6番は1893年10月28日にサンクトペテルブルクで作曲者の指揮により初演され、作曲者はその9日後に没した。[（Boston Symphony Orchestra）](https://www.bso.org/works/tchaikovsky-symphony-no-6)

イタリアでは、ヴェルディが1887年に《オテロ》、1893年に《ファルスタッフ》をミラノのスカラ座で初演した。[（Encyclopedia.com）](https://encyclopedia.com/arts/dictionaries-thesauruses-pictures-and-press-releases/verdi-giuseppe-fortunino-francesco-0) 1890年代には、日常の人物を劇的で時に暴力的な筋で描くヴェリズモ（verismo）のオペラが現れ、マスカーニ、レオンカヴァッロ、プッチーニがその流れの中で書いた。[（Britannica）](https://www.britannica.com/art/verismo) 詳しくは[イタリア・オペラの名作](/music/history/italian-opera/)にある。

## 主な作品

初演の年の順。リンク先に作品ごとの記事がある。

{t_works}
## 前後の時代とのつながり

- 前：シューベルト、メンデルスゾーン、シューマン、ベルリオーズの時代（[ロマン派の幕開け](/music/history/early-romantics/)）に、歌曲・ピアノ小品・標題交響曲が書かれ、批評の雑誌が生まれた。後期ロマン派の論争は、この時代の雑誌と批評の上で始まった。
- 後：R. シュトラウスとスクリャービンの和声の拡大から、シェーンベルクの無調と十二音技法へ進む流れと、ドビュッシーの新しい和声の流れが20世紀を開いた（[20世紀の音楽](/music/history/twentieth-century-music/)、[ドビュッシーとラヴェル](/music/history/debussy-and-ravel/)）。

## よくある質問

### 後期ロマン派はいつからいつまでか

決まった年はない。この頁では、ワーグナーの楽劇とリストの交響詩が広まった1850年代から、マーラーが没し《ばらの騎士》が初演された1911年ごろまでを扱った。時代の区分の一覧は[時代](/music/eras/)にある。

### ライトモティーフとは何か

人物・物・感情などに結び付けた短い旋律の断片で、劇の中でくり返し現れ、文脈によって意味を変える。ワーグナーの《ニーベルングの指環》で体系的に使われた。
"""
    srcs = [HS[k] for k in ["ring", "wagner_last", "admv", "brahms_mat", "rubinstein", "five", "mahler", "strauss", "tristan", "brahms1", "bruckner7", "donjuan", "gutmann", "dvorak9", "tch6", "verdi", "verismo"]]
    write_page("history", "late-romantic-music", "後期ロマン派——バイロイト、交響曲と交響詩、大編成、国民楽派とヴェリズモ",
               "1850年代から第一次世界大戦の前までの音楽を、バイロイト祝祭劇場と全ドイツ音楽協会、ロシアの音楽院と専門職としての指揮者という制度、ライトモティーフと半音階の和声、ブラームスとブルックナーの交響曲、R. シュトラウスの交響詩、マーラーの大編成、国民楽派とヴェリズモの面から整理し、主な作品の初演を表にまとめる。",
               srcs, body, extra_fm="era: romantic\naliases: [\"後期ロマン派\"]\n")


JP = {
    "msdf": "海上自衛隊東京音楽隊「国歌『君が代』について」 https://www.mod.go.jp/msdf/tokyoband/kimigayo.html " + V_,
    "kagoshima": "鹿児島県 広報資料（平成30年度、薩摩バンド） https://www.pref.kagoshima.jp/kohokocho/kouhoushi/kohosi/gurakago/h30/documents/69671_20190204102128-1.pdf " + V_,
    "fenton": "Cambridge University Press『Britain and Japan: Biographical Portraits, Vol. IX』「John William Fenton (1831–1890) and the Japanese National Anthem, Kimigayo」 https://www.cambridge.org/core/books/britain-japan-biographical-portraits-vol-ix/john-william-fenton-18311890-and-the-japanese-national-anthem-kimigayo/48E0966008109E82779039A0F445571D " + V_,
    "geidai016": "東京芸術大学百年史編集委員会『東京芸術大学百年史 東京音楽学校篇 第1巻』（音楽取調掛の設置、メーソンとの契約） https://archives.geidai.ac.jp/files/y100/100yh_mus01_016.pdf " + V_,
    "geidai076": "『東京芸術大学百年史 東京音楽学校篇 第1巻』（東京音楽学校への改称、伊澤校長の退官） https://archives.geidai.ac.jp/files/y100/100yh_mus01_076.pdf " + V_,
    "geidai093": "『東京芸術大学百年史 東京音楽学校篇 第1巻』（1903年の《オルフォイス》上演） https://archives.geidai.ac.jp/files/y100/100yh_mus01_093.pdf " + V_,
    "ndl_shoka": "国立国会図書館サーチ「小学唱歌集」（文部省、1881〜1884年） https://ndlsearch.ndl.go.jp/en/books/R100000039-I992051 " + V_,
    "sogakudo": "museum.or.jp「台東区立旧東京音楽学校奏楽堂」 https://www.museum.or.jp/museum/2345 " + V_,
    "nhkso": "日本オーケストラ連盟『Orchestra Yearbook』「NHK Symphony Orchestra, Tokyo」 https://yearbook.orchestra.or.jp/en/orchestra/nhk-symphony-orchestra-tokyo/ " + V_,
    "ndl_nichikyo": "国立国会図書館典拠データ「日本交響楽團」 https://id.ndl.go.jp/auth/ndlna/031530172 " + V_,
    "bunshun": "文春オンライン（N響の成り立ちについての記事） https://bunshun.jp/articles/-/93231 " + V_,
}


def page_japan():
    t = tbl(["年", "出来事"], [
        ["1869（明治2）", "薩摩藩士32名が横浜でイギリスの軍楽長フェントンに管楽器を学ぶ（薩摩バンド）"],
        ["1870（明治3）9月8日", "フェントン作曲の最初の《君が代》を、薩摩藩の楽隊が東京・越中島の天覧練兵で演奏"],
        ["1879（明治12）6月", "文部省がアメリカの音楽教育家メーソンと契約"],
        ["1879（明治12）10月", "文部省に音楽取調掛を設置"],
        ["1880（明治13）11月3日", "現行の《君が代》を、宮内省式部寮雅楽課が天長節に宮城内で初演"],
        ["1881〜1884", "文部省『小学唱歌集』刊行"],
        ["1887（明治20）10月", "音楽取調掛を東京音楽学校と改称"],
        ["1888（明治21）", "海軍省が、エッケルトが吹奏楽用に編曲した《君が代》を「大日本禮式」として条約国へ送付"],
        ["1890（明治23）5月", "東京音楽学校の奏楽堂が建つ"],
        ["1903（明治36）7月23日", "東京音楽学校の奏楽堂で、生徒有志がグルック《オルフェウス》を上演"],
        ["1926（大正15）10月5日", "新交響楽団が発足"],
        ["1942（昭和17）4月", "新交響楽団が日本交響楽団と改称"],
        ["1951（昭和26）8月", "日本交響楽団がNHK交響楽団と改称"],
        ["1999（平成11）8月13日", "国旗及び国歌に関する法律の公布・施行"],
    ])
    body = f"""
日本で西洋の音楽（洋楽）が制度として取り入れられたのは、明治維新の前後からである。軍楽隊・宮中の儀礼・学校の唱歌・官立の音楽学校・職業の交響楽団という順に、受け入れの場が広がった。日本の作曲家と作品については[日本の作曲家たち](/music/history/japanese-composers/)にある。

## 要点

> 要点
> - 最初の受け入れの場は軍楽隊だった。1869年、薩摩藩士が横浜でイギリスの軍楽長フェントンに管楽器を学んだ。
> - 1879年に文部省が音楽取調掛を置き、アメリカのメーソンを招いて学校の唱歌を整えた。音楽取調掛は1887年に東京音楽学校となった。
> - 演奏会の場として、1890年に東京音楽学校の奏楽堂が建ち、1903年には同校の生徒がグルックのオペラを上演した。
> - 職業の交響楽団として1926年に新交響楽団が生まれ、日本交響楽団を経て1951年にNHK交響楽団となった。

## 軍楽隊と《君が代》

明治政府が生まれた直後、薩摩藩は藩士32名による楽隊を結成し、横浜でイギリスの軍楽長ジョン・ウィリアム・フェントン（John William Fenton, 1831–1890）のもとで練習させた。この楽隊は薩摩バンドと呼ばれ、練習の場となった横浜の妙香寺には、吹奏楽の始まりと《君が代》の誕生の地を示す記念碑が建てられた。[（鹿児島県）](https://www.pref.kagoshima.jp/kohokocho/kouhoushi/kohosi/gurakago/h30/documents/69671_20190204102128-1.pdf) フェントンは横浜に駐屯したイギリス陸軍の連隊の軍楽長で、日本の軍楽隊に初めて管楽器を教えた人物とされる。[（Cambridge University Press）](https://www.cambridge.org/core/books/britain-japan-biographical-portraits-vol-ix/john-william-fenton-18311890-and-the-japanese-national-anthem-kimigayo/48E0966008109E82779039A0F445571D)

フェントンは儀式で歌う歌が必要だと説き、政府の依頼で《君が代》に旋律を付けた。この最初の《君が代》は、1870年9月8日（明治3年）、東京・越中島の天覧練兵で薩摩藩の楽隊によって演奏された。その後、1876年に海軍軍楽隊長の上申で改訂が検討され、現在の《君が代》は1880年11月3日の天長節に、宮内省式部寮雅楽課が宮城内で初演した。作曲者を林広守とする説明が長く行われたが、諸説がある。海軍軍楽隊のお雇い教師だったドイツのフランツ・エッケルト（Franz Eckert）が吹奏楽用に編曲し、1888年に海軍省が「大日本禮式」として条約を結んだ各国に送った。[（海上自衛隊東京音楽隊）](https://www.mod.go.jp/msdf/tokyoband/kimigayo.html) 国歌として法律で定められたのは1999年8月である。[（海上自衛隊東京音楽隊）](https://www.mod.go.jp/msdf/tokyoband/kimigayo.html)

## 学校の唱歌——音楽取調掛

学校で西洋の音楽を教えるために、文部省は1879年10月に音楽取調掛を設けた。[（東京芸術大学百年史）](https://archives.geidai.ac.jp/files/y100/100yh_mus01_016.pdf) これに先立つ同年6月、文部省はボストンの音楽教育家ルーサー・ホワイティング・メーソン（Luther Whiting Mason）と契約を結び、メーソンは2年の契約の後、1882年7月に休暇で帰国した。[（東京芸術大学百年史）](https://archives.geidai.ac.jp/files/y100/100yh_mus01_016.pdf) 音楽取調掛の最初の伝習生は1880年10月に入学し、宮中の雅楽の楽人8名も加わった。[（東京芸術大学百年史）](https://archives.geidai.ac.jp/files/y100/100yh_mus01_058.pdf)

音楽取調掛が編み、文部省が1881年から1884年にかけて刊行した『小学唱歌集』は、学校で歌う西洋式の歌の最初の教科書となった。[（国立国会図書館）](https://ndlsearch.ndl.go.jp/en/books/R100000039-I992051)

## 東京音楽学校と奏楽堂

音楽取調掛は1887年10月に東京音楽学校と改称された。校長を務めた伊沢修二は1891年5月に退官した。[（東京芸術大学百年史）](https://archives.geidai.ac.jp/files/y100/100yh_mus01_076.pdf) 東京音楽学校は、現在の東京芸術大学音楽学部の前身である。

1890年5月、同校の構内に奏楽堂が建てられた。奏楽堂は日本で最も古い洋式の音楽ホールとして、1987年に上野公園の中へ移されて復原され、1988年に国の重要文化財に指定された。[（museum.or.jp）](https://www.museum.or.jp/museum/2345)

1903年7月23日の夜、奏楽堂で、東京音楽学校の生徒有志の歌劇研究会がグルックの《オルフェウス》（[グルック](/music/composers/gluck/)）を上演した。学校関係者と父兄を招いた催しで、指揮はノエル・ペリ、伴奏はラファエル・フォン・ケーベルが受け持ち、のちの三浦環（当時は柴田環）らが歌った。背景画は洋画家の山本芳翠の指導で、岡田三郎助、藤島武二らが描いた。[（東京芸術大学百年史）](https://archives.geidai.ac.jp/files/y100/100yh_mus01_093.pdf)

## 交響楽団——新交響楽団からNHK交響楽団へ

1926年10月5日、新交響楽団が発足した。発足後まもなくドイツからヨーゼフ・ローゼンシュトックを招き、最初の定期演奏会は1927年2月20日に開かれた。[（日本オーケストラ連盟）](https://yearbook.orchestra.or.jp/en/orchestra/nhk-symphony-orchestra-tokyo/) 新交響楽団は、山田耕筰が設立した日本交響楽協会から大多数の楽団員が離れ、山田の弟子の近衛秀麿を中心に立ち上げた楽団で、最初から日本放送協会が深く関わった。[（文春オンライン）](https://bunshun.jp/articles/-/93231) 楽団は1942年4月に日本交響楽団と改称し、1951年8月にNHK交響楽団となった。[（国立国会図書館）](https://id.ndl.go.jp/auth/ndlna/031530172) [（日本オーケストラ連盟）](https://yearbook.orchestra.or.jp/en/orchestra/nhk-symphony-orchestra-tokyo/)

## 年表

{t}
## 前後の時代とのつながり

- 西洋では、日本が洋楽を取り入れ始めた1870〜80年代は、ワーグナーのバイロイト、ブラームスとブルックナーの交響曲の時代にあたる（[後期ロマン派](/music/history/late-romantic-music/)）。
- 東京音楽学校で学んだ瀧廉太郎、山田耕筰らが日本の作曲家の最初の世代となり、戦後には黛敏郎、武満徹らが続いた（[日本の作曲家たち](/music/history/japanese-composers/)）。

## よくある質問

### 日本で最初に西洋の楽器を組織的に学んだのは誰か

この頁の資料の範囲では、1869年に横浜でフェントンに学んだ薩摩藩の楽隊（薩摩バンド）である。それ以前にも、1844年にオランダ船の吹奏楽隊が長崎に、1853年にペリーの艦隊の軍楽隊が久里浜に上陸している。[（Cambridge University Press）](https://www.cambridge.org/core/books/britain-japan-biographical-portraits-vol-ix/john-william-fenton-18311890-and-the-japanese-national-anthem-kimigayo/48E0966008109E82779039A0F445571D)

### 現行の《君が代》の作曲者は誰か

宮内省式部寮雅楽課が1880年に初演した旋律で、林広守の作とされてきたが、海上自衛隊東京音楽隊の解説は、現在は諸説あるとしている。[（海上自衛隊東京音楽隊）](https://www.mod.go.jp/msdf/tokyoband/kimigayo.html)
"""
    srcs = [JP[k] for k in ["kagoshima", "fenton", "msdf", "geidai016", "geidai076", "geidai093", "ndl_shoka", "sogakudo", "nhkso", "bunshun", "ndl_nichikyo"]]
    srcs.insert(5, "『東京芸術大学百年史 東京音楽学校篇 第1巻』（明治13年10月の最初の入学者） https://archives.geidai.ac.jp/files/y100/100yh_mus01_058.pdf " + V_)
    write_page("history", "japanese-reception-of-western-music", "日本の洋楽受容——薩摩バンド、《君が代》、音楽取調掛、奏楽堂、新交響楽団",
               "明治初めから昭和の戦後までに、西洋の音楽が日本に取り入れられた経緯を、1869年の薩摩バンドとフェントン、《君が代》の2つの旋律とエッケルトの編曲、1879年の音楽取調掛とメーソン、『小学唱歌集』、1887年の東京音楽学校、1890年の奏楽堂と1903年のオペラ上演、1926年の新交響楽団からNHK交響楽団までの順に、資料にもとづいて年表で整理する。",
               srcs, body, extra_fm="aliases: [\"洋楽受容\", \"音楽取調掛\", \"薩摩バンド\"]\n")


def page_history_guide():
    rows = [
        ("古代・中世", "〜1400年頃", [("時代：古代・中世", "/music/eras/ancient/"), ("中世の音楽", "/music/history/medieval-music/"), ("聖歌と楽譜のはじまり", "/music/history/gregorian-chant-and-notation/")]),
        ("ルネサンス", "1400〜1600年頃", [("時代：ルネサンス", "/music/eras/renaissance/"), ("ルネサンスの音楽", "/music/history/renaissance-music/"), ("ルネサンスの声楽", "/music/history/renaissance-polyphony/"), ("楽器・印刷・オペラ", "/music/history/instruments-printing-and-early-opera/")]),
        ("バロック", "1600〜1750年頃", [("時代：バロック", "/music/eras/baroque/"), ("バロックの音楽", "/music/history/baroque-music/"), ("バロックの形式", "/music/history/baroque-forms/"), ("バッハを知る", "/music/history/bach-life-and-works/"), ("ヘンデルとヴィヴァルディ", "/music/history/handel-and-vivaldi/")]),
        ("古典派", "1750〜1820年頃", [("時代：古典派", "/music/eras/classical/"), ("古典派の音楽", "/music/history/classical-era-music/"), ("モーツァルトの35年", "/music/history/mozart-life/"), ("ベートーヴェンの生涯", "/music/history/beethoven-life/")]),
        ("ロマン派（前期）", "1820〜1850年頃", [("時代：ロマン派", "/music/eras/romantic/"), ("ロマン派の幕開け", "/music/history/early-romantics/"), ("ロマン派の音楽", "/music/history/romantic-era-music/"), ("ショパンとリスト", "/music/history/chopin-and-liszt/")]),
        ("ロマン派（後期）", "1850年頃〜20世紀初め", [("後期ロマン派", "/music/history/late-romantic-music/"), ("ワーグナーとブラームス", "/music/history/wagner-and-brahms/"), ("マーラーとR.シュトラウス", "/music/history/mahler-and-strauss/"), ("国民楽派", "/music/history/national-schools/"), ("イタリア・オペラの名作", "/music/history/italian-opera/")]),
        ("近代", "1900〜1945年頃", [("時代：近代", "/music/eras/modern/"), ("20世紀の音楽", "/music/history/twentieth-century-music/"), ("ドビュッシーとラヴェル", "/music/history/debussy-and-ravel/"), ("シェーンベルクとバルトーク", "/music/history/schoenberg-and-bartok/"), ("ストラヴィンスキーとプロコフィエフ", "/music/history/stravinsky-and-prokofiev/"), ("ショスタコーヴィチ", "/music/history/shostakovich/")]),
        ("現代", "1945年以降", [("時代：現代", "/music/eras/contemporary/"), ("ケージと音の実験", "/music/history/cage-and-sound-experiments/"), ("反復と祈りの音楽", "/music/history/minimal-music/")]),
        ("日本の洋楽受容", "1869年〜", [("日本の洋楽受容", "/music/history/japanese-reception-of-western-music/"), ("日本の作曲家たち", "/music/history/japanese-composers/")]),
    ]
    body = """
西洋音楽の歴史を、時代の順に読むための目次。各時代について、時代の概要（「時代」の頁）、制度と様式の通史、作曲家や論点ごとの記事の順に並べた。全体を1本で通して読むには[西洋音楽史の通史](/music/history/western-music-history/)がある。年代の区切りはおおよそのもので、隣り合う時代は重なる。

## 要点

> 要点
> - 時代は、古代・中世、ルネサンス、バロック、古典派、ロマン派（前期・後期）、近代、現代の順に並べ、最後に日本での受け入れをまとめた。
> - 各時代の最初のリンクがその時代の概要で、2番目が制度・様式・記譜の変化をたどる通史の記事である。
> - 楽譜の読み方と和声の基礎は[楽典の目次](/music/theory/theory-guide/)にある。

"""
    for name, period, links in rows:
        body += f"## {name}\n\n{period}。\n\n" + "".join(f"- [{t}]({u})\n" for t, u in links) + "\n"
    body += """## あわせて読む

- [年表](/music/timeline/)：作曲家の生没・初演と、政治や科学の出来事。
- [オーケストラ史](/music/orchestra/)、[指揮者の歴史と役割](/music/conductors/)、[古楽](/music/early/)、[オペラ](/music/opera/)
"""
    write_page("history", "western-music-history-guide", "音楽史の目次——中世から現代、日本の洋楽受容まで時代順に読む",
               "西洋音楽の歴史を、古代・中世、ルネサンス、バロック、古典派、ロマン派の前期と後期、近代、現代、日本の洋楽受容の順に、各時代の概要・通史・作曲家や論点の記事を並べた目次。",
               ["Veliq Academy 各記事の参考文献による（各リンク先の頁の末尾に記載）"], body,
               extra_fm="aliases: [\"音楽史の目次\"]\n")


if __name__ == "__main__":
    page_late_romantic()
    page_japan()
    page_history_guide()
    print("ok")
