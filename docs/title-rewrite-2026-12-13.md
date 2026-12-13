# 題（title）の書き直し 前後の一覧（2026-12-13）

検索結果に出る題（`<title>`。末尾の「｜Veliq Academy」は省いて示す）を、検索する言葉に寄せて直した。根拠は veliq-club の `docs/growth-audit-2026-12-13.md`（A6・A7・A10・B1〜B3）。
原稿では前付けの `seo_title` と `description` に入れてあり、h1（`title`）と冒頭の要約（`summary`）は、下の「h1 を変えた頁」を除いて元のまま。直したい題は、その原稿の `seo_title` を書き換えて `python3 tools/build.py`。

## 型

| 頁の種類 | 題の型 | 例 |
|---|---|---|
| 作品（269） | 作曲家 曲名《通称》作品番号＋「の解説」。調は外す（曲を調で呼ぶもの＝ミサ曲 ロ短調、交響曲第40番 ト短調 などは残す）。「の解説」と作品番号は、サイト名込みで全角32字に収まる範囲で付ける | ベートーヴェン 交響曲第9番《合唱付き》（第九）の解説 |
| 作曲家（113） | 姓（生没年）｜代表作・どんな作曲家か | ブラームス（1833–1897）｜生涯と4曲の交響曲 |
| 入門（6） | 本文が答えている問いの言葉（服装・拍手のタイミング・配置・違い） | クラシックコンサートの服装・拍手のタイミング・マナー |
| 楽典・形式と概念 | 〜とは｜中身 | 和音とは｜三和音・七の和音・転回形・和音記号 |
| 時代 | 時代名＋音楽（年代）｜特徴・作曲家・作品 | バロック音楽（1600〜1750年）｜特徴・作曲家・作品 |
| 音楽史ほかの読みもの | 主題｜中身。人物の頁は「〜の生涯と代表作｜最初に聴く3曲」 | ベートーヴェンの生涯と代表作｜最初に聴く3曲 |
| 名品（47） | 画家《作品名》｜所蔵館 | レオナルド・ダ・ヴィンチ《モナ・リザ》｜ルーヴル美術館 |
| 語学（34） | 場面（言語）｜フレーズと単語 | カフェで注文（英語）｜フレーズと単語 |
| 分野の一覧 | 分野ごとに別の題（題の重複「オペラ」「入門」を解消） | クラシック音楽入門｜はじめての方へ |
| 画家（47） | 変えていない（「氏名——どんな画家か」のまま） | — |

説明（description）は120字以内。作品は1文目に曲の形・演奏時間・聴きどころ、2文目に成立と初演。作曲家は1文目に代表作と特徴。どちらも本文と要約にある事実だけで組んだ（題と説明に入れた通称のうち、本文に語が無いのは「第九」「だったん人の踊り」「モルダウ」の3つ）。

## 数（日本語の頁 633）

| | 前 | 後 |
|---|---|---|
| 題の重複 | 2組 | 0組 |
| 題が全角32字を超える（英数字は半分に数える。サイト名込み） | 206 | 171 |
| 同 34字超／40字超 | 168／71 | 85／13 |
| 題が35字を超える（英数字も1字に数える調査の数え方。サイト名14字込み） | 331 | 458 |
| 同 46字超／60字超 | 87／4 | 19／0 |
| 説明が120字を超える | 402 | 0 |
| 説明が160字を超える | 127 | 0 |
| 説明が50字未満 | 42 | 35 |
| 説明が無い | 1（/trip/vienna/） | 1（同じ。手で置いた頁で、今回は触っていない） |
| 題を変えた頁 | — | 556 |
| 説明を変えた頁 | — | 463 |

調査の数え方（35字）で増えたのは、作品の題に「の解説」と通称、作曲家の題に生没年と代表作を足したため。サイト名（14字）を除いた中身は21字までしか入らず、作曲家名と曲名だけで超える曲が多い。長い側（46字超・60字超）は減っている。

## h1（title）を変えた頁

| 頁 | 前 | 後 |
|---|---|---|
| /music/works/beethoven-symphony-9/ | ベートーヴェン 交響曲第9番 ニ短調 作品125 | ベートーヴェン 交響曲第9番 ニ短調 作品125《合唱付き》 |
| /music/works/beethoven-symphony-5/ | ベートーヴェン 交響曲第5番 ハ短調 作品67 | ベートーヴェン 交響曲第5番 ハ短調 作品67「運命」 |

第5番は《運命》でなく「運命」にした。《》で題に入れると用語リンクの辞書に入り、ヤナーチェクのオペラ《運命》への言及がこの頁にリンクされるため。マーラーの第1番も同じ理由（プロコフィエフの少年期のオペラ《巨人》）で h1 は変えず、検索に出る題だけに《巨人》を入れた。

## 見出しを変えた頁（入門。本文の文は変えていない）

| 頁 | 前 | 後 |
|---|---|---|
| 演奏会の楽しみ方 | 行く前に | 行く前に——チケット・服装・着く時刻 |
| | チケットと座席 | チケットと座席の選び方 |
| | 服装 | 服装——何を着ていくか |
| | 着く時刻 | 着く時刻——開場と開演 |
| | 当日の流れ | 当日の流れ——入場から休憩、アンコールまで |
| | 拍手のタイミング | 拍手のタイミング——いつ拍手するか |
| | 聴いている間のマナー | 演奏中のマナー——携帯電話・撮影・咳 |
| | 曲目解説の読み方 | 曲目解説（プログラム）の読み方（拍手とマナーの後ろへ移した） |
| オーケストラの楽器と並び | 楽器の4つのグループ | オーケストラの楽器の種類——4つのグループ |
| | 舞台での並び | 楽器の配置——舞台での並び |
| | 今多い並び | 今多い配置 |
| | 対向配置 | 対向配置——第2ヴァイオリンを右に置く |
| | 演奏が始まるまで | 演奏が始まるまで——入場とチューニング |
| 交響曲・協奏曲・ソナタの違い | よく出てくる曲の種類 | 曲の種類——交響曲・協奏曲・ソナタの違い |
| | 演奏会の曲の並び | 演奏会の曲の並び——序曲・協奏曲・交響曲 |
| | 曲名の読み方 | 曲名の読み方——番号・調・作品番号 |
| 時代ごとの聴きどころ | 4つの時代の一覧 | バロック・古典派・ロマン派・近代の違い（一覧） |
| 西洋美術の流れ | 7つの段階の一覧 | ルネサンスから20世紀まで——7つの段階の一覧 |
| 絵の見方の基本 | 見る順番 | 絵を見る順番 |
| | 説明札の読み方 | 説明札（キャプション）の読み方 |

## 題の前後（頁の種類ごと）

### 作品（257）

| 頁 | 前 | 後 |
|---|---|---|
| /music/works/adams-short-ride/ | アダムズ 《ショート・ライド・イン・ア・ファスト・マシーン》 | アダムズ《ショート・ライド・イン・ア・ファスト・マシーン》 |
| /music/works/bach-art-of-fugue/ | バッハ フーガの技法 BWV1080 | バッハ フーガの技法 BWV1080の解説 |
| /music/works/bach-brandenberg/ | バッハ ブランデンブルク協奏曲第3番 ト長調 BWV1048 | バッハ ブランデンブルク協奏曲第3番 BWV1048の解説 |
| /music/works/bach-bwv1004/ | バッハ 無伴奏ヴァイオリンのためのパルティータ第2番 ニ短調 BWV1004 | バッハ 無伴奏パルティータ第2番（シャコンヌ）BWV1004 |
| /music/works/bach-cello-suites/ | バッハ 無伴奏チェロ組曲（全6曲）BWV1007–1012 | バッハ 無伴奏チェロ組曲 BWV1007–1012の解説 |
| /music/works/bach-goldberg/ | バッハ ゴルトベルク変奏曲 ト長調 BWV988 | バッハ ゴルトベルク変奏曲 BWV988の解説 |
| /music/works/bach-mass-b/ | バッハ ミサ曲 ロ短調 BWV232 | バッハ ミサ曲 ロ短調 BWV232の解説 |
| /music/works/bach-matthaus/ | バッハ マタイ受難曲 BWV244 | バッハ マタイ受難曲 BWV244の解説 |
| /music/works/bach-wtc1/ | バッハ 平均律クラヴィーア曲集 第1巻 BWV846–869 | バッハ 平均律クラヴィーア曲集 第1巻の解説 |
| /music/works/barber-adagio/ | バーバー 弦楽のためのアダージョ 作品11 | バーバー 弦楽のためのアダージョ 作品11の解説 |
| /music/works/bartok-concerto-for-orchestra/ | バルトーク 管弦楽のための協奏曲 Sz.116 | バルトーク 管弦楽のための協奏曲 Sz.116の解説 |
| /music/works/bartok-strings/ | バルトーク 弦楽器、打楽器とチェレスタのための音楽 Sz.106 | バルトーク 弦楽器、打楽器とチェレスタのための音楽 |
| /music/works/beethoven-coriolan-overture/ | ベートーヴェン 序曲《コリオラン》ハ短調 作品62 | ベートーヴェン 序曲《コリオラン》作品62の解説 |
| /music/works/beethoven-egmont-overture/ | ベートーヴェン 《エグモント》序曲 作品84 | ベートーヴェン《エグモント》序曲 作品84の解説 |
| /music/works/beethoven-emperor/ | ベートーヴェン ピアノ協奏曲第5番 変ホ長調 作品73《皇帝》 | ベートーヴェン ピアノ協奏曲第5番《皇帝》の解説 |
| /music/works/beethoven-fidelio-overture/ | ベートーヴェン 《フィデリオ》序曲 ホ長調 作品72 | ベートーヴェン《フィデリオ》序曲 作品72の解説 |
| /music/works/beethoven-leonore-overture-3/ | ベートーヴェン 序曲《レオノーレ》第3番 ハ長調 作品72b | ベートーヴェン 序曲《レオノーレ》第3番の解説 |
| /music/works/beethoven-missa-solemnis/ | ベートーヴェン ミサ・ソレムニス ニ長調 作品123 | ベートーヴェン ミサ・ソレムニス 作品123の解説 |
| /music/works/beethoven-moonlight/ | ベートーヴェン ピアノ・ソナタ第14番 嬰ハ短調 作品27-2《月光》 | ベートーヴェン ピアノ・ソナタ第14番《月光》の解説 |
| /music/works/beethoven-pathetique/ | ベートーヴェン ピアノ・ソナタ第8番 ハ短調 作品13《悲愴》 | ベートーヴェン ピアノ・ソナタ第8番《悲愴》の解説 |
| /music/works/beethoven-piano-concerto-1/ | ベートーヴェン ピアノ協奏曲第1番 ハ長調 作品15 | ベートーヴェン ピアノ協奏曲第1番 作品15の解説 |
| /music/works/beethoven-piano-concerto-2/ | ベートーヴェン ピアノ協奏曲第2番 変ロ長調 作品19 | ベートーヴェン ピアノ協奏曲第2番 作品19の解説 |
| /music/works/beethoven-piano-concerto-3/ | ベートーヴェン ピアノ協奏曲第3番 ハ短調 作品37 | ベートーヴェン ピアノ協奏曲第3番 作品37の解説 |
| /music/works/beethoven-piano-concerto-4/ | ベートーヴェン ピアノ協奏曲第4番 ト長調 作品58 | ベートーヴェン ピアノ協奏曲第4番 作品58の解説 |
| /music/works/beethoven-quartet-op131/ | ベートーヴェン 弦楽四重奏曲第14番 嬰ハ短調 作品131 | ベートーヴェン 弦楽四重奏曲第14番 作品131の解説 |
| /music/works/beethoven-sonata-op111/ | ベートーヴェン ピアノ・ソナタ第32番 ハ短調 作品111 | ベートーヴェン ピアノ・ソナタ第32番 作品111の解説 |
| /music/works/beethoven-symphony-1/ | ベートーヴェン 交響曲第1番 ハ長調 作品21 | ベートーヴェン 交響曲第1番 作品21の解説 |
| /music/works/beethoven-symphony-2/ | ベートーヴェン 交響曲第2番 ニ長調 作品36 | ベートーヴェン 交響曲第2番 作品36の解説 |
| /music/works/beethoven-symphony-3/ | ベートーヴェン 交響曲第3番 変ホ長調 作品55《英雄》 | ベートーヴェン 交響曲第3番 作品55《英雄》の解説 |
| /music/works/beethoven-symphony-4/ | ベートーヴェン 交響曲第4番 変ロ長調 作品60 | ベートーヴェン 交響曲第4番 作品60の解説 |
| /music/works/beethoven-symphony-5/ | ベートーヴェン 交響曲第5番 ハ短調 作品67 | ベートーヴェン 交響曲第5番「運命」作品67の解説 |
| /music/works/beethoven-symphony-6/ | ベートーヴェン 交響曲第6番 ヘ長調 作品68《田園》 | ベートーヴェン 交響曲第6番 作品68《田園》の解説 |
| /music/works/beethoven-symphony-7/ | ベートーヴェン 交響曲第7番 イ長調 作品92 | ベートーヴェン 交響曲第7番 作品92の解説 |
| /music/works/beethoven-symphony-8/ | ベートーヴェン 交響曲第8番 ヘ長調 作品93 | ベートーヴェン 交響曲第8番 作品93の解説 |
| /music/works/beethoven-symphony-9/ | ベートーヴェン 交響曲第9番 ニ短調 作品125 | ベートーヴェン 交響曲第9番《合唱付き》（第九）の解説 |
| /music/works/beethoven-violin-concerto/ | ベートーヴェン ヴァイオリン協奏曲 ニ長調 作品61 | ベートーヴェン ヴァイオリン協奏曲 作品61の解説 |
| /music/works/bellini-norma/ | ベッリーニ オペラ《ノルマ》 | ベッリーニ オペラ《ノルマ》の解説 |
| /music/works/berg-strauss-wein-weib-gesang/ | ベルク編曲 ヨハン・シュトラウス2世《酒・女・歌》（ピアノ・ハルモニウム・弦楽四重奏版） | ベルク編曲 J.シュトラウス2世《酒・女・歌》（室内楽版） |
| /music/works/berg-wozzeck/ | ベルク オペラ《ヴォツェック》作品7 | ベルク オペラ《ヴォツェック》作品7の解説 |
| /music/works/berlioz-fantastique/ | ベルリオーズ 幻想交響曲 作品14 | ベルリオーズ 幻想交響曲 作品14の解説 |
| /music/works/bernstein-west-side-story/ | バーンスタイン ミュージカル《ウエスト・サイド・ストーリー》 | バーンスタイン《ウエスト・サイド・ストーリー》の解説 |
| /music/works/bizet-carmen/ | ビゼー オペラ《カルメン》 | ビゼー オペラ《カルメン》の解説 |
| /music/works/borodin-polovtsian/ | ボロディン 《イーゴリ公》より〈ポロヴェツ人の踊り〉 | ボロディン〈ポロヴェツ人の踊り〉（だったん人の踊り） |
| /music/works/boulez-marteau/ | ブーレーズ 《ル・マルトー・サン・メートル》（主なき槌） | ブーレーズ《ル・マルトー・サン・メートル》（主なき槌） |
| /music/works/brahms-academic-festival-and-tragic-overtures/ | ブラームス 大学祝典序曲 作品80／悲劇的序曲 作品81 | ブラームス 大学祝典序曲／悲劇的序曲の解説 |
| /music/works/brahms-clarinet-quintet/ | ブラームス クラリネット五重奏曲 ロ短調 作品115 | ブラームス クラリネット五重奏曲 作品115の解説 |
| /music/works/brahms-double-concerto/ | ブラームス ヴァイオリンとチェロのための協奏曲（二重協奏曲） イ短調 作品102 | ブラームス 二重協奏曲（ヴァイオリンとチェロ）作品102 |
| /music/works/brahms-german-requiem/ | ブラームス ドイツ・レクイエム 作品45 | ブラームス ドイツ・レクイエム 作品45の解説 |
| /music/works/brahms-haydn-variations/ | ブラームス ハイドンの主題による変奏曲 変ロ長調 作品56a | ブラームス ハイドンの主題による変奏曲の解説 |
| /music/works/brahms-hungarian-dances/ | ブラームス ハンガリー舞曲集 | ブラームス ハンガリー舞曲集の解説 |
| /music/works/brahms-piano-concerto-1/ | ブラームス ピアノ協奏曲第1番 ニ短調 作品15 | ブラームス ピアノ協奏曲第1番 作品15の解説 |
| /music/works/brahms-piano-concerto-2/ | ブラームス ピアノ協奏曲第2番 変ロ長調 作品83 | ブラームス ピアノ協奏曲第2番 作品83の解説 |
| /music/works/brahms-sym1/ | ブラームス 交響曲第1番 ハ短調 作品68 | ブラームス 交響曲第1番 作品68の解説 |
| /music/works/brahms-symphony-2/ | ブラームス 交響曲第2番 ニ長調 作品73 | ブラームス 交響曲第2番 作品73の解説 |
| /music/works/brahms-symphony-3/ | ブラームス 交響曲第3番 ヘ長調 作品90 | ブラームス 交響曲第3番 作品90の解説 |
| /music/works/brahms-symphony-4/ | ブラームス 交響曲第4番 ホ短調 作品98 | ブラームス 交響曲第4番 作品98の解説 |
| /music/works/brahms-violin-concerto/ | ブラームス ヴァイオリン協奏曲 ニ長調 作品77 | ブラームス ヴァイオリン協奏曲 作品77の解説 |
| /music/works/britten-peter-grimes/ | ブリテン オペラ《ピーター・グライムズ》作品33 | ブリテン オペラ《ピーター・グライムズ》の解説 |
| /music/works/britten-war-requiem/ | ブリテン 戦争レクイエム 作品66 | ブリテン 戦争レクイエム 作品66の解説 |
| /music/works/bruch-violin-concerto-1/ | ブルッフ ヴァイオリン協奏曲第1番 ト短調 作品26 | ブルッフ ヴァイオリン協奏曲第1番 作品26の解説 |
| /music/works/bruckner-sym7/ | ブルックナー 交響曲第7番 ホ長調 WAB107 | ブルックナー 交響曲第7番 WAB107の解説 |
| /music/works/bruckner-symphony-4/ | ブルックナー 交響曲第4番 変ホ長調《ロマンティック》 | ブルックナー 交響曲第4番《ロマンティック》の解説 |
| /music/works/bruckner-symphony-8/ | ブルックナー 交響曲第8番 ハ短調 WAB108 | ブルックナー 交響曲第8番 WAB108の解説 |
| /music/works/cage-433/ | ケージ 《4分33秒》 | ケージ《4分33秒》の解説 |
| /music/works/chopin-ballade-1/ | ショパン バラード第1番 ト短調 作品23 | ショパン バラード第1番 作品23の解説 |
| /music/works/chopin-concerto1/ | ショパン ピアノ協奏曲第1番 ホ短調 作品11 | ショパン ピアノ協奏曲第1番 作品11の解説 |
| /music/works/chopin-etudes/ | ショパン 12の練習曲 作品10 | ショパン 12の練習曲 作品10（別れの曲・黒鍵・革命） |
| /music/works/chopin-nocturne2/ | ショパン 夜想曲第2番 変ホ長調 作品9-2 | ショパン 夜想曲（ノクターン）第2番 作品9-2の解説 |
| /music/works/chopin-preludes/ | ショパン 24の前奏曲 作品28 | ショパン 24の前奏曲 作品28（雨だれ）の解説 |
| /music/works/copland-appalachian-spring/ | コープランド バレエ《アパラチアの春》 | コープランド バレエ《アパラチアの春》の解説 |
| /music/works/corelli-op6/ | コレッリ 合奏協奏曲集 作品6 | コレッリ 合奏協奏曲集 作品6の解説 |
| /music/works/debussy-clair/ | ドビュッシー 《ベルガマスク組曲》より第3曲〈月の光〉 変ニ長調 | ドビュッシー〈月の光〉《ベルガマスク組曲》の解説 |
| /music/works/debussy-la-mer/ | ドビュッシー 海 — 管弦楽のための3つの交響的素描 | ドビュッシー《海》3つの交響的素描の解説 |
| /music/works/debussy-prelude-afternoon/ | ドビュッシー 《牧神の午後への前奏曲》 | ドビュッシー《牧神の午後への前奏曲》の解説 |
| /music/works/dvorak-american-quartet/ | ドヴォルザーク 弦楽四重奏曲第12番 ヘ長調 作品96《アメリカ》 | ドヴォルザーク 弦楽四重奏曲第12番《アメリカ》 |
| /music/works/dvorak-carnival-overture/ | ドヴォルザーク 序曲《謝肉祭》作品92 | ドヴォルザーク 序曲《謝肉祭》作品92の解説 |
| /music/works/dvorak-serenade-strings/ | ドヴォルザーク 弦楽セレナード ホ長調 作品22 | ドヴォルザーク 弦楽セレナード 作品22の解説 |
| /music/works/dvorak-slavonic-dances-op46/ | ドヴォルザーク スラヴ舞曲集 第1集 作品46 | ドヴォルザーク スラヴ舞曲集 第1集 作品46の解説 |
| /music/works/dvorak-slavonic-dances-op72/ | ドヴォルザーク スラヴ舞曲集 第2集 作品72 | ドヴォルザーク スラヴ舞曲集 第2集 作品72の解説 |
| /music/works/dvorak-sym9/ | ドヴォルザーク 交響曲第9番 ホ短調 作品95《新世界より》 | ドヴォルザーク 交響曲第9番《新世界より》の解説 |
| /music/works/dvorak-symphony-6/ | ドヴォルザーク 交響曲第6番 ニ長調 作品60 | ドヴォルザーク 交響曲第6番 作品60の解説 |
| /music/works/dvorak-symphony-7/ | ドヴォルザーク 交響曲第7番 ニ短調 作品70 | ドヴォルザーク 交響曲第7番 作品70の解説 |
| /music/works/dvorak-symphony-8/ | ドヴォルザーク 交響曲第8番 ト長調 作品88 | ドヴォルザーク 交響曲第8番 作品88の解説 |
| /music/works/dvorak-vc/ | ドヴォルザーク チェロ協奏曲 ロ短調 作品104 | ドヴォルザーク チェロ協奏曲 ロ短調 作品104の解説 |
| /music/works/elgar-cello-concerto/ | エルガー チェロ協奏曲 ホ短調 作品85 | エルガー チェロ協奏曲 作品85の解説 |
| /music/works/elgar-enigma/ | エルガー 創作主題による変奏曲 作品36《エニグマ》 | エルガー《エニグマ変奏曲》（ニムロッド）の解説 |
| /music/works/enescu-octet/ | エネスク 弦楽八重奏曲 ハ長調 作品7 | エネスク 弦楽八重奏曲 作品7の解説 |
| /music/works/falla-three-cornered-hat/ | ファリャ バレエ《三角帽子》 | ファリャ バレエ《三角帽子》の解説 |
| /music/works/faure-requiem/ | フォーレ レクイエム ニ短調 作品48 | フォーレ レクイエム 作品48の解説 |
| /music/works/franck-symphony/ | フランク 交響曲 ニ短調 | フランク 交響曲 ニ短調の解説 |
| /music/works/gershwin-rhapsody-in-blue/ | ガーシュウィン 《ラプソディ・イン・ブルー》 | ガーシュウィン《ラプソディ・イン・ブルー》の解説 |
| /music/works/glass-einstein/ | グラス オペラ《浜辺のアインシュタイン》 | グラス オペラ《浜辺のアインシュタイン》の解説 |
| /music/works/gorecki-symphony-3/ | グレツキ 交響曲第3番 作品36《悲歌のシンフォニー》 | グレツキ 交響曲第3番《悲歌のシンフォニー》の解説 |
| /music/works/grieg-pc/ | グリーグ ピアノ協奏曲 イ短調 作品16 | グリーグ ピアノ協奏曲 イ短調 作品16の解説 |
| /music/works/grieg-peer-gynt/ | グリーグ 《ペール・ギュント》第1組曲 作品46 | グリーグ《ペール・ギュント》第1組曲 作品46の解説 |
| /music/works/handel-giulio-cesare/ | ヘンデル オペラ《ジュリオ・チェーザレ》 HWV 17 | ヘンデル オペラ《ジュリオ・チェーザレ》の解説 |
| /music/works/handel-messiah/ | ヘンデル オラトリオ《メサイア》 HWV56 | ヘンデル オラトリオ《メサイア》HWV56の解説 |
| /music/works/handel-water/ | ヘンデル 水上の音楽 HWV348–350 | ヘンデル 水上の音楽 HWV348–350の解説 |
| /music/works/haydn-creation/ | ハイドン オラトリオ《天地創造》 Hob.XXI:2 | ハイドン オラトリオ《天地創造》の解説 |
| /music/works/haydn-quartets-op76/ | ハイドン 弦楽四重奏曲集 作品76 Hob.III:75–80《エルデーディ四重奏曲》 | ハイドン 弦楽四重奏曲 作品76（皇帝・五度・日の出） |
| /music/works/haydn-sym94/ | ハイドン 交響曲第94番 ト長調 Hob.I:94《驚愕》 | ハイドン 交響曲第94番《驚愕》の解説 |
| /music/works/haydn-symphony-104/ | ハイドン 交響曲第104番 ニ長調 Hob. I:104《ロンドン》 | ハイドン 交響曲第104番《ロンドン》の解説 |
| /music/works/hindemith-mathis/ | ヒンデミット 交響曲《画家マティス》 | ヒンデミット 交響曲《画家マティス》の解説 |
| /music/works/holst-planets/ | ホルスト 組曲《惑星》 作品32 | ホルスト 組曲《惑星》（火星・木星ほか）の解説 |
| /music/works/ives-unanswered-question/ | アイヴズ 《答えのない質問》 | アイヴズ《答えのない質問》の解説 |
| /music/works/janacek-sinfonietta/ | ヤナーチェク シンフォニエッタ | ヤナーチェク シンフォニエッタの解説 |
| /music/works/kodaly-hary-janos/ | コダーイ 組曲《ハーリ・ヤーノシュ》 | コダーイ 組曲《ハーリ・ヤーノシュ》の解説 |
| /music/works/lanner-schonbrunner/ | ランナー ワルツ《シェーンブルンの人々》作品200 | ランナー ワルツ《シェーンブルンの人々》の解説 |
| /music/works/ligeti-atmospheres/ | リゲティ アトモスフェール | リゲティ アトモスフェールの解説 |
| /music/works/liszt-hungarian2/ | リスト ハンガリー狂詩曲第2番 嬰ハ短調 S.244/2 | リスト ハンガリー狂詩曲第2番 S.244/2の解説 |
| /music/works/liszt-sonata/ | リスト ピアノ・ソナタ ロ短調 S.178 | リスト ピアノ・ソナタ ロ短調 S.178の解説 |
| /music/works/lutoslawski-concerto-for-orchestra/ | ルトスワフスキ 管弦楽のための協奏曲 | ルトスワフスキ 管弦楽のための協奏曲の解説 |
| /music/works/machaut-messe/ | マショー 《ノートルダム・ミサ》 | マショー《ノートルダム・ミサ》の解説 |
| /music/works/mahler-das-lied/ | マーラー 大地の歌（テノールとアルト〔またはバリトン〕と管弦楽のための交響曲） | マーラー《大地の歌》の解説 |
| /music/works/mahler-sym5/ | マーラー 交響曲第5番 嬰ハ短調 | マーラー 交響曲第5番（アダージェット）の解説 |
| /music/works/mahler-symphony-1/ | マーラー 交響曲第1番 ニ長調 | マーラー 交響曲第1番《巨人》の解説 |
| /music/works/mahler-symphony-2/ | マーラー 交響曲第2番 ハ短調《復活》 | マーラー 交響曲第2番《復活》の解説 |
| /music/works/mahler-symphony-4/ | マーラー 交響曲第4番 ト長調 | マーラー 交響曲第4番の解説 |
| /music/works/mahler-symphony-9/ | マーラー 交響曲第9番 ニ長調 | マーラー 交響曲第9番の解説 |
| /music/works/massenet-manon/ | マスネ オペラ《マノン》 | マスネ オペラ《マノン》の解説 |
| /music/works/mendelssohn-hebrides/ | メンデルスゾーン 序曲《フィンガルの洞窟》（ヘブリディーズ諸島）作品26 | メンデルスゾーン 序曲《フィンガルの洞窟》作品26 |
| /music/works/mendelssohn-mnd/ | メンデルスゾーン 序曲《真夏の夜の夢》 ホ長調 作品21 | メンデルスゾーン 序曲《真夏の夜の夢》作品21の解説 |
| /music/works/mendelssohn-symphony-3/ | メンデルスゾーン 交響曲第3番 イ短調 作品56《スコットランド》 | メンデルスゾーン 交響曲第3番《スコットランド》 |
| /music/works/mendelssohn-symphony-4/ | メンデルスゾーン 交響曲第4番 イ長調 作品90《イタリア》 | メンデルスゾーン 交響曲第4番《イタリア》の解説 |
| /music/works/mendelssohn-vc/ | メンデルスゾーン ヴァイオリン協奏曲 ホ短調 作品64 | メンデルスゾーン ヴァイオリン協奏曲 作品64の解説 |
| /music/works/messiaen-quartet/ | メシアン 世の終わりのための四重奏曲 | メシアン 世の終わりのための四重奏曲の解説 |
| /music/works/messiaen-turangalila/ | メシアン トゥーランガリーラ交響曲 | メシアン トゥーランガリーラ交響曲の解説 |
| /music/works/mozart-clarinet-concerto/ | モーツァルト クラリネット協奏曲 イ長調 K.622 | モーツァルト クラリネット協奏曲 K.622の解説 |
| /music/works/mozart-cosi/ | モーツァルト オペラ《コジ・ファン・トゥッテ》 K.588 | モーツァルト オペラ《コジ・ファン・トゥッテ》 |
| /music/works/mozart-don-giovanni/ | モーツァルト オペラ《ドン・ジョヴァンニ》 K.527 | モーツァルト オペラ《ドン・ジョヴァンニ》の解説 |
| /music/works/mozart-eine-kleine/ | モーツァルト セレナード第13番 ト長調 K.525《アイネ・クライネ・ナハトムジーク》 | モーツァルト《アイネ・クライネ・ナハトムジーク》K.525 |
| /music/works/mozart-figaro/ | モーツァルト オペラ《フィガロの結婚》 K.492 | モーツァルト オペラ《フィガロの結婚》K.492の解説 |
| /music/works/mozart-flute-quartet-1/ | モーツァルト フルート四重奏曲 第1番 ニ長調 K.285 | モーツァルト フルート四重奏曲 第1番 K.285の解説 |
| /music/works/mozart-flute-quartet-2/ | モーツァルト フルート四重奏曲 第2番 ト長調 K.285a | モーツァルト フルート四重奏曲 第2番 K.285aの解説 |
| /music/works/mozart-flute-quartet-3/ | モーツァルト フルート四重奏曲 第3番 ハ長調 K.285b（K.Anh.171） | モーツァルト フルート四重奏曲 第3番 K.285bの解説 |
| /music/works/mozart-flute-quartet-4/ | モーツァルト フルート四重奏曲 第4番 イ長調 K.298 | モーツァルト フルート四重奏曲 第4番 K.298の解説 |
| /music/works/mozart-magic-flute/ | モーツァルト オペラ《魔笛》 K.620 | モーツァルト オペラ《魔笛》K.620の解説 |
| /music/works/mozart-pc20/ | モーツァルト ピアノ協奏曲第20番 ニ短調 K.466 | モーツァルト ピアノ協奏曲第20番 K.466の解説 |
| /music/works/mozart-pc21/ | モーツァルト ピアノ協奏曲第21番 ハ長調 K.467 | モーツァルト ピアノ協奏曲第21番 K.467の解説 |
| /music/works/mozart-pc23/ | モーツァルト ピアノ協奏曲第23番 イ長調 K.488 | モーツァルト ピアノ協奏曲第23番 K.488の解説 |
| /music/works/mozart-requiem/ | モーツァルト レクイエム ニ短調 K.626 | モーツァルト レクイエム K.626の解説 |
| /music/works/mozart-sinfonia-concertante/ | モーツァルト ヴァイオリンとヴィオラのための協奏交響曲 変ホ長調 K.364 | モーツァルト 協奏交響曲 変ホ長調 K.364の解説 |
| /music/works/mozart-symphony-25/ | モーツァルト 交響曲第25番 ト短調 K.183 | モーツァルト 交響曲第25番 K.183（小ト短調）の解説 |
| /music/works/mozart-symphony-35/ | モーツァルト 交響曲第35番 ニ長調 K.385《ハフナー》 | モーツァルト 交響曲第35番 K.385《ハフナー》の解説 |
| /music/works/mozart-symphony-38/ | モーツァルト 交響曲第38番 ニ長調 K.504《プラハ》 | モーツァルト 交響曲第38番 K.504《プラハ》の解説 |
| /music/works/mozart-symphony-39/ | モーツァルト 交響曲第39番 変ホ長調 K.543 | モーツァルト 交響曲第39番 K.543の解説 |
| /music/works/mozart-symphony-40/ | モーツァルト 交響曲第40番 ト短調 K.550 | モーツァルト 交響曲第40番 ト短調 K.550の解説 |
| /music/works/mozart-symphony-41/ | モーツァルト 交響曲第41番 ハ長調 K.551《ジュピター》 | モーツァルト 交響曲第41番《ジュピター》の解説 |
| /music/works/mozart-violin-concerto-5/ | モーツァルト ヴァイオリン協奏曲第5番 イ長調 K.219《トルコ風》 | モーツァルト ヴァイオリン協奏曲第5番《トルコ風》 |
| /music/works/mussorgsky-pictures/ | ムソルグスキー 組曲《展覧会の絵》 | ムソルグスキー 組曲《展覧会の絵》の解説 |
| /music/works/nielsen-symphony-4/ | ニルセン 交響曲第4番 作品29《不滅》 | ニルセン 交響曲第4番 作品29《不滅》の解説 |
| /music/works/orff-carmina-burana/ | オルフ 《カルミナ・ブラーナ》 | オルフ《カルミナ・ブラーナ》の解説 |
| /music/works/paganini-caprices/ | パガニーニ 無伴奏ヴァイオリンのための24のカプリース 作品1 | パガニーニ 24のカプリース 作品1の解説 |
| /music/works/palestrina-missa-papae-marcelli/ | パレストリーナ 《教皇マルチェルスのミサ》 | パレストリーナ《教皇マルチェルスのミサ》の解説 |
| /music/works/part-spiegel/ | ペルト 鏡の中の鏡 | ペルト 鏡の中の鏡の解説 |
| /music/works/part-tabula/ | ペルト タブラ・ラサ | ペルト タブラ・ラサの解説 |
| /music/works/penderecki-threnody/ | ペンデレツキ 広島の犠牲者に捧げる哀歌 | ペンデレツキ 広島の犠牲者に捧げる哀歌の解説 |
| /music/works/pergolesi-stabat-mater/ | ペルゴレージ スターバト・マーテル ヘ短調 | ペルゴレージ スターバト・マーテルの解説 |
| /music/works/poulenc-gloria/ | プーランク 《グローリア》 | プーランク《グローリア》の解説 |
| /music/works/prokofiev-pc3/ | プロコフィエフ ピアノ協奏曲第3番 ハ長調 作品26 | プロコフィエフ ピアノ協奏曲第3番 作品26の解説 |
| /music/works/prokofiev-romeo/ | プロコフィエフ バレエ音楽《ロメオとジュリエット》 作品64 | プロコフィエフ バレエ音楽《ロメオとジュリエット》 |
| /music/works/puccini-boheme/ | プッチーニ オペラ《ラ・ボエーム》 | プッチーニ オペラ《ラ・ボエーム》の解説 |
| /music/works/puccini-butterfly/ | プッチーニ オペラ《蝶々夫人》 | プッチーニ オペラ《蝶々夫人》の解説 |
| /music/works/puccini-tosca/ | プッチーニ オペラ《トスカ》 | プッチーニ オペラ《トスカ》の解説 |
| /music/works/puccini-turandot/ | プッチーニ オペラ《トゥーランドット》 | プッチーニ オペラ《トゥーランドット》の解説 |
| /music/works/purcell-dido/ | パーセル オペラ《ディドとエネアス》 Z.626 | パーセル オペラ《ディドとエネアス》Z.626の解説 |
| /music/works/rachmaninoff-paganini-rhapsody/ | ラフマニノフ パガニーニの主題による狂詩曲 作品43 | ラフマニノフ パガニーニの主題による狂詩曲の解説 |
| /music/works/rachmaninoff-pc2/ | ラフマニノフ ピアノ協奏曲第2番 ハ短調 作品18 | ラフマニノフ ピアノ協奏曲第2番 作品18の解説 |
| /music/works/rachmaninoff-pc3/ | ラフマニノフ ピアノ協奏曲第3番 ニ短調 作品30 | ラフマニノフ ピアノ協奏曲第3番 作品30の解説 |
| /music/works/rachmaninoff-symphony-2/ | ラフマニノフ 交響曲第2番 ホ短調 作品27 | ラフマニノフ 交響曲第2番 作品27の解説 |
| /music/works/ravel-bolero/ | ラヴェル ボレロ | ラヴェル ボレロの解説 |
| /music/works/ravel-daphnis/ | ラヴェル バレエ音楽《ダフニスとクロエ》 | ラヴェル バレエ音楽《ダフニスとクロエ》の解説 |
| /music/works/ravel-piano-concerto-g/ | ラヴェル ピアノ協奏曲 ト長調 | ラヴェル ピアノ協奏曲 ト長調の解説 |
| /music/works/reich-music-for-18/ | ライヒ 《18人の音楽家のための音楽》 | ライヒ《18人の音楽家のための音楽》の解説 |
| /music/works/respighi-pines/ | レスピーギ 交響詩《ローマの松》 | レスピーギ 交響詩《ローマの松》の解説 |
| /music/works/rimsky-scheherazade/ | リムスキー＝コルサコフ 交響組曲《シェエラザード》作品35 | リムスキー＝コルサコフ 交響組曲《シェエラザード》 |
| /music/works/rossini-barber-of-seville/ | ロッシーニ オペラ《セビリャの理髪師》 | ロッシーニ オペラ《セビリャの理髪師》の解説 |
| /music/works/saint-saens-carnival/ | サン＝サーンス 組曲《動物の謝肉祭》 | サン＝サーンス《動物の謝肉祭》（白鳥ほか）の解説 |
| /music/works/saint-saens-organ/ | サン＝サーンス 交響曲第3番 ハ短調 作品78《オルガン付き》 | サン＝サーンス 交響曲第3番《オルガン付き》の解説 |
| /music/works/satie-gymnopedies/ | サティ 《ジムノペディ》 | サティ《ジムノペディ》の解説 |
| /music/works/scarlatti-sonatas/ | スカルラッティ 鍵盤ソナタ集（K.1〜555） | スカルラッティ 鍵盤ソナタ集（K.1〜555）の解説 |
| /music/works/schnittke-concerto-grosso-1/ | シュニトケ 合奏協奏曲第1番 | シュニトケ 合奏協奏曲第1番の解説 |
| /music/works/schoenberg-strauss-kaiser-walzer/ | シェーンベルク編曲 ヨハン・シュトラウス2世《皇帝円舞曲》（フルート・クラリネット・ピアノ・弦楽四重奏版） | シェーンベルク編曲 J.シュトラウス2世《皇帝円舞曲》 |
| /music/works/schoenberg-strauss-rosen-aus-dem-suden/ | シェーンベルク編曲 ヨハン・シュトラウス2世《南国のばら》（ピアノ・ハルモニウム・弦楽四重奏版） | シェーンベルク編曲 J.シュトラウス2世《南国のばら》 |
| /music/works/schoenberg-verklarte/ | シェーンベルク 浄夜 作品4 | シェーンベルク 浄夜 作品4の解説 |
| /music/works/schubert-death-and-maiden/ | シューベルト 弦楽四重奏曲第14番 ニ短調 D810《死と乙女》 | シューベルト 弦楽四重奏曲第14番《死と乙女》の解説 |
| /music/works/schubert-sonata-d960/ | シューベルト ピアノ・ソナタ 変ロ長調 D960 | シューベルト ピアノ・ソナタ 変ロ長調 D960の解説 |
| /music/works/schubert-symphony-5/ | シューベルト 交響曲第5番 変ロ長調 D 485 | シューベルト 交響曲第5番 D 485の解説 |
| /music/works/schubert-symphony-9/ | シューベルト 交響曲第8（9）番 ハ長調 D944《グレート》 | シューベルト 交響曲第8（9）番《グレート》の解説 |
| /music/works/schubert-trout/ | シューベルト ピアノ五重奏曲 イ長調 D667《ます》 | シューベルト ピアノ五重奏曲 D667《ます》の解説 |
| /music/works/schubert-unfinished/ | シューベルト 交響曲 ロ短調 D759《未完成》 | シューベルト 交響曲 D759《未完成》の解説 |
| /music/works/schubert-winterreise/ | シューベルト 歌曲集《冬の旅》 作品89 D911 | シューベルト 歌曲集《冬の旅》作品89 D911の解説 |
| /music/works/schumann-carnaval/ | シューマン 《謝肉祭》作品9 | シューマン《謝肉祭》作品9の解説 |
| /music/works/schumann-dichterliebe/ | シューマン 歌曲集《詩人の恋》 作品48 | シューマン 歌曲集《詩人の恋》作品48の解説 |
| /music/works/schumann-pc/ | シューマン ピアノ協奏曲 イ短調 作品54 | シューマン ピアノ協奏曲 イ短調 作品54の解説 |
| /music/works/schumann-symphony-1/ | シューマン 交響曲第1番 変ロ長調 作品38《春》 | シューマン 交響曲第1番 作品38《春》の解説 |
| /music/works/schumann-symphony-3/ | シューマン 交響曲第3番 変ホ長調 作品97《ライン》 | シューマン 交響曲第3番 作品97《ライン》の解説 |
| /music/works/scriabin-poem-of-ecstasy/ | スクリャービン 《法悦の詩》 作品54 | スクリャービン《法悦の詩》作品54の解説 |
| /music/works/shostakovich-sq8/ | ショスタコーヴィチ 弦楽四重奏曲第8番 ハ短調 作品110 | ショスタコーヴィチ 弦楽四重奏曲第8番の解説 |
| /music/works/shostakovich-sym5/ | ショスタコーヴィチ 交響曲第5番 ニ短調 作品47 | ショスタコーヴィチ 交響曲第5番「革命」の解説 |
| /music/works/shostakovich-symphony-7/ | ショスタコーヴィチ 交響曲第7番 ハ長調 作品60《レニングラード》 | ショスタコーヴィチ 交響曲第7番《レニングラード》 |
| /music/works/sibelius-finlandia/ | シベリウス 交響詩《フィンランディア》 作品26 | シベリウス 交響詩《フィンランディア》作品26の解説 |
| /music/works/sibelius-symphony-1/ | シベリウス 交響曲第1番 ホ短調 作品39 | シベリウス 交響曲第1番 作品39の解説 |
| /music/works/sibelius-symphony-2/ | シベリウス 交響曲第2番 ニ長調 作品43 | シベリウス 交響曲第2番 作品43の解説 |
| /music/works/sibelius-symphony-5/ | シベリウス 交響曲第5番 変ホ長調 作品82 | シベリウス 交響曲第5番 作品82の解説 |
| /music/works/sibelius-symphony-7/ | シベリウス 交響曲第7番 ハ長調 作品105 | シベリウス 交響曲第7番 作品105の解説 |
| /music/works/sibelius-violin-concerto/ | シベリウス ヴァイオリン協奏曲 ニ短調 作品47 | シベリウス ヴァイオリン協奏曲 作品47の解説 |
| /music/works/smetana-ma-vlast/ | スメタナ 連作交響詩《わが祖国》 | スメタナ 連作交響詩《わが祖国》（モルダウ）の解説 |
| /music/works/stockhausen-gruppen/ | シュトックハウゼン 3群の管弦楽のための《グルッペン》 | シュトックハウゼン《グルッペン》の解説 |
| /music/works/strauss-j1-radetzky-march/ | ヨハン・シュトラウス1世 《ラデツキー行進曲》作品228 | ヨハン・シュトラウス1世《ラデツキー行進曲》の解説 |
| /music/works/strauss-j2-annen-polka/ | ヨハン・シュトラウス2世 《アンネン・ポルカ》作品117 | ヨハン・シュトラウス2世《アンネン・ポルカ》の解説 |
| /music/works/strauss-j2-blue-danube/ | ヨハン・シュトラウス2世 ワルツ《美しく青きドナウ》作品314 | ヨハン・シュトラウス2世《美しく青きドナウ》の解説 |
| /music/works/strauss-j2-fruhlingsstimmen/ | ヨハン・シュトラウス2世 ワルツ《春の声》作品410 | ヨハン・シュトラウス2世 ワルツ《春の声》の解説 |
| /music/works/strauss-j2-kaiser-walzer/ | ヨハン・シュトラウス2世 ワルツ《皇帝円舞曲》作品437 | ヨハン・シュトラウス2世 ワルツ《皇帝円舞曲》 |
| /music/works/strauss-j2-kunstlerleben/ | ヨハン・シュトラウス2世 ワルツ《芸術家の生涯》作品316 | ヨハン・シュトラウス2世 ワルツ《芸術家の生涯》 |
| /music/works/strauss-j2-pizzicato-polka/ | ヨハン・シュトラウス2世／ヨーゼフ・シュトラウス 《ピツィカート・ポルカ》 | ヨハン＆ヨーゼフ・シュトラウス《ピツィカート・ポルカ》 |
| /music/works/strauss-j2-rosen-aus-dem-suden/ | ヨハン・シュトラウス2世 ワルツ《南国のばら》作品388 | ヨハン・シュトラウス2世 ワルツ《南国のばら》 |
| /music/works/strauss-j2-schatz-walzer/ | ヨハン・シュトラウス2世 《宝のワルツ》作品418 | ヨハン・シュトラウス2世《宝のワルツ》の解説 |
| /music/works/strauss-j2-thunder-lightning/ | ヨハン・シュトラウス2世 ポルカ・シュネル《雷鳴と電光》作品324 | ヨハン・シュトラウス2世 ポルカ・シュネル《雷鳴と電光》 |
| /music/works/strauss-j2-tritsch-tratsch/ | ヨハン・シュトラウス2世 《トリッチ・トラッチ・ポルカ》作品214 | ヨハン・シュトラウス2世《トリッチ・トラッチ・ポルカ》 |
| /music/works/strauss-j2-vienna-woods/ | ヨハン・シュトラウス2世 ワルツ《ウィーンの森の物語》作品325 | ヨハン・シュトラウス2世 ワルツ《ウィーンの森の物語》 |
| /music/works/strauss-j2-wein-weib-gesang/ | ヨハン・シュトラウス2世 ワルツ《酒・女・歌》作品333 | ヨハン・シュトラウス2世 ワルツ《酒・女・歌》 |
| /music/works/strauss-josef-dorfschwalben/ | ヨーゼフ・シュトラウス ワルツ《オーストリアの村つばめ》作品164 | ヨーゼフ・シュトラウス ワルツ《オーストリアの村つばめ》 |
| /music/works/strauss-josef-spharenklange/ | ヨーゼフ・シュトラウス ワルツ《天体の音楽》作品235 | ヨーゼフ・シュトラウス ワルツ《天体の音楽》の解説 |
| /music/works/strauss-r-don-juan/ | リヒャルト・シュトラウス 交響詩《ドン・ファン》 作品20 | リヒャルト・シュトラウス 交響詩《ドン・ファン》 |
| /music/works/strauss-r-four-last-songs/ | R. シュトラウス 《4つの最後の歌》 | R. シュトラウス《4つの最後の歌》の解説 |
| /music/works/strauss-rosenkavalier/ | リヒャルト・シュトラウス オペラ《ばらの騎士》 作品59 | リヒャルト・シュトラウス オペラ《ばらの騎士》 |
| /music/works/strauss-zarathustra/ | リヒャルト・シュトラウス 交響詩《ツァラトゥストラはかく語りき》 作品30 | R.シュトラウス《ツァラトゥストラはかく語りき》の解説 |
| /music/works/stravinsky-firebird/ | ストラヴィンスキー バレエ音楽《火の鳥》（1910年全曲版） | ストラヴィンスキー バレエ音楽《火の鳥》の解説 |
| /music/works/stravinsky-rite-of-spring/ | ストラヴィンスキー バレエ音楽《春の祭典》 | ストラヴィンスキー バレエ音楽《春の祭典》の解説 |
| /music/works/takemitsu-flock/ | 武満徹 鳥は星形の庭に降りる | 武満徹 鳥は星形の庭に降りるの解説 |
| /music/works/takemitsu-november/ | 武満徹 ノヴェンバー・ステップス | 武満徹 ノヴェンバー・ステップスの解説 |
| /music/works/tchaikovsky-1812/ | チャイコフスキー 大序曲《1812年》 変ホ長調 作品49 | チャイコフスキー 大序曲《1812年》作品49の解説 |
| /music/works/tchaikovsky-nutcracker/ | チャイコフスキー バレエ音楽《くるみ割り人形》 作品71 | チャイコフスキー バレエ《くるみ割り人形》の解説 |
| /music/works/tchaikovsky-pc1/ | チャイコフスキー ピアノ協奏曲第1番 変ロ短調 作品23 | チャイコフスキー ピアノ協奏曲第1番 作品23の解説 |
| /music/works/tchaikovsky-rococo-variations/ | チャイコフスキー ロココ風の主題による変奏曲 作品33 | チャイコフスキー ロココ風の主題による変奏曲の解説 |
| /music/works/tchaikovsky-serenade-strings/ | チャイコフスキー 弦楽セレナード ハ長調 作品48 | チャイコフスキー 弦楽セレナード 作品48の解説 |
| /music/works/tchaikovsky-swan/ | チャイコフスキー バレエ音楽《白鳥の湖》 作品20 | チャイコフスキー バレエ音楽《白鳥の湖》の解説 |
| /music/works/tchaikovsky-symphony-2/ | チャイコフスキー 交響曲第2番 ハ短調 作品17《小ロシア》 | チャイコフスキー 交響曲第2番《小ロシア》の解説 |
| /music/works/tchaikovsky-symphony-4/ | チャイコフスキー 交響曲第4番 ヘ短調 作品36 | チャイコフスキー 交響曲第4番 作品36の解説 |
| /music/works/tchaikovsky-symphony-5/ | チャイコフスキー 交響曲第5番 ホ短調 作品64 | チャイコフスキー 交響曲第5番 作品64の解説 |
| /music/works/tchaikovsky-symphony-6/ | チャイコフスキー 交響曲第6番 ロ短調 作品74《悲愴》 | チャイコフスキー 交響曲第6番 作品74《悲愴》の解説 |
| /music/works/tchaikovsky-violin-concerto/ | チャイコフスキー ヴァイオリン協奏曲 ニ長調 作品35 | チャイコフスキー ヴァイオリン協奏曲 作品35の解説 |
| /music/works/telemann-tafelmusik/ | テレマン ターフェルムジーク（食卓の音楽）《ミュジック・ド・ターブル》 | テレマン ターフェルムジーク（食卓の音楽）の解説 |
| /music/works/vaughan-williams-tallis/ | ヴォーン・ウィリアムズ 《トマス・タリスの主題による幻想曲》 | ヴォーン・ウィリアムズ《トマス・タリスの主題による幻想曲》 |
| /music/works/verdi-aida/ | ヴェルディ オペラ《アイーダ》 | ヴェルディ オペラ《アイーダ》の解説 |
| /music/works/verdi-otello/ | ヴェルディ オペラ《オテロ》 | ヴェルディ オペラ《オテロ》の解説 |
| /music/works/verdi-rigoletto/ | ヴェルディ オペラ《リゴレット》 | ヴェルディ オペラ《リゴレット》の解説 |
| /music/works/villa-lobos-bachianas-5/ | ヴィラ＝ロボス 《ブラジル風バッハ》第5番（ソプラノとチェロ8部のための） | ヴィラ＝ロボス《ブラジル風バッハ》第5番の解説 |
| /music/works/vivaldi-four-seasons/ | ヴィヴァルディ ヴァイオリン協奏曲集《四季》 作品8 第1〜4番 | ヴィヴァルディ ヴァイオリン協奏曲集《四季》の解説 |
| /music/works/vivaldi-gloria/ | ヴィヴァルディ グローリア ニ長調 RV 589 | ヴィヴァルディ グローリア RV 589の解説 |
| /music/works/wagner-parsifal/ | ワーグナー 舞台神聖祝典劇《パルジファル》 | ワーグナー 舞台神聖祝典劇《パルジファル》の解説 |
| /music/works/wagner-ring-walkure/ | ワーグナー ワルキューレの騎行（楽劇《ワルキューレ》第3幕より） WWV 86B | ワーグナー「ワルキューレの騎行」の解説 |
| /music/works/wagner-tristan/ | ワーグナー 楽劇《トリスタンとイゾルデ》 WWV 90 | ワーグナー 楽劇《トリスタンとイゾルデ》の解説 |
| /music/works/weber-freischutz/ | ウェーバー 歌劇《魔弾の射手》作品77 | ウェーバー 歌劇《魔弾の射手》作品77の解説 |
| /music/works/webern-op6/ | ウェーベルン ヴェーベルン 管弦楽のための6つの小品 作品6 | ヴェーベルン 管弦楽のための6つの小品 作品6の解説 |
| /music/works/webern-strauss-schatz-walzer/ | ウェーベルン編曲 ヨハン・シュトラウス2世《宝のワルツ》（ピアノ・ハルモニウム・弦楽四重奏版） | ウェーベルン編曲 J.シュトラウス2世《宝のワルツ》 |

### 作曲家（113）

| 頁 | 前 | 後 |
|---|---|---|
| /music/composers/adams/ | ジョン・アダムズ | ジョン・アダムズ（1947–）｜《中国のニクソン》の作曲家 |
| /music/composers/bach-cpe/ | カール・フィリップ・エマヌエル・バッハ | C.P.E.バッハ（1714–1788）｜J.S.バッハの次男、鍵盤奏者 |
| /music/composers/bach-js/ | ヨハン・ゼバスティアン・バッハ | J.S.バッハ（1685–1750）｜受難曲・カンタータ・平均律 |
| /music/composers/barber/ | サミュエル・バーバー | バーバー（1910–1981）｜《弦楽のためのアダージョ》 |
| /music/composers/bartok/ | バルトーク・ベーラ | バルトーク（1881–1945）｜民謡研究と弦楽四重奏曲 |
| /music/composers/beethoven/ | ルートヴィヒ・ヴァン・ベートーヴェン | ベートーヴェン（1770–1827）｜生涯と交響曲9曲 |
| /music/composers/bellini/ | ヴィンチェンツォ・ベッリーニ | ベッリーニ（1801–1835）｜《ノルマ》《夢遊病の女》 |
| /music/composers/berg/ | アルバン・ベルク | ベルク（1885–1935）｜《ヴォツェック》の作曲家 |
| /music/composers/berlioz/ | エクトル・ベルリオーズ | ベルリオーズ（1803–1869）｜《幻想交響曲》の作曲家 |
| /music/composers/bernstein/ | レナード・バーンスタイン | バーンスタイン（1918–1990）｜指揮者・作曲家 |
| /music/composers/bizet/ | ジョルジュ・ビゼー | ビゼー（1838–1875）｜《カルメン》《アルルの女》 |
| /music/composers/boccherini/ | ルイジ・ボッケリーニ | ボッケリーニ（1743–1805）｜弦楽五重奏曲とチェロ |
| /music/composers/borodin/ | アレクサンドル・ボロディン | ボロディン（1833–1887）｜《イーゴリ公》を書いた化学者 |
| /music/composers/boulez/ | ピエール・ブーレーズ | ブーレーズ（1925–2016）｜作曲家・指揮者、IRCAM の創設者 |
| /music/composers/brahms/ | ヨハネス・ブラームス | ブラームス（1833–1897）｜生涯と4曲の交響曲 |
| /music/composers/britten/ | ベンジャミン・ブリテン | ブリテン（1913–1976）｜オペラと《戦争レクイエム》 |
| /music/composers/bruch/ | マックス・ブルッフ | ブルッフ（1838–1920）｜ヴァイオリン協奏曲第1番 |
| /music/composers/bruckner/ | アントン・ブルックナー | ブルックナー（1824–1896）｜9曲の交響曲とオルガン |
| /music/composers/buxtehude/ | ディートリヒ・ブクステフーデ | ブクステフーデ（1637頃–1707）｜オルガン奏者・作曲家 |
| /music/composers/byrd/ | ウィリアム・バード | バード（1540頃–1623）｜イングランドのミサ曲と鍵盤曲 |
| /music/composers/cage/ | ジョン・ケージ | ケージ（1912–1992）｜《4分33秒》と偶然性の音楽 |
| /music/composers/chopin/ | フレデリック・ショパン | ショパン（1810–1849）｜練習曲・夜想曲・ポロネーズ |
| /music/composers/clementi/ | ムツィオ・クレメンティ | クレメンティ（1752–1832）｜ピアノ・ソナタと練習曲 |
| /music/composers/copland/ | アーロン・コープランド | コープランド（1900–1990）｜《アパラチアの春》 |
| /music/composers/corelli/ | アルカンジェロ・コレッリ | コレッリ（1653–1713）｜合奏協奏曲とトリオ・ソナタ |
| /music/composers/couperin-f/ | フランソワ・クープラン | F.クープラン（1668–1733）｜《クラヴサン曲集》4巻 |
| /music/composers/dan-ikuma/ | 團伊玖磨 | 團伊玖磨（1924–2001）｜オペラ《夕鶴》の作曲家 |
| /music/composers/debussy/ | クロード・ドビュッシー | ドビュッシー（1862–1918）｜《海》とピアノの前奏曲集 |
| /music/composers/donizetti/ | ガエターノ・ドニゼッティ | ドニゼッティ（1797–1848）｜オペラ70作以上 |
| /music/composers/dvorak/ | アントニーン・ドヴォルザーク | ドヴォルザーク（1841–1904）｜《新世界より》の作曲家 |
| /music/composers/elgar/ | エドワード・エルガー | エルガー（1857–1934）｜《エニグマ変奏曲》の作曲家 |
| /music/composers/enescu/ | ジョルジェ・エネスク | エネスク（1881–1955）｜作曲家・ヴァイオリン奏者 |
| /music/composers/falla/ | マヌエル・デ・ファリャ | ファリャ（1876–1946）｜《三角帽子》《恋は魔術師》 |
| /music/composers/faure/ | ガブリエル・フォーレ | フォーレ（1845–1924）｜《レクイエム》と歌曲 |
| /music/composers/franck/ | セザール・フランク | フランク（1822–1890）｜交響曲とヴァイオリン・ソナタ |
| /music/composers/gershwin/ | ジョージ・ガーシュウィン | ガーシュウィン（1898–1937）｜《ラプソディ・イン・ブルー》 |
| /music/composers/glass/ | フィリップ・グラス | グラス（1937–）｜《浜辺のアインシュタイン》の作曲家 |
| /music/composers/gluck/ | クリストフ・ヴィリバルト・グルック | グルック（1714–1787）｜《オルフェオとエウリディーチェ》 |
| /music/composers/gorecki/ | ヘンリク・グレツキ | グレツキ（1933–2010）｜《悲歌のシンフォニー》 |
| /music/composers/grieg/ | エドヴァルド・グリーグ | グリーグ（1843–1907）｜《ペール・ギュント》の作曲家 |
| /music/composers/handel/ | ゲオルク・フリードリヒ・ヘンデル | ヘンデル（1685–1759）｜《メサイア》《水上の音楽》 |
| /music/composers/haydn/ | フランツ・ヨーゼフ・ハイドン | ハイドン（1732–1809）｜交響曲104曲と弦楽四重奏曲 |
| /music/composers/hindemith/ | パウル・ヒンデミット | ヒンデミット（1895–1963）｜交響曲《画家マティス》 |
| /music/composers/holst/ | グスターヴ・ホルスト | ホルスト（1874–1934）｜組曲《惑星》の作曲家 |
| /music/composers/hosokawa/ | 細川俊夫 | 細川俊夫（1955–）｜オペラ《班女》《松風》 |
| /music/composers/hummel/ | ヨハン・ネポムク・フンメル | フンメル（1778–1837）｜トランペット協奏曲とピアノ |
| /music/composers/ifukube/ | 伊福部昭 | 伊福部昭（1914–2006）｜《ゴジラ》の作曲家 |
| /music/composers/ives/ | チャールズ・アイヴズ | アイヴズ（1874–1954）｜《答えのない質問》の作曲家 |
| /music/composers/janacek/ | レオシュ・ヤナーチェク | ヤナーチェク（1854–1928）｜《イェヌーファ》の作曲家 |
| /music/composers/josquin/ | ジョスカン・デ・プレ | ジョスカン・デ・プレ（1450頃–1521）｜フランドル楽派 |
| /music/composers/kodaly/ | ゾルターン・コダーイ | コダーイ（1882–1967）｜民謡研究と音楽教育 |
| /music/composers/lanner/ | ヨーゼフ・ランナー | ランナー（1801–1843）｜ウィーンのワルツ |
| /music/composers/lassus/ | オルランド・ディ・ラッソ | ラッソ（1532頃–1594）｜モテットとマドリガーレ |
| /music/composers/ligeti/ | ジェルジ・リゲティ | リゲティ（1923–2006）｜《アトモスフェール》の作曲家 |
| /music/composers/liszt/ | フランツ・リスト | リスト（1811–1886）｜交響詩とピアノ・ソナタ ロ短調 |
| /music/composers/lully/ | ジャン＝バティスト・リュリ | リュリ（1632–1687）｜ルイ14世の宮廷の作曲家 |
| /music/composers/lutoslawski/ | ヴィトルト・ルトスワフスキ | ルトスワフスキ（1913–1994）｜《管弦楽のための協奏曲》 |
| /music/composers/machaut/ | ギヨーム・ド・マショー | マショー（1300頃–1377）｜《ノートルダム・ミサ》 |
| /music/composers/mahler/ | グスタフ・マーラー | マーラー（1860–1911）｜交響曲第1〜9番と《大地の歌》 |
| /music/composers/massenet/ | ジュール・マスネ | マスネ（1842–1912）｜《マノン》《タイス》 |
| /music/composers/mendelssohn/ | フェリックス・メンデルスゾーン | メンデルスゾーン（1809–1847）｜ヴァイオリン協奏曲 |
| /music/composers/messiaen/ | オリヴィエ・メシアン | メシアン（1908–1992）｜《世の終わりのための四重奏曲》 |
| /music/composers/monteverdi/ | クラウディオ・モンテヴェルディ | モンテヴェルディ（1567–1643）｜《オルフェオ》の作曲家 |
| /music/composers/mozart-wa/ | ヴォルフガング・アマデウス・モーツァルト | モーツァルト（1756–1791）｜《フィガロの結婚》《魔笛》 |
| /music/composers/mussorgsky/ | モデスト・ムソルグスキー | ムソルグスキー（1839–1881）｜《展覧会の絵》の作曲家 |
| /music/composers/nielsen/ | カール・ニルセン | ニルセン（1865–1931）｜6曲の交響曲 |
| /music/composers/orff/ | カール・オルフ | オルフ（1895–1982）｜《カルミナ・ブラーナ》と音楽教育 |
| /music/composers/paganini/ | ニコロ・パガニーニ | パガニーニ（1782–1840）｜《24のカプリース》 |
| /music/composers/palestrina/ | ジョヴァンニ・ピエルルイジ・ダ・パレストリーナ | パレストリーナ（1525頃–1594）｜ミサ曲とモテット |
| /music/composers/part/ | アルヴォ・ペルト | ペルト（1935–）｜ティンティナブリ様式と《鏡の中の鏡》 |
| /music/composers/penderecki/ | クシシュトフ・ペンデレツキ | ペンデレツキ（1933–2020）｜《広島の犠牲者に捧げる哀歌》 |
| /music/composers/pergolesi/ | ジョヴァンニ・バッティスタ・ペルゴレージ | ペルゴレージ（1710–1736）｜《スターバト・マーテル》 |
| /music/composers/poulenc/ | フランシス・プーランク | プーランク（1899–1963）｜「六人組」の作曲家 |
| /music/composers/prokofiev/ | セルゲイ・プロコフィエフ | プロコフィエフ（1891–1953）｜《ピーターと狼》の作曲家 |
| /music/composers/puccini/ | ジャコモ・プッチーニ | プッチーニ（1858–1924）｜《トスカ》《蝶々夫人》 |
| /music/composers/purcell/ | ヘンリー・パーセル | パーセル（1659頃–1695）｜《ディドとエネアス》 |
| /music/composers/rachmaninoff/ | セルゲイ・ラフマニノフ | ラフマニノフ（1873–1943）｜ピアノ協奏曲第2番・第3番 |
| /music/composers/rameau/ | ジャン＝フィリップ・ラモー | ラモー（1683–1764）｜『和声論』と抒情悲劇 |
| /music/composers/ravel/ | モーリス・ラヴェル | ラヴェル（1875–1937）｜《ボレロ》《ダフニスとクロエ》 |
| /music/composers/reich/ | スティーヴ・ライヒ | ライヒ（1936–）｜ミニマル・ミュージックと「フェイズ」 |
| /music/composers/respighi/ | オットリーノ・レスピーギ | レスピーギ（1879–1936）｜《ローマの松》の作曲家 |
| /music/composers/rimsky-korsakov/ | ニコライ・リムスキー＝コルサコフ | リムスキー＝コルサコフ（1844–1908）｜《シェエラザード》 |
| /music/composers/rossini/ | ジョアキーノ・ロッシーニ | ロッシーニ（1792–1868）｜《セビリャの理髪師》 |
| /music/composers/saint-saens/ | カミーユ・サン＝サーンス | サン＝サーンス（1835–1921）｜《動物の謝肉祭》 |
| /music/composers/salieri/ | アントニオ・サリエリ | サリエリ（1750–1825）｜ウィーンの宮廷楽長 |
| /music/composers/satie/ | エリック・サティ | サティ（1866–1925）｜《ジムノペディ》《グノシエンヌ》 |
| /music/composers/scarlatti-d/ | ドメニコ・スカルラッティ | D.スカルラッティ（1685–1757）｜鍵盤ソナタ555曲 |
| /music/composers/schnittke/ | アルフレート・シュニトケ | シュニトケ（1934–1998）｜「多様式」と合奏協奏曲 |
| /music/composers/schoenberg/ | アルノルト・シェーンベルク | シェーンベルク（1874–1951）｜十二音技法の作曲家 |
| /music/composers/schubert/ | フランツ・シューベルト | シューベルト（1797–1828）｜600曲を超える歌曲と交響曲 |
| /music/composers/schumann-r/ | ロベルト・シューマン | シューマン（1810–1856）｜ピアノ曲と歌曲集《詩人の恋》 |
| /music/composers/schutz/ | ハインリヒ・シュッツ | シュッツ（1585–1672）｜《ダヴィデの詩編》と受難曲 |
| /music/composers/scriabin/ | アレクサンドル・スクリャービン | スクリャービン（1872–1915）｜《法悦の詩》の作曲家 |
| /music/composers/shostakovich/ | ドミートリイ・ショスタコーヴィチ | ショスタコーヴィチ（1906–1975）｜交響曲15曲 |
| /music/composers/sibelius/ | ジャン・シベリウス | シベリウス（1865–1957）｜《フィンランディア》の作曲家 |
| /music/composers/smetana/ | ベドルジハ・スメタナ | スメタナ（1824–1884）｜《わが祖国》《売られた花嫁》 |
| /music/composers/stockhausen/ | カールハインツ・シュトックハウゼン | シュトックハウゼン（1928–2007）｜《グルッペン》 |
| /music/composers/strauss-j1/ | ヨハン・シュトラウス1世 | ヨハン・シュトラウス1世（1804–1849）｜《ラデツキー行進曲》 |
| /music/composers/strauss-j2/ | ヨハン・シュトラウス2世 | ヨハン・シュトラウス2世（1825–1899）｜《美しく青きドナウ》 |
| /music/composers/strauss-josef/ | ヨーゼフ・シュトラウス | ヨーゼフ・シュトラウス（1827–1870）｜《天体の音楽》 |
| /music/composers/strauss-r/ | リヒャルト・シュトラウス | R.シュトラウス（1864–1949）｜交響詩と《ばらの騎士》 |
| /music/composers/stravinsky/ | イーゴリ・ストラヴィンスキー | ストラヴィンスキー（1882–1971）｜《春の祭典》《火の鳥》 |
| /music/composers/takemitsu/ | 武満徹 | 武満徹（1930–1996）｜《ノヴェンバー・ステップス》 |
| /music/composers/tchaikovsky/ | ピョートル・イリイチ・チャイコフスキー | チャイコフスキー（1840–1893）｜《白鳥の湖》と交響曲6曲 |
| /music/composers/telemann/ | ゲオルク・フィリップ・テレマン | テレマン（1681–1767）｜《ターフェルムジーク》 |
| /music/composers/vaughan-williams/ | レイフ・ヴォーン・ウィリアムズ | ヴォーン・ウィリアムズ（1872–1958）｜《揚げひばり》 |
| /music/composers/verdi/ | ジュゼッペ・ヴェルディ | ヴェルディ（1813–1901）｜《椿姫》《アイーダ》 |
| /music/composers/villa-lobos/ | エイトル・ヴィラ＝ロボス | ヴィラ＝ロボス（1887–1959）｜《ブラジル風バッハ》 |
| /music/composers/vivaldi/ | アントニオ・ヴィヴァルディ | ヴィヴァルディ（1678–1741）｜《四季》と約500曲の協奏曲 |
| /music/composers/wagner/ | リヒャルト・ワーグナー | ワーグナー（1813–1883）｜《ニーベルングの指環》と楽劇 |
| /music/composers/weber/ | カール・マリア・フォン・ウェーバー | ウェーバー（1786–1826）｜《魔弾の射手》の作曲家 |
| /music/composers/webern/ | アントン・ウェーベルン | ウェーベルン（1883–1945）｜十二音技法と短い形式 |
| /music/composers/yamada-kosaku/ | 山田耕筰 | 山田耕筰（1886–1965）｜《赤とんぼ》《この道》 |

### 音楽の入門（5）

| 頁 | 前 | 後 |
|---|---|---|
| /music/intro/ | 入門 | クラシック音楽入門｜はじめての方へ |
| /music/intro/concert-basics/ | 演奏会の楽しみ方 | クラシックコンサートの服装・拍手のタイミング・マナー |
| /music/intro/eras-basics/ | 時代ごとの聴きどころ | バロック・古典派・ロマン派・近代の違いと聴きどころ |
| /music/intro/genres-basics/ | 交響曲・協奏曲・ソナタの違い | 交響曲と協奏曲の違い｜ソナタ・序曲・交響詩・室内楽 |
| /music/intro/orchestra-basics/ | オーケストラの楽器と並び | オーケストラの楽器の配置と種類｜弦・木管・金管・打楽器 |

### 美術の入門（3）

| 頁 | 前 | 後 |
|---|---|---|
| /art/basics/ | 入門 | 美術入門｜はじめての方へ |
| /art/basics/how-to-look-at-paintings/ | 絵の見方の基本 | 絵の見方の基本｜説明札・主題・技法・構図の順に見る |
| /art/basics/western-art-history-basics/ | 西洋美術の流れ | 西洋美術史の流れ｜ルネサンスから印象派・20世紀まで |

### 楽典と理論（16）

| 頁 | 前 | 後 |
|---|---|---|
| /music/theory/ | 楽典と理論 | 楽典と音楽理論｜読む順の記事一覧 |
| /music/theory/chords/ | 和音 | 和音とは｜三和音・七の和音・転回形・和音記号 |
| /music/theory/harmonic-function-and-cadences/ | 和声の機能と終止 | 和声の機能と終止（カデンツ）｜主・下属・属の働き |
| /music/theory/intervals/ | 音程 | 音程とは｜度数と長・短・完全・増・減の呼び方 |
| /music/theory/keys-and-key-signatures/ | 調と調号 | 調と調号｜♯・♭の付き方と五度圏 |
| /music/theory/modulation/ | 転調 | 転調とは｜曲の途中で別の調に移るしくみ |
| /music/theory/music-theory-basics/ | 楽典と理論の基礎——音名から総譜の読み方まで | 楽典の基礎｜音名から総譜の読み方まで |
| /music/theory/musical-forms/ | 楽曲の形式 | 楽曲の形式｜二部・三部・ロンド・ソナタ・変奏・フーガ |
| /music/theory/non-chord-tones/ | 非和声音 | 非和声音とは｜和音に含まれない音の7種類 |
| /music/theory/note-names/ | 音名と階名 | 音名と階名の違い｜日・英・独・伊の呼び方 |
| /music/theory/note-values-and-meter/ | 音価と拍子 | 音価と拍子｜音符の長さと拍子記号の読み方 |
| /music/theory/scales/ | 音階 | 音階とは｜長音階・3つの短音階・教会旋法 |
| /music/theory/score-reading-and-transposing-instruments/ | 移調楽器とスコアの読み方 | 移調楽器とスコア（総譜）の読み方 |
| /music/theory/staff-and-clefs/ | 五線と音部記号 | 五線と音部記号｜ト音記号・ヘ音記号・ハ音記号 |
| /music/theory/tempo-dynamics-expression/ | 速度・強弱・発想の用語 | 速度・強弱・発想の用語｜楽譜のイタリア語の読み方 |
| /music/theory/theory-guide/ | 楽典の目次 | 楽典の目次｜楽譜の読み方を13の頁で順に |

### 用語集（1）

| 頁 | 前 | 後 |
|---|---|---|
| /music/glossary/ | 音楽用語集 | 音楽用語集｜通奏低音・カストラート・十二音技法ほか |

### 時代（7）

| 頁 | 前 | 後 |
|---|---|---|
| /music/eras/ancient/ | 古代・中世（〜1400年） | 古代・中世の音楽（〜1400年）｜聖歌から多声音楽へ |
| /music/eras/baroque/ | バロック（1600–1750） | バロック音楽（1600〜1750年）｜特徴・作曲家・作品 |
| /music/eras/classical/ | 古典派（1750–1820） | 古典派音楽（1750〜1820年）｜特徴・作曲家・作品 |
| /music/eras/contemporary/ | 現代（1945〜） | 現代音楽（1945年〜）｜特徴・作曲家・作品 |
| /music/eras/modern/ | 近代（1900–1945） | 近代音楽（1900〜1945年）｜特徴・作曲家・作品 |
| /music/eras/renaissance/ | ルネサンス（1400–1600） | ルネサンス音楽（1400〜1600年）｜特徴・作曲家・作品 |
| /music/eras/romantic/ | ロマン派（1820–1900） | ロマン派音楽（1820〜1900年）｜特徴・作曲家・作品 |

### 形式と概念（8）

| 頁 | 前 | 後 |
|---|---|---|
| /music/concepts/concept-concerto/ | 協奏曲 | 協奏曲とは｜独奏とオーケストラが対比する器楽曲 |
| /music/concepts/concept-counterpoint/ | 対位法 | 対位法とは｜複数の旋律を同時に組み合わせる技法 |
| /music/concepts/concept-fugue/ | フーガ | フーガとは｜主題を声部が順に模倣する作曲の方法 |
| /music/concepts/concept-key-tonality/ | 調性 | 調性とは｜主音を中心に音と和音を組織する原理 |
| /music/concepts/concept-opera/ | オペラ | オペラとは｜全体が音楽で進む劇とその始まり |
| /music/concepts/concept-orchestra/ | オーケストラ | オーケストラとは｜編成と名前の由来 |
| /music/concepts/concept-sonata-form/ | ソナタ形式 | ソナタ形式とは｜提示部・展開部・再現部 |
| /music/concepts/concept-symphony/ | 交響曲 | 交響曲とは｜オーケストラのための多楽章の曲 |

### 音楽史（33）

| 頁 | 前 | 後 |
|---|---|---|
| /music/history/ | 音楽史 | 西洋音楽史の記事一覧 |
| /music/history/bach-life-and-works/ | バッハを知る | バッハの生涯と代表作｜最初に聴く3曲 |
| /music/history/baroque-forms/ | バロックの形式 | バロック音楽の形式｜通奏低音・組曲・合奏協奏曲 |
| /music/history/baroque-music/ | バロックの音楽——通奏低音から《音楽の捧げもの》まで | バロック音楽の歴史｜通奏低音から《音楽の捧げもの》まで |
| /music/history/beethoven-life/ | ベートーヴェンの生涯 | ベートーヴェンの生涯と代表作｜最初に聴く3曲 |
| /music/history/cage-and-sound-experiments/ | ケージと音の実験 | ケージと音の実験｜《4分33秒》・プリペアド・ピアノ・偶然性 |
| /music/history/chopin-and-liszt/ | ショパンとリスト——サロンのピアノと演奏会のピアノ | ショパンとリスト｜サロンのピアノと演奏会のピアノ |
| /music/history/classical-era-music/ | 古典派の音楽——公開演奏会、交響曲、弦楽四重奏曲 | 古典派音楽の歴史｜公開演奏会・交響曲・弦楽四重奏曲 |
| /music/history/debussy-and-ravel/ | ドビュッシーとラヴェル | ドビュッシーとラヴェル｜「印象主義」と呼ばれた響き |
| /music/history/early-romantics/ | ロマン派の幕開け——シューベルト、メンデルスゾーン、シューマン、ベルリオーズ | 初期ロマン派｜シューベルト・メンデルスゾーン・シューマン |
| /music/history/gregorian-chant-and-notation/ | 聖歌と楽譜のはじまり——グレゴリオ聖歌、ネウマ、グイードの譜線 | グレゴリオ聖歌と楽譜のはじまり｜ネウマとグイードの譜線 |
| /music/history/handel-and-vivaldi/ | ヘンデルとヴィヴァルディ | ヘンデルとヴィヴァルディ｜《メサイア》と《四季》の時代 |
| /music/history/instruments-printing-and-early-opera/ | 楽器・印刷・オペラ | 楽器・楽譜の印刷・オペラの誕生｜1600年前後の変化 |
| /music/history/italian-opera/ | イタリア・オペラの名作——ロッシーニからプッチーニまで | イタリア・オペラの名作｜ロッシーニからプッチーニまで |
| /music/history/japanese-composers/ | 日本の作曲家たち | 日本の作曲家｜瀧廉太郎から細川俊夫まで |
| /music/history/japanese-reception-of-western-music/ | 日本の洋楽受容 | 日本の洋楽受容｜軍楽隊・唱歌から交響楽団まで |
| /music/history/late-romantic-music/ | 後期ロマン派 | 後期ロマン派の音楽｜楽劇・交響詩・大編成の交響曲 |
| /music/history/mahler-and-strauss/ | マーラーとR.シュトラウス | マーラーとR.シュトラウス｜交響曲と交響詩・歌劇 |
| /music/history/medieval-music/ | 中世の音楽——聖歌の写本からアルス・スブティリオルまで | 中世音楽の歴史｜聖歌の写本からアルス・スブティリオルまで |
| /music/history/minimal-music/ | 反復と祈りの音楽——ミニマル・ミュージックとペルト、グレツキ | ミニマル・ミュージックとは｜ライヒ・グラス・ペルト |
| /music/history/mozart-life/ | モーツァルトの生涯 | モーツァルトの生涯と代表作｜最初に聴く3曲 |
| /music/history/national-schools/ | 国民楽派——ロシア、ボヘミア、北欧 | 国民楽派とは｜ロシア・ボヘミア・北欧の作曲家と作品 |
| /music/history/nicknamed-masterpieces/ | 通称で知る名曲 | 通称で知る名曲｜《運命》《月光》《皇帝》の名の由来 |
| /music/history/renaissance-music/ | ルネサンスの音楽——フランドル楽派、トリエント公会議、マドリガーレ | ルネサンス音楽の歴史｜フランドル楽派とマドリガーレ |
| /music/history/renaissance-polyphony/ | ルネサンスの声楽——ミサ曲、モテット、マドリガーレ | ルネサンスの声楽｜ミサ曲・モテット・マドリガーレ |
| /music/history/romantic-era-music/ | ロマン派の音楽——交響曲の問題、標題と絶対音楽、新ドイツ派、国民楽派、出版 | ロマン派音楽の歴史｜標題音楽と絶対音楽、国民楽派 |
| /music/history/schoenberg-and-bartok/ | シェーンベルクとバルトーク——ウィーンの無調とハンガリーの民謡 | シェーンベルクとバルトーク｜無調と民謡 |
| /music/history/shostakovich/ | ショスタコーヴィチ | ショスタコーヴィチの生涯と代表作｜最初に聴く3曲 |
| /music/history/stravinsky-and-prokofiev/ | ストラヴィンスキーとプロコフィエフ——バレエ・リュスからソ連まで | ストラヴィンスキーとプロコフィエフ｜亡命と帰国 |
| /music/history/twentieth-century-music/ | 20世紀の音楽——調性の崩壊、新ウィーン楽派、新古典主義、戦後前衛、ミニマル、録音 | 20世紀音楽の歴史｜無調・十二音技法・戦後前衛・ミニマル |
| /music/history/wagner-and-brahms/ | ワーグナーとブラームス | ワーグナーとブラームス｜19世紀後半のドイツの論争 |
| /music/history/western-music-history-guide/ | 音楽史の目次 | 西洋音楽史の目次｜中世から現代、日本の洋楽受容まで |
| /music/history/western-music-history/ | 西洋音楽史の通史——古代ギリシャの音律論から20世紀後半まで | 西洋音楽史の通史｜古代ギリシャから20世紀後半まで |

### オーケストラ史（3）

| 頁 | 前 | 後 |
|---|---|---|
| /music/orchestra/ | オーケストラ史 | オーケストラの歴史｜記事一覧 |
| /music/orchestra/history-of-the-orchestra/ | オーケストラの歴史——宮廷の弦楽合奏から放送・録音の時代まで | オーケストラの歴史｜宮廷の合奏から録音の時代まで |
| /music/orchestra/oshikatsu-classical/ | クラシックの推し活ガイド | クラシックの推し活ガイド｜推しの見つけ方と撮影ルール |

### 楽器（2）

| 頁 | 前 | 後 |
|---|---|---|
| /music/instruments/ | 楽器 | オーケストラの楽器｜記事一覧 |
| /music/instruments/orchestral-instruments/ | オーケストラの楽器——起源・構造・音域・移調・ピッチ | オーケストラの楽器｜起源・構造・音域・移調楽器 |

### 指揮者（2）

| 頁 | 前 | 後 |
|---|---|---|
| /music/conductors/ | 指揮者の歴史と役割 | 指揮者の歴史と役割｜記事一覧 |
| /music/conductors/history-of-conducting/ | 指揮者の歴史と役割——タクトゥスから音楽監督まで | 指揮者の歴史と役割｜拍打ちから音楽監督まで |

### 古楽（2）

| 頁 | 前 | 後 |
|---|---|---|
| /music/early/ | 古楽 | 古楽｜記事一覧 |
| /music/early/early-music-and-historical-performance/ | 古楽とピリオド奏法——バッハ復興から歴史的情報にもとづく演奏まで | 古楽とピリオド奏法｜バッハ復興から歴史的な演奏まで |

### オペラ（2）

| 頁 | 前 | 後 |
|---|---|---|
| /music/opera/ | オペラ | オペラの歴史｜記事一覧 |
| /music/opera/history-of-opera/ | オペラの歴史——フィレンツェのカメラータから20世紀まで | オペラの歴史｜フィレンツェのカメラータから20世紀まで |

### 画家（1）

| 頁 | 前 | 後 |
|---|---|---|
| /art/artists/ | 画家 | 画家の一覧｜生涯と代表作 |

### 名品（47）

| 頁 | 前 | 後 |
|---|---|---|
| /art/artworks/caravaggio-musicians/ | 《音楽家たち》——カラヴァッジョがデル・モンテ枢機卿の家で描いた初期の作品 | カラヴァッジョ《音楽家たち》｜メトロポリタン美術館 |
| /art/artworks/durer-melencolia/ | 《メレンコリアI》——デューラーの三大銅版画の一つ | デューラー《メレンコリアI》｜メトロポリタン美術館 |
| /art/artworks/durer-self-portrait-1500/ | 《1500年の自画像》——デューラーが28歳の自分を正面から描いた板絵 | デューラー《1500年の自画像》｜アルテ・ピナコテーク |
| /art/artworks/eitoku-hinoki/ | 《檜図屏風》——狩野永徳が最晩年に描いた金地の大きな檜 | 狩野永徳《檜図屏風》｜東京国立博物館 |
| /art/artworks/eitoku-karajishi/ | 《唐獅子図屏風》——狩野永徳の右隻と、狩野常信が後に描いた左隻 | 狩野永徳《唐獅子図屏風》｜皇居三の丸尚蔵館 |
| /art/artworks/goya-third-of-may/ | 《1808年5月3日、マドリード》——ゴヤが描いた市民の処刑 | ゴヤ《1808年5月3日、マドリード》｜プラド美術館 |
| /art/artworks/hiroshige-asakusa-tanbo-torinomachi/ | 《名所江戸百景 浅草田甫酉の町詣》——広重が吉原の二階から描いた、窓辺の白い猫と酉の市 | 歌川広重《名所江戸百景 浅草田甫酉の町詣》｜東京富士美術館 |
| /art/artworks/hoitsu-natsuaki-kusa/ | 《夏秋草図屏風》——酒井抱一が光琳の《風神雷神図屏風》の裏に描いた草花 | 酒井抱一《夏秋草図屏風》｜東京国立博物館 |
| /art/artworks/hokusai-great-wave/ | 《冨嶽三十六景 神奈川沖浪裏》——葛飾北斎の大波と富士 | 葛飾北斎《冨嶽三十六景 神奈川沖浪裏》｜東京国立博物館 |
| /art/artworks/jakuchu-doshoku-saie/ | 《動植綵絵》——伊藤若冲が約10年かけて描いた30幅の花鳥画 | 伊藤若冲《動植綵絵》｜皇居三の丸尚蔵館 |
| /art/artworks/kandinsky-composition-8/ | 《コンポジション8》——カンディンスキーがバウハウス時代に描いた幾何学的な抽象画 | カンディンスキー《コンポジション8》 |
| /art/artworks/klimt-kiss/ | 《接吻（恋人たち）》——クリムトが金箔と油彩で描いたベルヴェデーレの代表作 | クリムト《接吻（恋人たち）》｜ベルヴェデーレ |
| /art/artworks/korin-kakitsubata/ | 《燕子花図屏風》——尾形光琳が金地に燕子花の群れを描いた国宝 | 尾形光琳《燕子花図屏風》｜根津美術館 |
| /art/artworks/kuroda-dokusho/ | 《読書》——黒田清輝がフランス留学中に描きサロンに入選した油彩画 | 黒田清輝《読書》｜東京国立博物館 |
| /art/artworks/kuroda-kohan/ | 《湖畔》——黒田清輝が箱根・芦ノ湖で描いた浴衣の女性 | 黒田清輝《湖畔》｜東京国立博物館 |
| /art/artworks/leonardo-belle-ferronniere/ | 《美しきフェロニエール》——横顔の時代に、斜めから描かれたミラノの女性 | レオナルド・ダ・ヴィンチ《美しきフェロニエール》 |
| /art/artworks/leonardo-ginevra/ | 《ジネヴラ・デ・ベンチ》——南北アメリカにただ一つあるレオナルドの絵 | レオナルド・ダ・ヴィンチ《ジネヴラ・デ・ベンチ》 |
| /art/artworks/leonardo-mona-lisa/ | 《モナ・リザ》——レオナルドが死ぬまで手元に置いたリザ・ゲラルディーニの肖像 | レオナルド・ダ・ヴィンチ《モナ・リザ》｜ルーヴル美術館 |
| /art/artworks/manet-dejeuner/ | 《草上の昼食》——マネが1863年の落選展で騒ぎを起こした大作 | マネ《草上の昼食》｜オルセー美術館 |
| /art/artworks/matisse-dance/ | 《ダンス（I）》——マティスがシチューキンの注文のために描いた習作 | マティス《ダンス（I）》｜ニューヨーク近代美術館 |
| /art/artworks/michelangelo-sistine-ceiling/ | システィーナ礼拝堂天井画——ミケランジェロが1508〜12年に描いた創世記 | ミケランジェロ システィーナ礼拝堂天井画｜ヴァチカン美術館 |
| /art/artworks/millet-gleaners/ | 《落穂拾い》——ミレーが描いた、収穫の済んだ畑で穂を拾う3人の女性 | ミレー《落穂拾い》｜オルセー美術館 |
| /art/artworks/mondrian-broadway/ | 《ブロードウェイ・ブギウギ》——モンドリアンがニューヨークで音楽のリズムを描いた絵 | モンドリアン《ブロードウェイ・ブギウギ》 |
| /art/artworks/monet-impression-sunrise/ | 《印象、日の出》——「印象派」の名のもとになったモネのル・アーヴルの朝 | モネ《印象、日の出》｜マルモッタン・モネ美術館 |
| /art/artworks/monet-water-lilies-nmwa/ | 《睡蓮》（1916年）——国立西洋美術館にあるモネの晩年の大作 | モネ《睡蓮》（1916年）｜国立西洋美術館 |
| /art/artworks/munch-scream/ | 《叫び》（1893年）——ムンクがオスロのフィヨルドを背に描いた絵 | ムンク《叫び》（1893年）｜ノルウェー国立美術館 |
| /art/artworks/okyo-sekisho/ | 《雪松図屏風》——円山応挙が墨と金泥と紙の白だけで描いた雪の松 | 円山応挙《雪松図屏風》｜三井記念美術館 |
| /art/artworks/picasso-guernica/ | 《ゲルニカ》——ピカソが1937年のパリ万博スペイン館のために描いた大作 | ピカソ《ゲルニカ》｜ソフィア王妃芸術センター |
| /art/artworks/raphael-school-of-athens/ | 《アテネの学堂》——ラファエロがヴァチカン宮殿「署名の間」に描いたフレスコ | ラファエロ《アテネの学堂》｜ヴァチカン美術館 |
| /art/artworks/rembrandt-night-watch/ | 《夜警》——レンブラントがアムステルダムの市民隊を描いた集団肖像画 | レンブラント《夜警》｜アムステルダム国立美術館 |
| /art/artworks/rubens-two-sleeping-children/ | 《眠る二人の子供》——ルーベンスが兄の遺児を描いたとされる板絵 | ルーベンス《眠る二人の子供》｜国立西洋美術館 |
| /art/artworks/schiele-self-portrait-lantern/ | 《ほおずきの実のある自画像》——シーレが1912年に描いた代表作 | シーレ《ほおずきの実のある自画像》｜レオポルト美術館 |
| /art/artworks/sesshu-amanohashidate/ | 《天橋立図》——雪舟が丹後の名所を高い視点から描いた国宝 | 雪舟《天橋立図》｜京都国立博物館 |
| /art/artworks/sesshu-shuto-sansuizu/ | 《秋冬山水図》——雪舟が秋と冬の山水を2幅に描いた国宝 | 雪舟《秋冬山水図》｜東京国立博物館 |
| /art/artworks/seurat-grande-jatte/ | 《グランド・ジャット島の日曜日の午後》——スーラが約2年かけた点描の大作 | スーラ《グランド・ジャット島の日曜日の午後》 |
| /art/artworks/sharaku-edobee/ | 《三代目大谷鬼次の江戸兵衛》——東洲斎写楽の大首絵 | 東洲斎写楽《三代目大谷鬼次の江戸兵衛》｜東京国立博物館 |
| /art/artworks/sotatsu-fujin-raijin/ | 《風神雷神図屏風》——俵屋宗達が金地に風神と雷神を描いた二曲一双 | 俵屋宗達《風神雷神図屏風》｜建仁寺 |
| /art/artworks/taikan-seisei-ruten/ | 《生々流転》——横山大観が水の一生を描いた長さ約40mの水墨画巻 | 横山大観《生々流転》｜東京国立近代美術館 |
| /art/artworks/turner-avalanche-grisons/ | 《グリゾン州の雪崩》——ターナーが自分の画廊で発表した、見たことのない雪崩 | ターナー《グリゾン州の雪崩》｜テート |
| /art/artworks/turner-rain-steam-speed/ | 《雨、蒸気、速度――グレート・ウェスタン鉄道》——ターナーが描いた雨の中の機関車 | ターナー《雨、蒸気、速度――グレート・ウェスタン鉄道》 |
| /art/artworks/utamaro-poppin/ | 《婦女人相十品・ポッピンを吹く娘》——喜多川歌麿の美人大首絵 | 喜多川歌麿《婦女人相十品・ポッピンを吹く娘》 |
| /art/artworks/vangogh-roses-nmwa/ | 《ばら》——ゴッホがサン＝レミの療養院の庭で描いたとされる作品 | ゴッホ《ばら》｜国立西洋美術館 |
| /art/artworks/vangogh-starry-night-rhone/ | 《ローヌ川の星月夜》——ゴッホがアルルで描いたガス灯と北斗七星の夜 | ゴッホ《ローヌ川の星月夜》｜オルセー美術館 |
| /art/artworks/vangogh-sunflowers-sompo/ | 《ひまわり》（SOMPO美術館）——ゴッホがアルルでゴーギャンと暮らした時期の1点 | ゴッホ《ひまわり》（SOMPO美術館） |
| /art/artworks/vangogh-undergrowth-two-figures/ | 《ポプラ林の中の二人》——ゴッホが最後の夏にオーヴェールで描いた横長の林 | ゴッホ《ポプラ林の中の二人》｜シンシナティ美術館 |
| /art/artworks/velazquez-las-meninas/ | 《ラス・メニーナス》——ベラスケスが王女と侍女と自分を描いた宮廷の一室 | ベラスケス《ラス・メニーナス》｜プラド美術館 |
| /art/artworks/vermeer-milkmaid/ | 《牛乳を注ぐ女》——フェルメールが台所の女中を描いた小さな油彩画 | フェルメール《牛乳を注ぐ女》｜アムステルダム国立美術館 |

### 西洋美術（7）

| 頁 | 前 | 後 |
|---|---|---|
| /art/western/ | 西洋美術 | 西洋美術史の記事一覧 |
| /art/western/baroque-light-and-shadow/ | 光と影のバロック | バロック絵画の光と影｜カラヴァッジョとレンブラント |
| /art/western/birth-of-impressionism/ | 印象派の誕生——1874年、パリで | 印象派とは｜1874年パリの第1回展から第8回展まで |
| /art/western/post-impressionism/ | ポスト印象派 | ポスト印象派とは｜ゴッホ・セザンヌ・ゴーギャン・スーラ |
| /art/western/renaissance-three-masters/ | ルネサンスの三巨匠 | ルネサンス三巨匠｜レオナルド・ミケランジェロ・ラファエロ |
| /art/western/romantic-painters/ | ロマン主義の画家たち | ロマン主義の画家｜ドラクロワ・ターナー・フリードリヒ |
| /art/western/twentieth-century-art/ | 20世紀の美術——キュビスムからレディメイドまで | 20世紀の美術｜キュビスム・抽象・レディメイド |

### 日本美術（7）

| 頁 | 前 | 後 |
|---|---|---|
| /art/japan/ | 日本美術 | 日本美術史の記事一覧 |
| /art/japan/how-to-look-at-buddhist-statues/ | 仏像の見方——如来から天まで | 仏像の見方｜如来・菩薩・明王・天の見分け方 |
| /art/japan/modern-yoga/ | 日本の近代洋画——明治・大正の油絵 | 日本の近代洋画｜高橋由一・黒田清輝と明治の油絵 |
| /art/japan/rinpa-and-kano/ | 琳派と狩野派——屏風の前で | 琳派と狩野派の違い｜屏風と障壁画の見方 |
| /art/japan/sesshu-and-ink-painting/ | 雪舟と水墨画——墨の濃淡を見る | 雪舟と水墨画｜墨の濃淡の見方 |
| /art/japan/tea-ceramics/ | 茶の湯のうつわ——茶碗を手に取る前に | 茶の湯のうつわ｜樂焼・志野・織部・曜変天目 |
| /art/japan/ukiyoe-artists-and-publishers/ | 浮世絵の絵師と版元——版画ができるまで | 浮世絵の作り方｜版元・絵師・彫師・摺師の分業 |

### 美術館（3）

| 頁 | 前 | 後 |
|---|---|---|
| /art/museums/ | 美術館 | 美術館の記事一覧 |
| /art/museums/japan-museums/ | 日本の美術館と名品——上野・倉敷・熱海 | 日本の美術館と名品｜東京国立博物館・大原美術館ほか |
| /art/museums/world-museums/ | 海外の美術館と名品 | 海外の美術館と名品｜オルセー美術館・プラド美術館ほか |

### 彫刻と建築（3）

| 頁 | 前 | 後 |
|---|---|---|
| /art/sculpture-architecture/ | 彫刻と建築 | 彫刻と建築の記事一覧 |
| /art/sculpture-architecture/modern-architecture-masters/ | 近代建築の巨匠——上野から世界遺産へ | 近代建築の巨匠｜ル・コルビュジエ・ライト・ミース |
| /art/sculpture-architecture/western-sculpture/ | 西洋の彫刻——ベルニーニからロダンへ | 西洋の彫刻｜ベルニーニとロダンの代表作 |

### 語学（英語）（17）

| 頁 | 前 | 後 |
|---|---|---|
| /lingua/en/cafe/ | カフェで注文（英語）——ロンドンのカフェで、コーヒーを頼む | カフェで注文（英語）｜フレーズと単語 |
| /lingua/en/concert/ | 演奏会のチケットと座席（英語）——ロンドンのロイヤル・アルバート・ホールで、チケットの受け取りから休憩まで | 演奏会のチケットと座席（英語）｜フレーズと単語 |
| /lingua/en/en-chat/ | 雑談（天気・音楽）（英語）——演奏会のあと、バーで天気と音楽の話をする | 雑談（天気・音楽）（英語）｜フレーズと単語 |
| /lingua/en/en-museum/ | 美術館で（英語）——ロンドンの美術館で、入館と館内のこと | 美術館で（英語）｜フレーズと単語 |
| /lingua/en/en-pharmacy/ | 体調が悪いとき（英語）——ロンドンの薬局で、症状を伝える | 体調が悪いとき（英語）｜フレーズと単語 |
| /lingua/en/en-phone/ | 予約の電話（英語）——ロンドンのレストランに、電話で席を予約する | 予約の電話（英語）｜フレーズと単語 |
| /lingua/en/en-shop/ | 買い物（英語）——ロンドンの百貨店で、服を選ぶ | 買い物（英語）｜フレーズと単語 |
| /lingua/en/en-train/ | 駅・切符（英語）——ロンドンの駅で、オックスフォード行きの切符を買う | 駅・切符（英語）｜フレーズと単語 |
| /lingua/en/en-way/ | 道をたずねる（英語）——ロンドンの街で、劇場への道を聞く | 道をたずねる（英語）｜フレーズと単語 |
| /lingua/en/en-wine/ | ワインを選ぶ（英語）——ロンドンのワインバーで、グラスを選ぶ | ワインを選ぶ（英語）｜フレーズと単語 |
| /lingua/en/hotel/ | ホテルにチェックイン（英語）——ロンドンのホテルで、チェックインと質問 | ホテルにチェックイン（英語）｜フレーズと単語 |
| /lingua/en/restaurant/ | レストランで食事（英語）——ロンドンのレストランで、予約から会計まで | レストランで食事（英語）｜フレーズと単語 |
| /lingua/en/u0-greet/ | あいさつ（英語）——会ったとき、別れるとき、お礼とおわび | あいさつ（英語）｜フレーズと単語 |
| /lingua/en/u0-num/ | 数字と値段（英語）——数、値段、カードで払う | 数字と値段（英語）｜フレーズと単語 |
| /lingua/en/u0-self/ | 自己紹介（英語）——名前、出身、仕事、趣味 | 自己紹介（英語）｜フレーズと単語 |
| /lingua/en/u0-sound/ | 発音と文字（英語）——強く読む音節、弱く読む語、th・r・l | 発音と文字（英語）｜フレーズと単語 |
| /lingua/en/u0-time/ | 時間と曜日（英語）——時刻、曜日、開いている時間 | 時間と曜日（英語）｜フレーズと単語 |

### 語学（イタリア語）（17）

| 頁 | 前 | 後 |
|---|---|---|
| /lingua/it/it-bar/ | カフェ（バール）で注文（イタリア語）——ボローニャのバールで、朝のコーヒー | カフェ（バール）で注文（イタリア語）｜フレーズと単語 |
| /lingua/it/it-chiacchiere/ | 雑談（天気・音楽）（イタリア語）——演奏会のあと、広場のカフェで天気と音楽の話をする | 雑談（天気・音楽）（イタリア語）｜フレーズと単語 |
| /lingua/it/it-farmacia/ | 体調が悪いとき（イタリア語）——フィレンツェの薬局で、症状を伝える | 体調が悪いとき（イタリア語）｜フレーズと単語 |
| /lingua/it/it-hotel/ | ホテルにチェックイン（イタリア語）——フィレンツェのホテルで、チェックインと質問 | ホテルにチェックイン（イタリア語）｜フレーズと単語 |
| /lingua/it/it-mercato/ | 買い物（市場）（イタリア語）——ボローニャの市場で、生ハムと果物を買う | 買い物（市場）（イタリア語）｜フレーズと単語 |
| /lingua/it/it-museo/ | 美術館で（イタリア語）——フィレンツェのウフィツィ美術館で、入館と館内のこと | 美術館で（イタリア語）｜フレーズと単語 |
| /lingua/it/it-strada/ | 道をたずねる（イタリア語）——ボローニャの街で、マッジョーレ広場への道を聞く | 道をたずねる（イタリア語）｜フレーズと単語 |
| /lingua/it/it-teatro/ | 演奏会のチケットと座席（イタリア語）——ボローニャの劇場で、オペラのチケットと座席 | 演奏会のチケットと座席（イタリア語）｜フレーズと単語 |
| /lingua/it/it-telefono/ | 予約の電話（イタリア語）——ボローニャのトラットリアに、電話で席を予約する | 予約の電話（イタリア語）｜フレーズと単語 |
| /lingua/it/it-treno/ | 駅・切符（イタリア語）——ボローニャ中央駅で、フィレンツェ行きの切符を買う | 駅・切符（イタリア語）｜フレーズと単語 |
| /lingua/it/it-vino/ | ワインを選ぶ（イタリア語）——ボローニャのエノテカで、土地のワインを選ぶ | ワインを選ぶ（イタリア語）｜フレーズと単語 |
| /lingua/it/trattoria/ | トラットリアで食事（イタリア語）——ボローニャのトラットリアで、予約から会計まで | トラットリアで食事（イタリア語）｜フレーズと単語 |
| /lingua/it/u0-numeri/ | 数字と値段（イタリア語）——数、値段、支払い | 数字と値段（イタリア語）｜フレーズと単語 |
| /lingua/it/u0-ore/ | 時間と曜日（イタリア語）——時刻、曜日、開いている時間 | 時間と曜日（イタリア語）｜フレーズと単語 |
| /lingua/it/u0-presentarsi/ | 自己紹介（イタリア語）——名前、出身、仕事、趣味 | 自己紹介（イタリア語）｜フレーズと単語 |
| /lingua/it/u0-saluti/ | あいさつ（イタリア語）——丁寧な Lei と親しい tu、店に入るとき | あいさつ（イタリア語）｜フレーズと単語 |
| /lingua/it/u0-suono/ | 発音と文字（イタリア語）——母音、c・g の読み分け、gli・gn、アクセント | 発音と文字（イタリア語）｜フレーズと単語 |
