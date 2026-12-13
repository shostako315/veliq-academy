# Veliq Academy

音楽の作品・作曲家・時代を解説する学習サイト — https://veliq-academy.com/

- 運営: 一般社団法人VariOrchestra（info@variorchestra.com）／監修: 佐藤瑛吾
- 配信: Cloudflare Workers（静的アセット）。`main` への push で自動デプロイ
- 公開されるのは `veliq-academy/` フォルダの中だけ（`wrangler.jsonc` の `assets.directory`）
- 仕様: `docs/academy-v2-spec.md`

## 構成
- `tools/build.py` — データと記事から全ページを書き出すビルド（1記事1ページの静的 HTML）
- `content/music/<section>/<slug>.md` — 記事（書き手が置く）
- `veliq-academy/data/*.json` — 作曲家・作品・時代・年表・概念・公演（ビルドの入力。公開もされる）
- `veliq-academy/assets/vq-ui.css` — 見た目（前半は Veliq Finance の ui.css の写し）
- `veliq-academy/assets/vq.js` — スマホのメニュー
- 生成物（手で直さない）: `veliq-academy/index.html`、`music/`、`concerts/`、`sitemap.xml`、`llms.txt`、`robots.txt`、`assets/legacy.js`（旧 `#/...` の URL を新しい URL へ移す対応表）
- `privacy.html`・`404.html` — 本文（`<main>` の中）だけ手で直す。ヘッダー・フッターはビルドが付け直す

## 記事の足し方
1. `content/music/<section>/<slug>.md` を置く
   - section: `works`（作品）／`history`（音楽史）／`orchestra`（オーケストラ史）／`conductors`（指揮者）／`instruments`（楽器）／`opera`／`early`（古楽）／`theory`（楽典と理論）
   - 作品の slug は `data/works.json` の id があればそれに合わせる（同じ id なら記事本文が主になり、データの楽章表は補助になる）。無ければ新しい id でよい（作品ページと作曲家ページの作品一覧に載る）
   - 先頭の前付け（title・slug・section・summary・composer・year・key・catalog・scoring・duration・concert・updated・sources）の形は仕様書のとおり
2. ビルドする
   ```
   pip install --break-system-packages pyyaml markdown   # 初回だけ
   python3 tools/build.py
   ```
   前付けの誤り（無い作曲家 id・無い公演 id・出典なし など）は「警告:」として表示される
3. 記事は `/music/<section>/<slug>/`（作品は `/music/works/<slug>/`）に出る。記事を消して再実行すれば、そのページも消える

確認用に別の場所の記事で組むとき: `python3 tools/build.py --content /path/to/dir`（`dir/music/<section>/<slug>.md`）

## ローカル確認
```
cd veliq-academy && python3 -m http.server 8080
```

## 2026-11-03 の変更（美術学科・記事の型・用語リンク）
- 美術学科：`content/art/<section>/<slug>.md`（section は `western`／`japan`／`artists`（画家ひとりにつき1本）／`artworks`（名品。作品ひとつにつき1本）／`sculpture-architecture`／`museums`）→ `/art/<section>/<slug>/`。前付けに `quiz: a-...`（アプリの章 key）を書くと「関連章」の導線が出る。章→記事の対応は `docs/art-read-map.json`
- 記事の前付けに `aliases:`（用語リンクの別名）、`image:`／`image_credit:`／`image_alt:`（題名の上の全幅の図。Wikimedia Commons のパブリックドメイン画像のみ）を書ける
- 本文の `==語==` は金のマーカー、`> 要点` で始まる引用は左罫線の箱。見出しの番号（1／1-1）と目次はビルドが付けるので手で書かない。最初の `## 要点` は箱として目次の前に出る。`## よくある質問` の `###` は Q の見出しになる
- 本文中の外部リンク（`[（出典名）](URL)` など）はビルドで外し、末尾の「参考文献」に前付けの `sources` と重複排除してまとめる。本文末尾に `## 参考文献` を書いた記事も自動の節に統合される。britannica.com の `print/`・`EBchecked/` は無条件に落とす。`python3 tools/linkcheck.py` で URL を確認すると、200 以外の URL の項目も落ちる（結果は `tools/linkcheck.json`）
- 用語の自動相互リンク：作曲家・作品・時代・概念・記事の題名と `aliases`、楽典・楽器・用語集の見出しを辞書にして、本文の最初の出現1回だけを `a.tl` でリンクする。用語集は `content/music/glossary/music-glossary.md` → `/music/glossary/`
  - 語境界（2026-11-03）：カタカナ語は前後がカタカナ・ー・・・英字ならリンクしない（ロンドンの「ロンド」等）、漢字語は前後が漢字なら不可、頭文字（C. P. E. など）の後の姓も不可。別人・固有名は `TERM_EXCLUDE`（リンクしないが短い語も防ぐ）、一般語は `TERM_STOP` に足す
- 参考文献：URL の ( ) は %28 %29 にして出す。`/blog`・`blog.`・`wp-json` を含む URL は出典にしない
- 作曲家・作品のデータだけの頁は、基本情報の表・年表・代表作の表・関連章・聴く（Apple Music／Spotify／YouTube）・参考文献の順で組む。`data/composers.json` の `portrait`／`portraitCredit` があれば題名の上に出す
- 390px の確認は `docs/screens/`（Playwright で撮影）

## 2026-11-18 の変更（美術：名品の新設）
- `content/art/artworks/<slug>.md` → `/art/artworks/<slug>/`（音楽の `works` と分けるため section 名は `artworks`）。前付けに `artist`（`content/art/artists/` の slug）・`original`・`year`・`medium`・`size`・`collection`・`collection_url`（所蔵館の作品ページ）・`designation`・`held_in`（`japan`／`abroad`）を書くと、基本情報の表と画家へのリンクが出る
- 画家の頁には「この画家の名品」、名品の頁には「画家」「同じ画家の名品」がビルドで付く。一覧 `/art/artworks/` は日本の美術館／海外の美術館に分け、美術学科のトップに「日本の美術館で見られる名品」を出す
- 美術の記事の題名（h1）は、カタカナの語を `.kn` で包んで語の途中で折り返さない
- 確認記録：`docs/factlog/art-expansion-2026-11-18.md`


## 2026-12-13 の変更（入門）
- 入門の分野：音楽 `content/music/intro/<slug>.md` → `/music/intro/<slug>/`、美術 `content/art/basics/<slug>.md` → `/art/basics/<slug>/`（美術は section 名が音楽と重ならないよう `basics`）。前付けの `order` で読む順に並び、音楽・美術の学科トップの最初に「はじめての方へ」として出る
- 見出しの手書き番号を外す処理が「1600年前後」「3種類の」のような数字で始まる見出しの数字まで消していたのを直した（番号は「1.」「2-1」のように区切りか空白が続くときだけ外す）

## 2026-12-13 の変更（スマホの表・項目と値）
- `tools/vq_mobile_tables.py`（build.py・build_en.py が `_net/vq_net.py` の表の処理の後に通す）：3列以上の表を、390px の本文幅に表のまま収まるか文字数から見積もる。収まる表は `data-fit`（スマホでも表のまま、一番長い列だけ折り返す）、収まらない表は `data-stack`（1行を1段に。列名13pxを値16pxの上に1行で置き、値の短い列 `.s` は2つ横に並べる）
- 見た目は `assets/vq-ui.css` の末尾「vq-mobile」。`dl.va-meta`・目録の `.wk dl`・基本情報の表 `.va-kv` はラベルの列を一番長いラベルの幅で1行にした。目次の番号（2-5 など）を折らない
- `assets/vq-stack.js`（Worker が組む目録の頁の表など、ビルドを通らない表）も同じ段の形で、`data-fit` の表には触らない

## 2026-12-13 の変更（色・字の大きさ・英語版の体裁・譜例の生成）
- 色：白・墨・金＋グレーだけにした。金は `assets/vq-ui.css` の `--vq-gold`（#B08A3E。線・塗り・アイコン）と `--vq-gold-text`（#886A30。白地の上の金の文字と、白文字を載せる金の塗り。白との比 5.06）の2つで決める。サイト色 `--site` は藍をやめて墨（ヘッダーの現在地の下線は金、主ボタンとフッターは墨）。楽典の譜例の強調も金（`tools/theory-gen/music.py` の `ACC`／`ACCT`）
- 字の大きさは5つ（`vq-ui.css` 末尾「vq-finish」の `--fs-*`）：13px 補助／16px 本文・一覧の題・ボタン・目次／18px H3・節の見出し／20px H2／24px H1。表のセルだけ15px（`tools/vq_mobile_tables.py` の幅の見積もりと対）。本文の終わりからフッターまでは56px、節の上は40px、押せる所は44px以上（セル・出典の中のリンクは行の組みを変えずに押せる範囲だけ広げる）
- 英語版（`tools/build_en.py`）は日本語版と同じ部品（`.va-hd`・`.va-body`・`.va-sec`・`.va-list`・`.va-src`）で組む。目録の頁（Worker の `.wk`）も同じ字の大きさ・見出し・入力欄にそろえた
- `tools/theory-gen`：`glyphs.json`（譜例に埋め込む Bravura の字形）が無くて動かなかったので、`make_glyphs.py` で作り直してリポジトリに入れた（フォントは npm の `@vexflow-fonts/bravura`、OFL-1.1。手順は `make_glyphs.py` の冒頭）。出力先は既定でこのリポジトリの `content/`（`GK_OUT` で変えられる）。生成した図の座標は今の原稿と一致するが、原稿は生成の後に題・要約・本文を手で直してあるので、`content/` へそのまま書き出すと手直しが消える。図だけ作り直すときは `GK_OUT` を別の場所にして `<figure>` の行だけ移す

## 諸説ある事実の書き方（2026-12-13、瑛吾）
- 説が割れる事実は、その作曲家・作品の中心となる研究機関の見解を土台にする。ベートーヴェンはボンのベートーヴェン・ハウス、バッハは Bach Digital（バッハ・アルヒーフ）、モーツァルトはモーツァルテウム（ケッヘル目録）、チャイコフスキーは Tchaikovsky Research、ハイドンはケルンのハイドン研究所、シューベルトは新シューベルト全集、美術は所蔵館の公式頁。
- 機関が触れていない事柄は、原典版の出版社（Henle、Bärenreiter）、主要な楽団・劇場の公式の解説、Grove 系の順に当たる。
- それでも割れるものは、確かな所まで（年・月まで）にとどめるか、その一文を削る。「〜とする説もある」を並べて終わりにしない。

## 2026-12-13 の変更（記事ページ・一覧ページの型）
- 読者の多い読みものメディア10サイトの記事ページを 390px・1280px で実測し、共通の型を当てた。数値・仕様・採らなかった型は `docs/article-design-spec-2026-12-13.md`
- 題の上は分野のタグだけ。更新日と監修は題・リードの下の1行（`build.py` の `byline`。監修は出典つきの記事だけ）。図は題の下
- 題は全幅で24px。本文の幅は PC で680px（1行42字）。基本情報の表も同じ幅
- 目次が本文の横に付かない幅（〜1179px）では章（H2）だけを出す
- 記事末は 参考文献 → 次に読む（`next_read`：既にある関連の組から3件。出した行は下の一覧から外す）→ 演奏会・アプリ → Veliq Club（囲み）→ 関連の一覧。前付けや原稿に足すものは無い。原稿に「## 次に読む」がある記事はそちらを使う
- 分野のほかの記事は、その記事の次から順に並べる
- 一覧の頁は900pxから2列。見た目は `assets/vq-ui.css` の末尾「vq-article」
## 2026-12-13 の変更（検索に出る題と説明）
- 記事の前付けに `seo_title`（検索結果に出る題。`｜Veliq Academy` はビルドが付ける）と `description`（検索結果に出る説明。120字以内）を書ける。書くと `<title>`・meta description・og:title／og:description・Article の description に使う。h1・一覧・パンくず・用語リンクは `title`、頁の冒頭の要約は `summary` のまま。無ければ今までどおり `title` と `summary` を使う
- 題の型：作品は「作曲家 曲名《通称》作品番号の解説」（調は外す。通称は広く使われるものだけ）、作曲家は「姓（生没年）｜代表作・どんな作曲家か」、楽典・概念は「〜とは｜中身」、名品は「画家《作品名》｜所蔵館」、語学は「場面（言語）｜フレーズと単語」。説明の1文目は「どんな曲か・どんな人か」、成立の事実は2文目
- 作品の前付け `aka: ["第九", "合唱付き"]` は通称で、MusicComposition の alternateName に出す（用語リンクには使わない）。h1 に《》で通称を足すと、その《》の語が用語リンクの辞書に入る。別の作品と同じ語（《運命》《巨人》など）は足さない
- Article の構造化データに author（監修者）・datePublished・dateModified が入る。公開日は `tools/published.json`（`python3 tools/published.py` が git の履歴から作る。原稿が最初にコミットされた日）。表に無い頁は `updated` を公開日にするので、記事を足すたびに実行しなくてよい
- 分野の一覧の題は `tools/build.py` の `INDEX_TITLE`（h1 は分野名のまま）。「Veliq アプリで学ぶ」のリンクは `app_href()` が組み、音楽の頁に `&field=music`、美術の頁に `&field=art` を付ける（語学とトップは付けない）
- 変えた題の前後の一覧：`docs/title-rewrite-2026-12-13.md`
