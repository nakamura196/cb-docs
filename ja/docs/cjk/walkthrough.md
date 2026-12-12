---
title: ウォークスルー：3 つのアドオンを足す
parent: 日本語版で足したアドオン
nav_order: 1
---
{% raw %}

# ウォークスルー：CJK 検索・静的 IIIF・ミュージアムテーマを足す

{:.alert .alert-yellow}
この節は日本語版で足したものです（英語の原文はありません）。英語版は準備中です。

この文書では、新しい CollectionBuilder-CSV（以下 CB-CSV）のプロジェクトに、中国語・日本語・韓国語の資料の小さなコレクションを入れ、次の 3 つの cb-add-on を 1 つずつ足します。

1. **CJK Search**: 中国語・日本語・韓国語の文字で引ける検索
2. **Static IIIF**: ビルドのときに、メタデータの CSV から IIIF マニフェストを作り、Universal Viewer で見せる
3. **Museum Theme**: サイト全体の新しい見た目と、明暗（ダークモード）の切り替え

どの add-on も、新しいファイルを足すだけです。gem も要りません。
ビルドのときに動くコードは、add-on と一緒に `_plugins/` に入ります。
CB-CSV のもとのファイルに書き足す数行は、各手順の中に書いてあります。
所要時間は 1 時間ほどです。
CB-CSV の基本（メタデータの CSV、`_config.yml`、Jekyll でのビルド）を知っている人を想定しています。

題材は、[CB-multilingual](https://github.com/CollectionBuilder/cb-multilingual) のテンプレートのデモのデータです（[公開中のデモ](https://collectionbuilder.github.io/cb-multilingual/)と同じ資料です）。
CB-CSV のデモの資料（アイダホ大学）15 件に、東京大学デジタルアーカイブズの資料 11 件を足したものです。
東京大学の 11 件は、英語の題名・説明に加えて、中国語・日本語・韓国語の原文が別の列に入っています。
その画像の多くは大学の IIIF サーバにあり、2 件だけはリポジトリの中に画像があります。

## 動画で見る

この手順を、画面を見ながら通しで説明した動画です（約 5 分、日本語の音声と字幕つき）。
コマンドの全文と細かい注意は、下の各節にあります。

<div class="video-embed">
<iframe src="https://www.youtube-nocookie.com/embed/OK6sVx6S5Oc" title="CollectionBuilder に 3 つのアドオンを足す手順" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe>
</div>

## 0. 準備

### 0-1. プロジェクトを作り、ファイルをそろえる

ふつうの CB-CSV と同じく、Ruby・Bundler・Git が要ります。
Ruby は 3.1 以上にしてください。`ruby -v` で確かめられます。
macOS に最初から入っている Ruby（2.6）では動きません。Homebrew などで新しい Ruby を入れ、そちらが使われるようにしてください。
Ruby・Git をはじめて入れる方は、先に[ソフトウェアの準備](../../software/)のページを見てください（Mac・Windows・Linux ごとの手順があります）。

GitHub で [CB-CSV のテンプレート](https://github.com/CollectionBuilder/collectionbuilder-csv)から新しいリポジトリを作ります。
ここでは名前を `my-collection` とします。
これが、これから作るサイトの本体です。

その隣に、材料のリポジトリを 4 つ置きます。
どれも、中のファイルをコピーするためだけに使います。中で作業はしません。

- `cb-multilingual`: サンプルデータを取るためです。CB-CSV のデモデータは英語だけなので、CJK 検索を試すには中国語・日本語・韓国語の資料が要ります。0-2 節で、メタデータの CSV、設定の CSV 2 つ、2 件の画像をコピーします（アイダホ大学の資料の画像は、CB-CSV に元から入っています）。
- 3 つの add-on: 手順 1〜3 で、それぞれのファイルをコピーします。

```
git clone https://github.com/<あなたのアカウント>/my-collection.git
git clone https://github.com/CollectionBuilder/cb-multilingual.git
git clone https://github.com/CollectionBuilder/cjk-search_cb-add-on.git
git clone https://github.com/CollectionBuilder/static-iiif_cb-add-on.git
git clone https://github.com/CollectionBuilder/museum-theme_cb-add-on.git
cd my-collection
```

（`git clone` の代わりに、各リポジトリのページの「Code」→「Download ZIP」でも構いません。）

### 0-2. サンプルデータを入れる

メタデータ、設定の CSV 2 つ、手元に画像がある 2 件の画像をコピーします。

```
cp ../cb-multilingual/_data/demo-multilingual-metadata.csv _data/
cp ../cb-multilingual/_data/config-search.csv ../cb-multilingual/_data/config-metadata.csv _data/
cp ../cb-multilingual/objects/local_*.jpg objects/
cp ../cb-multilingual/objects/small/local_* objects/small/
cp ../cb-multilingual/objects/thumbs/local_* objects/thumbs/
```

設定の CSV 2 つは、CB-CSV のものを置き換えます。
CB-CSV のものとの違いは、サンプルデータにある追加の列の行だけです。

- `config-search.csv`: `title_original`（索引に入れ、結果に表示する）、`alternative` と `description_original`（索引に入れ、表示しない）
- `config-metadata.csv`: 同じ 3 つと `holding`（所蔵機関）。資料ページに表示します

`_config.yml` で、メタデータのファイルを替えます（`title` と `tagline` も、好みで替えてください）。

```yaml
metadata: demo-multilingual-metadata
```

`_data/theme.yml` で、トップの画像を新しいデータの資料に替えます。

```yaml
featured-image: agri_627f6b5d
```

サンプルデータについて（東京大学の 11 件は、cb-multilingual の `docs/cjk_test_collection.md` に詳しく書いてあります）:

| まとまり | 件数 | 言語 | 原文 |
|---|---|---|---|
| アイダホ大学（CB-CSV のデモ） | 15 | 英語 | なし。CB-CSV のデモの資料そのままで、資料ページのレイアウトを一通り含む |
| 朝鮮王朝実録 | 1 | 漢文 | 題名は日本の新字（実録） |
| 小倉文庫 | 3 | 韓国語 | ハングルと漢字。ハングルの読みは `alternative` の列 |
| 農学生命科学図書館 | 7 | 日本語 | 旧字と新字が混在（圖 / 図） |

- 東京大学の 11 件のうち 9 件は、`manifest` の列に、東京大学のサーバにあるマニフェストの URL が入っています。
- 残りの 2 件にはマニフェストがありません。画像は `objects/` にあります。1 枚ものの地図（`local_chokanzu`）と、3 枚の本（`local_gunpo09`、子の行が 3 行）です。手順 2 で、この 2 件のマニフェストを作ります。
- 東京大学の 11 件の `display_template` は、すでに `iiif` になっています。手順 2 までは、CB-CSV にこのレイアウトがありません。ビルドのときに知らせが出て、ふつうの資料ページで表示されます。
- 権利: 朝鮮王朝実録は自由に利用できます（東京大学総合図書館）。ほかの東京大学の資料は CC BY 4.0 です。どちらかは `rights` と `rightsstatement` の列に書いてあります。

### 0-3. 動くことを確かめる

```
bundle install
bundle exec jekyll s
```

http://localhost:4000/ を開き、一覧のページに 26 件（アイダホ大学 15 件と東京大学 11 件）が並べば準備はできています。
（起動の記録には `http://127.0.0.1:4000` と出ますが、同じ場所です。手順 2 のために、`localhost` の方で開いてください。）

起動の記録に知らせが 1 つ出ますが、気にしなくて構いません。
`Notice cb_page_gen: could not find layout(s) item/iiif`: サンプルデータが、手順 2 で足すレイアウトを指定しているためです。それまでは、ふつうの資料ページで表示されます。

画像は大学の IIIF サーバから読み込みます。サーバが遅いことがあり、縮小画像が出るまで数秒かかる場合があります。

トップページは次のようになります。CB-CSV のもとの見た目のまま、トップの画像がユリの図譜になっています。

![サンプルデータを入れた CB-CSV のトップページ](/assets/images/ja/walkthrough/00-start-home.png)

ここで、検索欄に「実録」と入れてみてください。
題名にちょうどこの 2 字を含む資料が 1 件あるのに、**0 件になります**。
（英語の `Veritable` なら、同じ 1 件が出ます。）
まず、これを直します。

![CB-CSV のもとの検索で「実録」が 0 件になる](/assets/images/ja/walkthrough/01-start-search.png)

## 1. CJK Search

CB-CSV の検索ページは、lunr.js という部品を英語向けの設定で使っています。
lunr は、単語の前後からラテン文字と数字以外の文字を削ります。
そのため、漢字・かな・ハングルの検索語は空になってしまいます。

この add-on は、ビルドのときに独自の検索索引を作ります。
CJK の文字は、項目の中のどこにあっても当たります。
旧字と新字（圖と図）、ひらがなとカタカナ、それに設定しだいで簡体字の検索語を、同じ字として扱います。
実際の処理は、[cjk_index](https://github.com/nakamura196/cjk_index) という gem の Jekyll プラグインの写しが行います。
写しは add-on と一緒に `_plugins/cjk_index/` に入ります。`Gemfile` は変えません。

### 手順

1. add-on をプロジェクトにコピーします。ファイルはすべて新しい名前です。`--ignore-existing` を付けているので、プロジェクトのファイルが上書きされることはありません。

   ```
   rsync -a --ignore-existing --exclude .git --exclude /.github --exclude '/README*' --exclude /CLAUDE.md --exclude /LICENSE ../cjk-search_cb-add-on/ ./
   ```

   レイアウト 2 つ（`search-cjk`・`browse-cjk`）、それぞれのスクリプト、`_plugins/cjk_index/` のプラグインが入ります。
   （`'/README*'` の `/` は、プラグインの中の `_plugins/cjk_index/README.md` を除外しないためです。このファイルには、どの版から写したかが書いてあります。）
   （`/.github` は add-on 自身の点検の設定です。プロジェクトには要らないので除きます。）

2. `_config.yml` の最後に足します。

   ```yaml
   # CJK search: also match Simplified Chinese queries (cjk-search_cb-add-on)
   cjk_index:
     variants: [ja, zh-safe]
   ```

   この設定が無いと、プラグインは `variants: [ja]`（日本語の旧字と新字を同じ字として扱う）で動きます。日本語のコレクションなら、それで足ります。
   `zh-safe` を足すと、簡体字でも引けます。「图谱」で「圖譜」と「図譜」に当たります。
   日本語では別の字である組（後と后など）は同じ字にしないので、日本語の題名に誤って当たることはありません。
   CB-multilingual のテンプレートも、この設定です。

3. 2 つのページを、新しいレイアウトに切り替えます。
   - `pages/search.md`: `layout: search` → `layout: search-cjk`
   - `pages/browse.md`: `layout: browse` → `layout: browse-cjk`

4. サーバを止め（Ctrl-C）、もう一度 `bundle exec jekyll s` を実行します。新しいプラグインと `_config.yml` の変更は、起動のときにしか読まれません。
   起動し直す前に検索ページを開くと、記録に `ERROR '/assets/cjk-index/cjk-index.js' not found.` と出ます。索引がまだ作られていないためで、起動し直せば消えます。

### 確かめる

ビルドの記録に `cjk_index: assets/cjk-index/search.json (51 documents)` と出ます（26 件と子の行 25 行）。
検索ページで、次のように引けます。

| 検索語 | 件数 | 理由 |
|---|---|---|
| 実録 | 1 | `title_original` の列の書き方のまま |
| 實錄 | 1 | 旧字で、日本の新字の「実録」に当たる |
| 図譜 | 5 | 題名 3 件の「圖譜」「図譜」と、日本語の説明（`description_original`）2 件の「図譜」に当たる |
| 图谱 | 5 | 簡体字（`zh-safe`）。同じ 5 件 |
| 鳥瞰図 | 1 | 「鳥瞰圖」に当たる |
| 帝国大学 | 2 | 題名 2 件の「帝國大學」に当たる |
| 小学 | 1 | 「소학언초[小學諺抄]」の「小學」に当たる |
| 소학 | 1 | ハングル。同じ資料の「소학언초」に当たる |
| 중용 | 1 | ハングル。「中庸諺解」の `alternative` の列にある読み「중용언해」に当たる |

一覧のページの絞り込み欄も、同じ決まりで文字を比べます。
ただし、見るのは題名と、`_data/config-browse.csv` にある列だけです。
ここまでの手順のままでは原文の題名（`title_original`）が入っていないので、「図譜」は 0 件になります。
一覧でも原文の題名で引きたいときは、`_data/config-browse.csv` の最後に次の 1 行を足して、サーバを起動し直してください。「図譜」で 3 件が出ます。
資料のカードの見た目は変わりません。絞り込みの項目に「Original Title」が増えます（並べ替えには増えません）。

```
title_original,Original Title,,true,,
```

「実録」で 1 件が出て、原文の題名の当たった所が強調されます。

![CJK Search を足したあと、「実録」で 1 件](/assets/images/ja/walkthrough/10-cjk-search.png)

「図譜」では、「圖譜」と書かれた題名も当たります。

![「図譜」で「圖譜」が当たる](/assets/images/ja/walkthrough/11-cjk-search-zuhu.png)

### 注意

- **`zh-safe` は、すべての組を同じ字にするわけではありません。** 簡体字の「实录」は、ここでは 0 件です。1 字目は日本の「実」になりますが、「录」と「録」は `zh-safe` が同じ字にしない組の 1 つだからです。中国語のコレクションでは、繁体字と簡体字の組をすべて同じ字にする `variants: [ja, zh]` か `[zh]` にしてください（日本語では別の字である組も同じ字になります）。
- **読みは推測しません。**「とうきょう」では「東京」に当たらず、「중용」では「中庸」に当たりません。サンプルデータは、ハングルの読みを `alternative` の列に入れ、`config-search.csv` で `index` を `true`、`display` を `false` にしています。かなやローマ字の読みも、同じやり方で入れられます。
- 小倉文庫の 1 件（`ogura_4e4d1e44`）の題名には、古いハングルの字が Unicode の私用領域の文字で入っています（もとのデータのとおりです）。多くの書体では四角で表示され、検索もできません。
- CJK のメタデータの整え方と、できないことは、add-on の README に書いてあります。

## 2. Static IIIF

IIIF マニフェストがあれば、どの IIIF ビューアや道具でも、1 つの URL から資料を開けます。
この add-on は、`objects/` に画像がある資料について、ビルドのときにマニフェストを作ります。
元にするのは、今あるメタデータの CSV です。
画像サーバも、CSV の新しい列も要りません。
実際の処理は、[static_iiif](https://github.com/nakamura196/static_iiif) というライブラリの写しが行います。
写しは add-on と一緒に `_plugins/static_iiif/` に入ります。ここでも `Gemfile` は変えません。

### 手順

1. add-on をコピーします。

   ```
   rsync -a --ignore-existing --exclude .git --exclude /.github --exclude '/README*' --exclude /CLAUDE.md --exclude /LICENSE ../static-iiif_cb-add-on/ ./
   ```

   資料ページのレイアウト `iiif`（`_layouts/item/iiif.html`）、Universal Viewer の部品（`_includes/feature/iiif-viewer.html`）、`_plugins/static_iiif/` のライブラリ、任意で使う rake のタスク（`rakelib/generate_iiif.rake`）が入ります。

2. サーバを起動し直します。

   `_config.yml` の変更は要りません。CB-CSV のサイトでは、説明、権利の表示、資料ページの URL、サイトの情報を、プラグインが CB-CSV の設定から取ります。

### 確かめる

- 0 節の `Notice ... item/iiif` が出なくなります。
- http://localhost:4000/iiif/3/local_gunpo09/manifest.json が、3 枚のキャンバスを持つマニフェストになっています。子の行 1 行が 1 枚で、CSV の順に並びます。
- 資料ページ http://localhost:4000/items/local_gunpo09.html で、本が Universal Viewer に出ます。ビューアの下に、マニフェストへのリンクと、Mirador で開くボタンがあります。
- `manifest` の列がある東京大学の資料（残りの 9 件）も、同じレイアウトで、大学のマニフェストを表示します。
- アイダホ大学の資料のうち、`objects/` に画像がある 4 件（`demo_001` など）にもマニフェストができます。資料ページの見た目は変わりません（`display_template` が `iiif` ではないため）。

![local_gunpo09 の資料ページ。3 枚の本が Universal Viewer に出る](/assets/images/ja/walkthrough/20-iiif-item.png)

サイトは `127.0.0.1` ではなく `localhost` で開いてください。
マニフェストにはサイトの完全な URL が入り、`jekyll s` は `http://localhost:4000` を使うからです。

大学のサーバは、`localhost` のページからのマニフェストの読み込みを断ります（403 Forbidden を返します）。
そのため手元では、残りの 9 件のビューアがエラーになります。
公開したサイトでは表示されます。
手元でも見たいときは、`_includes/head/head.html` の `<meta charset="utf-8">` の次の行に、次の 1 行を足してください（`jekyll s` のときだけ効きます）。

```liquid
{% if jekyll.environment == "development" %}<meta name="referrer" content="no-referrer">{% endif %}
```

### 大きな画像を拡大できるようにする（任意）

地図の `local_chokanzu` は 6000 × 4207 px です。
この手順をしないと、ビューアは画像を丸ごと読み込みます。
libvips のコマンド（macOS は `brew install vips`、Ubuntu は `apt-get install libvips-tools`）を入れて、次を実行します。

```
bundle exec rake generate_iiif
```

メタデータの CSV の `object_location` に書かれている `objects/` の画像について、IIIF Image API の level 0 のファイル（決まった数種類の大きさと、4000 px を超える画像のタイル）が `objects/iiif/3/<名前>/` にできます（CSV に載っていない画像は飛ばします）。
ここでは 8 フォルダ、合わせて 9.4 MB になります。東京大学の 2 件の 4 枚（地図のタイルと、本の各ページの 5 種類の大きさ）と、アイダホ大学の資料の画像 4 枚の分です。
これもコミットします（`.gitignore` については 5 節を見てください）。
次のビルドから、マニフェストがこれを使います。

### 注意

- **直すのは CSV です。マニフェストは直しません。** マニフェストはビルドのたびに作り直されます。
- **公開の前に `_config.yml` の `url` を設定してください。** マニフェストに公開先の URL が入るようにするためです。
- 画像がすでに別の IIIF サーバにある場合も使えます（`object_location` に `info.json` の URL を書き、`bundle exec rake iiif_sizes` を実行します）。add-on の README を見てください。

## 3. Museum Theme

この add-on は、サイト全体の見た目を替えます。
白と紺の配色で、サイト名・メニュー・検索が 1 行のヘッダーに並びます。
暗い配色もあり、明暗の切り替えボタンも付けられます。
色や書体は Bootstrap の CSS 変数で替えているので、CB-CSV のもとのページも、テンプレートを直さずに見た目がそろいます。

### 手順

1. add-on をコピーします。

   ```
   rsync -a --ignore-existing --exclude .git --exclude /.github --exclude '/README*' --exclude /CLAUDE.md --exclude /LICENSE --exclude /MUSEUM-THEME.md ../museum-theme_cb-add-on/ ./
   ```

2. テーマは全ページに関わるので、CB-CSV のもとのファイル 3 つに数行を書き足します。

   - `_sass/_custom.scss` の最後に:

     ```scss
     @use "museum";
     @use "modern";
     ```

   - `_includes/head/head.html` の `<meta charset="utf-8">` の次の行に:

     ```liquid
     {% include head/color-mode.html %}
     ```

   - `_layouts/default.html` の

     ```liquid
         {% include collection-banner.html %}
         {% include collection-nav.html %}
     ```

     を、次の 1 行に替えます。

     ```liquid
         {% include museum-header.html %}
     ```

3. `_data/theme.yml` に足します。

   ```yaml
   color-mode-toggle: true # light/dark switch in the menu
   ```

   テーマは、ページの言語（`<html lang>`）に合わせて書体を選びます。このサイトは英語なので、何も変わりません。日本語のサイトなら、`_config.yml` に `lang: ja` を足します。
   Web フォントを使うときは、同じファイルの `font-cdn` を設定します（add-on の README を見てください）。設定しなければ端末の書体で表示されます。ここの CJK の文字は、それで問題なく表示されます。

4. 任意: ミュージアム風のトップページ。`pages/index.md` の先頭（front matter）を次のようにします。

   ```yaml
   ---
   layout: home-museum
   title: Home
   permalink: /
   banner-featured-image: true
   search-examples:
     - 實錄
     - 図譜
     - 소학
   ---
   ```

   大きな検索欄と検索語の例、資料の一覧が並びます。

   ![home-museum にしたトップページ](/assets/images/ja/walkthrough/32-modern-home-museum.png)

5. サーバを起動し直します。

### 確かめる

- ヘッダーが 1 行になります。サイト名、メニュー、検索欄、月の形のボタンが並びます。ボタンを押すと暗い配色になり、ページを読み直しても暗いままです。
- 一覧と検索のページの右上に「Grid / List」の切り替えボタンが出ます。
- 手順 1 の検索・一覧のページと、手順 2 のビューアも、同じ見た目になります。

一覧のページです。

![テーマを入れた一覧のページ](/assets/images/ja/walkthrough/30-modern-browse.png)

月の形のボタンを押すと、暗い配色になります。

![暗い配色](/assets/images/ja/walkthrough/31-modern-dark.png)

資料ページです。手順 2 のビューアも、同じ見た目の中に入ります。

![テーマを入れた資料ページ](/assets/images/ja/walkthrough/33-modern-item.png)

テーマを外すときは、手順 2 の書き足しを元に戻します。

## 4. 複数の言語にする

ここまでで作ったサイトは、1 つの言語のサイトです。
画面は英語で、英語の題名の隣に CJK の原文が並びます。

同じコレクションを、1 つのリポジトリから複数の画面の言語で作りたいとき（たとえば英語を `/`、日本語を `/ja/` に）は、CB-CSV の代わりに [CB-multilingual](https://github.com/CollectionBuilder/cb-multilingual) のテンプレートから始めてください。
CB-multilingual は CB-CSV を土台にしたテンプレートで、画面の文言を言語ごとに 1 つのファイル（`_data/locale/<言語>.yml`）に持ちます。
この walkthrough の 3 つの add-on も、最初から入っています。
0-2 節のサンプルデータは、CB-multilingual のデモのデータそのものです。言語の足し方は、その `docs/localization.md` に書いてあります。

## 5. GitHub Pages で公開する

GitHub Pages の「Deploy from a branch」のビルドは、決められた少数のプラグインしか動かしません。
CB-CSV は、add-on が無くても自前のプラグイン（`_plugins/` の中。資料ページを作る `cb_page_gen` など）を使います。
そのため、もとの CB-CSV でも、この方式では資料ページができません（CB-CSV の `docs/plugins.md` にも書かれています）。
そこで、GitHub Actions でビルドします。add-on のプラグインも `_plugins/` にあるので、同じビルドの中で動きます。
（手元で `bundle exec jekyll build` して、できた `_site/` をふつうの Web サーバに置く方法もあります。）

1. `_config.yml` で `url` と `baseurl` を設定します。例:

   ```yaml
   url: https://<あなたのアカウント>.github.io
   baseurl: /my-collection
   ```

2. CB-CSV の `.gitignore` は `objects/` を対象外にしています。
   そのままでは、0-2 節でコピーした 2 件の画像（と `rake generate_iiif` のファイル）がコミットされず、公開したサイトから欠けます。アイダホ大学の資料の画像も欠けます。
   `.gitignore` から `objects/` の行を消してください（その上のコメントにも、そう書いてあります）。
   そのあと `git status` で、`objects/local_chokanzu.jpg` が出ることを確かめます。

3. リポジトリの Settings → Pages で、Source を「GitHub Actions」にします。

4. `.github/workflows/pages.yml` を作ります。

   ```yaml
   name: Deploy to GitHub Pages
   on:
     push:
       branches: [main]
     workflow_dispatch:
   permissions:
     contents: read
     pages: write
     id-token: write
   concurrency:
     group: pages
     cancel-in-progress: false
   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
         - uses: ruby/setup-ruby@13841a643d859a0b8166ebb0211afbf488121be4 # v1.346.0
           with:
             ruby-version: "3.3"
             bundler-cache: true
         - uses: actions/configure-pages@45bfe0192ca1faeb007ade9deae92b16b8254a0d # v6.0.0
         - run: bundle exec jekyll build
           env:
             JEKYLL_ENV: production
         - uses: actions/upload-pages-artifact@fc324d3547104276b827a68afc52ff2a11cc49c9 # v5.0.0
     deploy:
       needs: build
       runs-on: ubuntu-latest
       environment:
         name: github-pages
         url: ${{ steps.deployment.outputs.page_url }}
       steps:
         - id: deployment
           uses: actions/deploy-pages@368f82528645a54fb793d4d04e342629a3f51346 # v5.0.1
   ```

   各 action は、版の名前（タグ）ではなくコミットの SHA で固定しています。
   タグは、後から別のコードに付け替えられることがあるためです。

5. コミットして push します。ワークフローが終わったら `https://<あなたのアカウント>.github.io/my-collection/` を開き、検索、ビューアのある資料ページ、明暗の切り替えを確かめます。

注意:

- `JEKYLL_ENV: production` にすると、手順 2 の level 0 の画像ファイルが、リンクではなく本物のファイルとして書き出されます。
- タイルはファイルの数が多くなります。GitHub Pages のサイトは 1 GB までです。本番用にビルドしたあと、`du -shL _site` で大きさを測ってください（このサイトは、タイルを含めて 47 MB でした）。

## 次に読むもの

- 各 add-on の README: すべての設定、CJK のメタデータの整え方、自分のテーマの作り方。
- [CB-multilingual](https://github.com/CollectionBuilder/cb-multilingual)（[サイト](https://collectionbuilder.github.io/cb-multilingual/)）: 同じ add-on を、複数の画面の言語を持つテンプレートに入れたもの。
- `_plugins/cjk_index/` と `_plugins/static_iiif/` のプラグイン、テーマのファイルは写しです。直したいところは、それぞれのリポジトリ（[cjk_index](https://github.com/nakamura196/cjk_index)、[static_iiif](https://github.com/nakamura196/static_iiif)、[cb-museum-theme](https://github.com/nakamura196/cb-museum-theme)）に送ってください。写しの更新のしかたは、各 add-on の README に書いてあります。

文章: CC BY-SA 4.0。コードの例: MIT。
{% endraw %}
