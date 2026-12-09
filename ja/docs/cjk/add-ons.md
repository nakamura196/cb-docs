---
title: アドオンの紹介
parent: 日本語版で足したアドオン
nav_order: 2
---

# アドオンの紹介

{:.alert .alert-yellow}
この節は日本語版で足したものです（英語の原文はありません）。
各アドオンの説明は、それぞれのリポジトリの README の冒頭をもとにしています。設定のすべては README を見てください。

前半の 3 つ（日本語・CJK の資料のため）は、CB-CSV のリポジトリにファイルを足すだけで使えます。gem は要りません（ビルドのときに動くコードは `_plugins/` に同梱されています）。
もとのファイルを上書きしません。書き足しが要る数行は、各 README の「既存ファイルへの変更」の節にまとめてあります。
後半の 2 つ（ほかのシステムとつなぐため）は、`Gemfile` に gem を 1 行足して使います。

## CJK Search（日中韓の検索）

CollectionBuilder の検索ページは [lunr.js](https://lunrjs.com/) を英語の設定で使っています。lunr は語の両端からラテン文字・数字以外の文字を取り除きます。漢字・かな・ハングルはすべて取り除かれるので、日本語・中国語・韓国語で検索すると、題名そのものを入れても **1 件も出ません**。一覧（Browse）ページの絞り込み欄は、書かれたとおりの文字列なら見つけますが、書き方の違うもの（旧字体と新字体、ひらがなとカタカナ、全角の英数字）は見つけません。

このアドオンは、この 2 つを [cjk_index](https://github.com/nakamura196/cjk_index) gem（[RubyGems](https://rubygems.org/gems/cjk_index)）の規則に置き換えます。その Jekyll プラグインの写しを `_plugins/` に同梱しているので、`Gemfile` は変えません。

- **検索ページ**: サイトのビルド時に、`_data/config-search.csv` で `index` にした項目から検索用の索引を作ります。日中韓の文字は、項目のどこにあっても当たります（「大學」で「東京帝國大學」が当たる）。辞書は使いません。結果の一致箇所に印を付けます。
- **一覧ページ**: 絞り込み欄の文字の比べ方を同じ規則にします。日付の範囲、並べ替え、ファセットは今までどおりです。
- **両方に共通**: 書き方の違う文字を同じとみなします。旧字体と新字体（圖 / 図）、ひらがなとカタカナ、全角と半角、「々」。繁体字と簡体字、古いハングルも足せます（[異体字の扱い](https://github.com/CollectionBuilder/cjk-search_cb-add-on/blob/main/README.ja.md#異体字の扱い)）。英語などもそのまま使えます。最後の語は前方一致になり、5 文字以上の語は 1 文字の打ち間違いを許します。

[違いを試す](https://nakamura196.github.io/cb-ja-demo/compare.html)（同じデータを元の検索と cjk_index で並べたもの）。[2 分の動画](https://www.youtube.com/watch?v=B1PO2l3iPHo)もあります。

このアドオンの中身:

| ファイル | 役割 |
| --- | --- |
| `_layouts/search-cjk.html` | 検索ページのレイアウト。`search` レイアウトと同じで、検索のしかたの説明を日中韓向けにしたもの |
| `_includes/js/lunr-cjk-js.html` | 検索ページのスクリプト。作っておいた索引を読み、元のページと同じ形で結果を出し、一致箇所に印を付ける |
| `_layouts/browse-cjk.html` | 一覧ページのレイアウト。`browse` レイアウトに下のスクリプトを付けたもの |
| `_includes/js/browse-cjk-js.html` | 一覧ページのスクリプト。CollectionBuilder 本体の `js/browse-js.html` をそのまま読み込み、絞り込み欄の文字の比べ方だけを日中韓に対応したものに差し替える |
| `_plugins/cjk_index/` | サイトのビルドのときに検索の索引を作る。cjk_index gem の Jekyll プラグインの写しで、異体字の表とライセンスも含む（中の `README.md` を参照）。編集しない。更新はフォルダごと入れ替える |

本体の `search`・`browse` レイアウトとそのスクリプトは変えません。元に戻すときは、ページごとに 1 行を戻すだけです。

README（日本語）: <https://github.com/CollectionBuilder/cjk-search_cb-add-on/blob/main/README.ja.md>  
README（English）: <https://github.com/CollectionBuilder/cjk-search_cb-add-on#readme>

## Static IIIF（静的 IIIF）

[IIIF](https://iiif.io/) は、文化資源の画像を共有するための国際的な規格です。IIIF の *マニフェスト* は、1 件の資料とその画像を記述したファイルです。マニフェストの URL があれば、どの IIIF ビューア（[Universal Viewer](https://universalviewer.io/)、[Mirador](https://projectmirador.org/)）や道具でも、その資料を開けます。

CollectionBuilder は、ほかの機関が公開しているマニフェストを表示することはできます。このアドオンは、自分の資料のマニフェストを、サイトのビルド時に、手元のメタデータの CSV から作ります。

- **マニフェスト**（[IIIF Presentation 3](https://iiif.io/api/presentation/3.0/)）を、資料ごとに `/iiif/3/<objectid>/manifest.json` に作ります。資料の画像は CollectionBuilder と同じ決まりで探します。資料の `object_location`、複合資料なら各子行の `object_location` を、CSV の順に使います。列を足す必要はありません。`_data/config-metadata.csv` のほかの項目は、マニフェストの metadata になります。
- **資料ページのレイアウト**。マニフェストを Universal Viewer で表示し、マニフェストへのリンクと、Mirador で開くボタンを付けます。
- **大きな画像の拡大（任意）**。Rake タスクが [IIIF Image API](https://iiif.io/api/image/3.0/) のレベル 0 のファイル（決まった数種の大きさと、長辺 4000px を超える画像のタイル）を作ります。地図や絵巻をビューアで拡大できます。中身はただのファイルなので、GitHub Pages でもふつうの Web サーバでも置けます。
- **ほかの IIIF サーバの画像**（図書館や大学のもの）も使えます。`object_location` に、その画像の `info.json` の URL を書きます。

処理をしているのは [static_iiif](https://github.com/nakamura196/static_iiif) というライブラリの Jekyll プラグインと Rake タスクです。`_plugins/static_iiif/` に写してあるので、gem を入れる必要はありません。設定の一覧は、その README にあります。

このアドオンに入っているもの:

| ファイル | 役割 |
| --- | --- |
| `_layouts/item/iiif.html` | 資料ページのレイアウト。資料のマニフェストを Universal Viewer で表示し、ダウンロードのボタンを付ける |
| `_includes/feature/iiif-viewer.html` | 任意のマニフェストを表示する Universal Viewer。資料ページでもふつうのページでも使える |
| `rakelib/generate_iiif.rake` | `rake generate_iiif`。拡大用のレベル 0 の画像ファイルを作る（任意）。`rake iiif_sizes`。ほかの IIIF サーバの画像の大きさを読む |
| `_plugins/static_iiif/` | static_iiif ライブラリの写し。編集しない |

README（日本語）: <https://github.com/CollectionBuilder/static-iiif_cb-add-on/blob/main/README.ja.md>  
README（English）: <https://github.com/CollectionBuilder/static-iiif_cb-add-on#readme>

## Museum Theme（ミュージアムテーマ）

サイト全体の見た目を 2 種類から選べます。

- **modern**: 白と紺。見出しはゴシック体。サイト名・メニュー・検索が 1 行に並ぶ
- **museum**: 生成りの紙の色。見出しは明朝体。タイトルの帯がメニューの上に出る

どちらにもダーク用の配色があります。メニューに切り替えボタンを出すこともできます（閲覧者が選ぶまでは OS の設定に従います）。
スタイルは CB-CSV が使っている Bootstrap 5.3 の [CSS 変数](https://getbootstrap.com/docs/5.3/customize/css-variables/) を通して効くので、CollectionBuilder の部品（ボタン、モーダル、表、一覧・検索ページ）は、テンプレートを変えなくても配色に従います。
フォントはページの言語で選ばれます。英語・日本語・中国語・韓国語の資料で同じテーマが使えます。
フォントのファイルやライブラリは足しません。

このアドオンに入っているもの:

| ファイル | 役割 |
| --- | --- |
| `_sass/_museum.scss` | museum の配色（`--museum-*` の変数）と部品のスタイル |
| `_sass/_modern.scss` | modern の配色、ダークの配色、1 行のヘッダー、資料ページの組み方 |
| `_includes/head/color-mode.html` | ページを描く前に、見た目（`data-style`）、ライト／ダーク、格子／リストの表示を決める（ダークのページが一瞬白く光らないように） |
| `_includes/color-mode-toggle.html` | メニューのライト／ダーク切り替えボタン |
| `_includes/museum-header.html` | 全ページの上端。メニューとタイトルの帯を、見た目に合った順で出す |
| `_includes/museum-nav.html` | テーマのメニューの帯。CB-CSV の `collection-nav.html` の写しに、サイト名（modern）と切り替えボタンを足し、狭い画面のロゴを外したもの |
| `_includes/museum-nav-extra.html` | メニューの帯の検索欄の後ろにある空きの枠。自分の項目（言語の切り替えなど）を置く |
| `_includes/view-mode-toggle.html` | 一覧と検索のページの、格子／リストの切り替えボタン |
| `_layouts/home-museum.html` | 任意のトップページ。大きな検索欄、検索語の例、画像の一覧 |

README（日本語）: <https://github.com/CollectionBuilder/museum-theme_cb-add-on/blob/main/README.ja.md>  
README（English）: <https://github.com/CollectionBuilder/museum-theme_cb-add-on#readme>

## Static OAI-PMH

[OAI-PMH](https://www.openarchives.org/pmh/) は、デジタルアーカイブや機関リポジトリのメタデータを、ほかのシステムがまとめて集める（ハーベストする）ための規格です。
Omeka S では OAI-PMH Repository モジュールが受け持ちます。CollectionBuilder には、この窓口がありません。

このアドオン（gem）は、ハーベスタが求めうる応答をすべて、ビルドのときにファイルとして書き出します。

- `Identify`・`ListMetadataFormats`・`ListSets`・`ListRecords`・`ListIdentifiers`・`GetRecord` の応答を、`_site/oai-static/` に書き出します。
- `/oai?verb=...` への問い合わせには、小さな Cloudflare Pages Function（`functions/oai.js`）が、該当するファイルを返します。
- Cloudflare を使わないときは、Apache の `.htaccess`（`mod_rewrite` の規則）でも同じ振り分けができます。PHP もプログラムも要りません。
- ビルドのたびに中身のハッシュを計算し、公開中のサイトの `state.json` と比べます。中身が変わっていなければ、更新日は前のままです。状態をリポジトリに書き込むことはありません。
- 一覧は 1 回の応答で全件を返します（`resumptionToken` は出しません）。数千件までのコレクションを想定しています。

OAI-PMH は URL のクエリ文字列（`?verb=...`）で答えを変えるので、GitHub Pages だけでは動きません。Cloudflare Pages か、`.htaccess` が使える Web サーバに置いてください。

```ruby
group :jekyll_plugins do
  gem "static_oai_pmh", git: "https://github.com/nakamura196/static_oai_pmh.git", require: "static_oai_pmh/jekyll"
end
```

README（日本語）: <https://github.com/nakamura196/static_oai_pmh/blob/main/README.ja.md>  
README（English）: <https://github.com/nakamura196/static_oai_pmh#readme>

## Static ResourceSync

[ResourceSync](https://www.openarchives.org/rs/)（ANSI/NISO Z39.99）は、サイトにあるファイルの一覧と、その変更の一覧を公開する規格です。
受け取る側は、一覧を読んで、変わったファイルだけを取り直せます。OAI-PMH の静的サイト向けの代わりとして使えます。

このアドオン（gem）は、ビルドのときに次の 4 つを書き出します。

- **Source Description**: 入口。サイトのルートに置くときは `/.well-known/resourcesync`
- **Capability List**: `/resourcesync/capabilitylist.xml`
- **Resource List**: 資料のページ、IIIF マニフェスト、データの書き出し、画像の一覧。それぞれに更新日・MD5・大きさが付きます
- **Change List**: 過去 90 日の追加・更新・削除

あわせて、すべての HTML ページの `<head>` に `<link rel="resourcesync">` を足します。
GitHub Actions のように毎回まっさらな状態でビルドするときは、公開中の一覧をネットから読み、MD5 を比べて変更を見つけます。状態をリポジトリに書き込むことはありません。

標準的な CB-CSV のサイトなら、`_config.yml` の変更は要りません。

```ruby
group :jekyll_plugins do
  gem "static_resourcesync", git: "https://github.com/nakamura196/static_resourcesync.git", require: "static_resourcesync/jekyll"
end
```

受け取る側の試し用に、Python の標準ライブラリだけで動く小さなハーベスタ（`scripts/resourcesync_harvest.py`）が付いています。

README（English）: <https://github.com/nakamura196/static_resourcesync#readme>（日本語版はまだありません）
