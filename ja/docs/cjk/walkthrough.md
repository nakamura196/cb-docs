---
title: ウォークスルー：3 つのアドオンを足す
parent: 日本語版で足したアドオン
nav_order: 1
---
{% raw %}

# ウォークスルー：CJK 検索・静的 IIIF・ミュージアムテーマを足す

{:.alert .alert-yellow}
この節は日本語版で足したものです（英語の原文はありません）。英語版は準備中です。

<div class="video-wrap">
<p><strong>動画で見る</strong>（14 分 16 秒、日本語のナレーションと字幕）: <em>YouTube に上げたあと、ここに埋め込みます。</em></p>
</div>

この文書では、新しい CollectionBuilder-CSV（以下 CB-CSV）のプロジェクトに、日本語・中国語の小さなコレクションを入れ、次の 3 つの cb-add-on を 1 つずつ足します。

1. **CJK Search**: 中国語・日本語・韓国語の文字で引ける検索
2. **Static IIIF**: ビルドのときに、メタデータの CSV から IIIF マニフェストを作り、Universal Viewer で見せる
3. **Museum Theme**: サイト全体の新しい見た目と、明暗（ダークモード）の切り替え

どの add-on も、新しいファイルを足すだけです。
CB-CSV のもとのファイルに書き足す数行は、各手順の中に書いてあります。
所要時間は 1 時間ほどです。
CB-CSV の基本（メタデータの CSV、`_config.yml`、Jekyll でのビルド）を知っている人を想定しています。

題材は、デモサイト [cb-ja-demo](https://nakamura196.github.io/cb-ja-demo/) のデータです。
東京大学の資料 69 行（60 件）で、日本語・中国語・韓国語を含みます。
画像の多くは大学の IIIF サーバにあり、2 件だけはリポジトリの中に画像があります。


## 0. 準備

### 0-1. プロジェクトを作り、ファイルをそろえる

ふつうの CB-CSV と同じく、Ruby・Bundler・Git が要ります。
Ruby は 3.1 以上にしてください。`ruby -v` で確かめられます。
macOS に最初から入っている Ruby（2.6）では動きません。Homebrew などで新しい Ruby を入れ、そちらが使われるようにしてください。
Ruby・Git をはじめて入れる方は、先に[ソフトウェアの準備](../../software/)のページを見てください（Mac・Windows・Linux ごとの手順があります）。

GitHub で [CB-CSV のテンプレート](https://github.com/CollectionBuilder/collectionbuilder-csv)から新しいリポジトリを作ります。
ここでは名前を `my-collection` とします。
これが、これから作るサイトの本体です。

その隣に、材料を 4 つ置きます。
どれも、中のファイルをコピーするためだけに使います。中で作業はしません。

- `cb-ja-demo`: サンプルデータを取るためです。CB-CSV のデモデータは英語なので、CJK 検索を試すには日本語・中国語の資料が要ります。0-2 節で、CSV と画像 2 件だけをコピーします。
- 3 つの add-on: 手順 1〜3 で、それぞれのファイルをコピーします。

```
git clone https://github.com/<あなたのアカウント>/my-collection.git
git clone https://github.com/nakamura196/cb-ja-demo.git
git clone https://github.com/nakamura196/cjk-search_cb-add-on.git
git clone https://github.com/nakamura196/static-iiif_cb-add-on.git
git clone https://github.com/nakamura196/museum-theme_cb-add-on.git
cd my-collection
```

（`git clone` の代わりに、各 add-on のページの「Code」→「Download ZIP」でも構いません。また、手順 1〜3 のファイルのコピーと書き足しをまとめて行う `zsh ../cb-ja-demo/scripts/install-addons.zsh --variants=ja,zh-safe` や、0-2 節・5 節の設定も含めた導入済みテンプレートを作る `zsh ../cb-ja-demo/scripts/build-template.zsh --variants=ja,zh-safe` も `cb-ja-demo` に入っています。）

### 0-2. サンプルデータを入れる

メタデータ、設定の CSV、手元に画像がある 2 件の画像をコピーします。

```
cp ../cb-ja-demo/_data/utokyo-agri.csv _data/
cp ../cb-ja-demo/_data/config-*.csv _data/
cp ../cb-ja-demo/objects/local_*.jpg objects/
cp ../cb-ja-demo/objects/small/local_* objects/small/
cp ../cb-ja-demo/objects/thumbs/local_* objects/thumbs/
```

`_config.yml` で、メタデータのファイルを替えます（`title` と `tagline` も、好みで替えてください）。

```yaml
metadata: utokyo-agri
```

同じ `_config.yml` の `sass:` の下に、1 行足します。起動の記録に Sass（CSS を作る道具）の古い書き方の警告がたくさん出て、大事な行が読みにくくなるのを防ぎます。ページの見た目は変わりません。

```yaml
sass:
  style: compressed
  silence_deprecations: [if-function]
```

`_data/theme.yml` で、トップの画像を新しいデータの資料に替えます。

```yaml
featured-image: local_chokanzu
```

サンプルデータについて:

- 大半の資料は、`manifest` の列に、東京大学の IIIF サーバにあるマニフェストの URL が入っています。
- 2 件にはマニフェストがありません。画像は `objects/` にあります。1 枚ものの地図（`local_chokanzu`）と、9 枚の本（`local_gunpo09`、子の行が 9 行）です。手順 2 で、この 2 件のマニフェストを作ります。
- 60 件の `display_template` は、すでに `iiif` になっています。手順 2 までは、CB-CSV にこのレイアウトがありません。ビルドのときに知らせが出て、ふつうの資料ページで表示されます。
- 設定の CSV の表示名は日本語です（一覧、検索など）。

### 0-3. 動くことを確かめる

```
bundle install
bundle exec jekyll s
```

http://localhost:4000/ を開き、一覧のページに資料が並べば準備はできています。
（起動の記録には `http://127.0.0.1:4000` と出ますが、同じ場所です。手順 2 のために、`localhost` の方で開いてください。）

起動の記録には、ほかに次の 2 つが出ますが、どちらも気にしなくて構いません。

- `Notice cb_page_gen: could not find layout(s) item/iiif`: サンプルデータが、手順 2 で足すレイアウトを指定しているためです。それまでは、ふつうの資料ページで表示されます。
- `Deprecation Warning [if-function]`: 0-2 の `silence_deprecations` の行を足し忘れると出ます。CB-CSV のスタイルの書き方が、新しい Sass では古いと知らせるもので、ページの見た目は変わりません。

トップページは次のようになります。CB-CSV のもとの見た目のまま、メニューが日本語になり、トップの画像が地図に替わっています。

![サンプルデータを入れた CB-CSV のトップページ](/assets/images/ja/walkthrough/00-start-home.png)

ここで、検索欄に「鳥瞰図」と入れてみてください。
題名にこの語を含む資料が 2 件あるのに、**0 件になります**。
まず、これを直します。

![CB-CSV のもとの検索で「鳥瞰図」が 0 件になる](/assets/images/ja/walkthrough/01-start-search.png)

## 1. CJK Search

CB-CSV の検索ページは、lunr.js という部品を英語向けの設定で使っています。
lunr は、単語の前後からラテン文字と数字以外の文字を削ります。
そのため、漢字やかなの語は空になってしまいます。

この add-on は、[cjk_index](https://rubygems.org/gems/cjk_index) という gem で、ビルドのときに独自の検索索引を作ります。
CJK の文字は、項目の中のどこにあっても当たります。
旧字と新字（圖と図）、ひらがなとカタカナ、それに設定しだいで繁体字と簡体字を、同じ字として扱います。

### 手順

1. add-on をプロジェクトにコピーします。ファイルはすべて新しい名前です。`--ignore-existing` を付けているので、プロジェクトのファイルが上書きされることはありません。

   ```
   rsync -a --ignore-existing --exclude .git --exclude 'README*' --exclude LICENSE ../cjk-search_cb-add-on/ ./
   ```

   レイアウト 2 つ（`search-cjk`・`browse-cjk`）と、それぞれのスクリプトが入ります。

2. `Gemfile` の最後に足します。

   ```ruby
   # CJK search: search index at build time (cjk-search_cb-add-on)
   group :jekyll_plugins do
     gem 'cjk_index', '~> 1.1', require: 'cjk_index/jekyll'
   end
   ```

3. `_config.yml` の最後に足します。

   ```yaml
   # CJK search: also accept Simplified Chinese, without joining pairs that are different characters in Japanese (cjk-search_cb-add-on)
   cjk_index:
     variants: [ja, zh-safe]
   ```

   CB-CSV のサイト（`_data/config-search.csv` があるサイト）では、CB のもとの検索と同じく `_data/config-search.csv` で `index` が `true` の項目を自動で索引に入れ、日本語の旧字・新字（`variants: [ja]`）を同じ字として扱います。
   日本語だけのコレクションなら、`_config.yml` の変更は要りません。ここではサンプルデータに中国語の題名があるので、簡体字でも引けるよう `zh-safe` を足しています。
`zh-safe` は、繁体字と簡体字が 1 対 1 に対応する組だけを同じ字にします。

4. 2 つのページを、新しいレイアウトに切り替えます。
   - `pages/search.md`: `layout: search` → `layout: search-cjk`
   - `pages/browse.md`: `layout: browse` → `layout: browse-cjk`

5. サーバを止め（Ctrl-C）、`bundle install` のあと、もう一度 `bundle exec jekyll s` を実行します。`Gemfile` と `_config.yml` の変更は、起動のときにしか読まれません。
   起動し直す前に検索ページを開くと、記録に `ERROR '/assets/cjk-index/cjk-index.js' not found.` と出ます。索引がまだ作られていないためで、起動し直せば消えます。

### 確かめる

ビルドの記録に `cjk_index: assets/cjk-index/search.json (… documents)` の行が出ます。
検索ページで、次のように引けます。

| 検索語 | 件数 | 理由 |
|---|---|---|
| 鳥瞰図 | 2 | 題名は旧字の「鳥瞰圖」 |
| 帝国大学 | 8 | 「帝國大學」に当たる |
| 图说 | 8 | 簡体字。「圖說」「図説」に当たる |
| ずせつ | 7 | ひらがな。`title_kana` の列の読み「ズセツ」に当たる |

一覧のページの絞り込み欄も、同じ決まりで引けます。

「鳥瞰図」は 2 件になり、旧字の「鳥瞰圖」が強調されます。

![CJK Search を足したあと、「鳥瞰図」で 2 件](/assets/images/ja/walkthrough/10-cjk-search.png)

「帝国大学」では、「帝國大學」と書かれた資料が当たります。

![「帝国大学」で「帝國大學」が当たる](/assets/images/ja/walkthrough/11-cjk-search-teikoku.png)

### 注意

- **`zh-safe` ではなく `zh` にすると、日本語では別の字である組も同じ字になります。** 「面」と「麺」、「歴」と「暦」、「後」と「后」などです。日本語の資料では `zh` を使わないでください。中国語の資料が無いコレクションなら `variants: [ja]` で足ります。
- `zh-safe` では、簡体字 1 字が繁体字の複数の字に当たるもの（「录」→「錄」「彔」など）は同じ字にしません。そのため「实录」では「實錄」に当たりません。
- **読みは推測しません。**「とうきょう」では「東京」に当たりません。サンプルデータは、読みを `title_kana` の列に入れ、`config-search.csv` で `index` を `true`、`display` を `false` にしています。
- CJK のメタデータの整え方と、できないことは、add-on の README に書いてあります。

## 2. Static IIIF

IIIF マニフェストがあれば、どの IIIF ビューアや道具でも、1 つの URL から資料を開けます。
この add-on は、`objects/` に画像がある資料について、ビルドのときにマニフェストを作ります。
元にするのは、今あるメタデータの CSV です。
画像サーバも、CSV の新しい列も要りません。
実際の処理は [static_iiif](https://github.com/nakamura196/static_iiif) という gem が行います。

### 手順

1. add-on をコピーします。

   ```
   rsync -a --ignore-existing --exclude .git --exclude 'README*' --exclude LICENSE ../static-iiif_cb-add-on/ ./
   ```

   資料ページのレイアウト `iiif`（`_layouts/item/iiif.html`）、Universal Viewer の部品（`_includes/feature/iiif-viewer.html`）、任意で使う rake のタスクが入ります。

2. `Gemfile` の最後に足します。

   ```ruby
   # static IIIF: manifests at build time (static-iiif_cb-add-on)
   group :jekyll_plugins do
     gem 'static_iiif', git: 'https://github.com/nakamura196/static_iiif.git', tag: 'v0.5.3', require: 'static_iiif/jekyll'
   end
   ```

   この gem はまだ RubyGems に出していません。`tag` で版 0.5.3 に固定しています。
   
   CB-CSV のサイト（`_data/config-metadata.csv` があるサイト）では、`description`・`rightsstatement`・資料ページへの URL・サイトの提供者情報などが自動でマニフェストに入るため、`_config.yml` の変更は要りません（項目名の言語を指定したいときだけ、`static_iiif: manifests: language: ja` を `_config.yml` に足します）。

3. サーバを起動し直します（`bundle install` のあと `bundle exec jekyll s`）。

### 確かめる

- http://localhost:4000/iiif/3/local_gunpo09/manifest.json が、9 枚のキャンバスを持つマニフェストになっています。子の行 1 行が 1 枚で、CSV の順に並びます。
- 資料ページ http://localhost:4000/items/local_gunpo09.html で、本が Universal Viewer に出ます。ビューアの下に、マニフェストへのリンクと、Mirador で開くボタンがあります。
- `manifest` の列がある資料（残りの 58 件）も、同じレイアウトで、大学のマニフェストを表示します。

![local_gunpo09 の資料ページ。9 枚の本が Universal Viewer に出る](/assets/images/ja/walkthrough/20-iiif-item.png)

サイトは `127.0.0.1` ではなく `localhost` で開いてください。
マニフェストにはサイトの完全な URL が入り、`jekyll s` は `http://localhost:4000` を使うからです。

大学のサーバは、`localhost` のページからの読み込みを断ります。
そのため手元では、残りの 58 件のビューアが空になります。
公開したサイトでは表示されます。
手元でも見たいときは、`_includes/head/head.html` の `<meta charset="utf-8">` の次の行に、次の 1 行を足してください（`jekyll s` のときだけ効きます）。

```liquid
{% if jekyll.environment == "development" %}<meta name="referrer" content="no-referrer">{% endif %}
```

### 大きな画像を拡大できるようにする（任意）

地図の `local_chokanzu` は大きな画像です。
この手順をしないと、ビューアは画像を丸ごと読み込みます。
libvips のコマンド（macOS は `brew install vips`、Ubuntu は `apt-get install libvips-tools`）を入れて、次を実行します。

```
bundle exec rake generate_iiif
```

メタデータの CSV の `object_location` に書かれている画像について、IIIF Image API の level 0 のファイル（決まった数種類の大きさと、4000 px を超える画像のタイル）が `objects/iiif/3/<名前>/` にできます（CSV に載っていないテンプレートのサンプル画像は飛ばします）。
これもコミットします（CB-CSV の `.gitignore` には最初から `objects/` が入っているので、`.gitignore` から `objects/` の行を消してからコミットしてください）。
次のビルドから、マニフェストがこれを使います。

### 注意

- **直すのは CSV です。マニフェストは直しません。** マニフェストはビルドのたびに作り直されます。
- **公開の前に `_config.yml` の `url` を設定してください。** マニフェストに公開先の URL が入るようにするためです。
- 画像がすでに別の IIIF サーバにある場合も使えます（`object_location` に `info.json` の URL を書く）。add-on の README を見てください。

## 3. Museum Theme

この add-on には、サイト全体の見た目が 2 つ入っています。
`modern`（白と紺、1 行のヘッダー）と `museum`（温かい紙の色、明朝系の見出し）です。
どちらにも暗い配色があり、明暗の切り替えボタンも付けられます。
色や書体は Bootstrap の CSS 変数で替えているので、CB-CSV のもとのページも、テンプレートを直さずに見た目がそろいます。

### 手順

1. add-on をコピーします。

   ```
   rsync -a --ignore-existing --exclude .git --exclude 'README*' --exclude LICENSE ../museum-theme_cb-add-on/ ./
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

     あわせて、同じ `_layouts/default.html` の先頭にある `<html lang="en"` を `<html lang="ja"` に替えます（または `_config.yml` に `lang: ja` を足します）。ページが日本語であることをブラウザに伝え、テーマの書体の選び方もこれに従います。

3. `_data/theme.yml` に足します。

   ```yaml
   theme-style: modern     # modern / museum
   color-mode-toggle: true # light/dark switch in the menu
   ```

   日本語の書体を使うときは、同じファイルの `font-cdn` で、Google Fonts の Noto Sans JP と Noto Serif JP を読み込みます（cb-ja-demo の `_data/theme.yml` を見てください）。
   設定しなければ、端末の書体で表示されます。

4. 任意: ミュージアム風のトップページ。`pages/index.md` の先頭（front matter）を次のようにします。

   ```yaml
   ---
   layout: home-museum
   title: Home
   permalink: /
   banner-featured-image: true
   search-examples:
     - 鳥瞰図
     - 实录
   ---
   ```

   大きな検索欄と検索語の例、時代ごとの入口（`era` の列から作ります）、資料の一覧が並びます。

   ![modern のまま home-museum にしたトップページ](/assets/images/ja/walkthrough/32-modern-home-museum.png)

5. サーバを起動し直します。

### 確かめる

- ヘッダーが 1 行になります。サイト名、メニュー、検索欄、月の形のボタンが並びます。ボタンを押すと暗い配色になり、ページを読み直しても暗いままです。
- 一覧と検索のページの右上に「グリッド / リスト」の切り替えボタンが出ます。
- `_data/theme.yml` を `theme-style: museum` にして起動し直すと、メニューの上に題名の帯が戻り、見出しが明朝系になります。
- 手順 1 の検索・一覧のページと、手順 2 のビューアも、同じ見た目になります。

`modern` の一覧のページです。

![modern の一覧のページ](/assets/images/ja/walkthrough/30-modern-browse.png)

月の形のボタンを押すと、暗い配色になります。

![modern の暗い配色](/assets/images/ja/walkthrough/31-modern-dark.png)

`museum` にしたときのトップページ（手順 4 のレイアウト）と資料ページです。

![museum のトップページ](/assets/images/ja/walkthrough/33-museum-home.png)

![museum の資料ページ](/assets/images/ja/walkthrough/34-museum-item.png)

テーマを外すときは、手順 2 の書き足しを元に戻します。

## 4. 画面の多言語化

ここまでで、メニュー（設定の CSV から）とメタデータは日本語になりました。
ただし、CB-CSV のもとの画面の文言（ボタン、「Search Options」などの見出し）は英語のままです。

この文言をどう訳すか、1 つのサイトを 2 か国語で作るにはどうするかは、CollectionBuilder のチームと相談しているところです。
新しいテンプレートにするか、CB-Translate を更新するかを決めます。
形が決まったら、この節を書きます。

それまでは、cb-ja-demo が動く例の 1 つです。
1 つのリポジトリから、日本語のサイト（`/`）と英語のサイト（`/en/`）を作っています。

## 5. GitHub Pages で公開する

GitHub Pages の「Deploy from a branch」のビルドは、決められた少数のプラグインしか動かしません。
CB-CSV は、add-on が無くても自前のプラグイン（`_plugins/` の中。資料ページを作る `cb_page_gen` など）を使います。
そのため、もとの CB-CSV でも、この方式では資料ページができません（CB-CSV の `docs/plugins.md` にも書かれています）。
そこで、GitHub Actions でビルドします。add-on の gem も、同じビルドの中で動きます。
（手元で `bundle exec jekyll build` して、できた `_site/` をふつうの Web サーバに置く方法もあります。）

1. `_config.yml` で `url` と `baseurl` を設定します。例:

   ```yaml
   url: https://<あなたのアカウント>.github.io
   baseurl: /my-collection
   ```

2. リポジトリの Settings → Pages で、Source を「GitHub Actions」にします。

3. `.github/workflows/pages.yml` を作ります。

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
         - uses: ruby/setup-ruby@14594264cd68ce8a2345dd349bc3d138a4ef85c8 # v1.327.0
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

4. コミットして push します。ワークフローが終わったら `https://<あなたのアカウント>.github.io/my-collection/` を開き、検索、ビューアのある資料ページ、明暗の切り替えを確かめます。

注意:

- `JEKYLL_ENV: production` にすると、手順 2 の level 0 の画像ファイルが、リンクではなく本物のファイルとして書き出されます。
- タイルはファイルの数が多くなります。GitHub Pages のサイトは 1 GB までです。本番用にビルドしたあと、`du -shL _site` で大きさを測ってください。

## 次に読むもの

- 各 add-on の README: すべての設定、CJK のメタデータの整え方、自分のテーマの作り方。
- [cb-ja-demo](https://nakamura196.github.io/cb-ja-demo/): 完成したサイト（日本語と英語）。
- [cb-theme-test](https://nakamura196.github.io/cb-theme-test/): CB-CSV のデモデータに、テーマと静的 IIIF を入れたサイト。

文章: CC BY-SA 4.0。コードの例: MIT。
{% endraw %}
