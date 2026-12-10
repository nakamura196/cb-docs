---
title: 日本語版で足したアドオン
nav_order: 1
has_children: true
---

# 日本語版で足したアドオン

{:.alert .alert-yellow}
この節は日本語版で足したものです（英語の原文はありません）。
ここで紹介するアドオンは開発中で、CollectionBuilder のチームと相談しながら整えています。

CollectionBuilder は英語の資料を前提に作られています。
日本語・中国語・韓国語（CJK）の資料を入れると、そのままでは次の 3 つで困ります。

1. **検索で見つからない。** 資料名をそのまま入れても 0 件になります。
   CB の検索（Lunr）は、語の前後の記号を削る処理で、漢字やかなまで削ってしまうためです。
   また、語を空白で区切るので、空白のない日本語の文は一続きの 1 語として扱われます。
2. **画面の文言が英語のまま。** ボタンや見出し（「Search Options」など）は、テンプレートに英語で書かれています。
3. **IIIF は表示だけ。** 外の IIIF の資料を見せることはできますが、自分の画像を IIIF として公開する仕組みはありません。

また、静的なサイトなので、ほかのシステムに資料のデータを渡す窓口（OAI-PMH など）もありません。

この節では、1 と 3 を解決するアドオンと、見た目を整えるアドオン、ほかのシステムとつなぐアドオンを紹介します。
どれも CB-CSV のリポジトリにファイルや gem を足すだけで使え、もとのファイルを上書きしません。

## 日本語・CJK の資料のために

| アドオン | できること | リポジトリ |
|---|---|---|
| CJK Search | 日本語・中国語・韓国語の文字で引ける検索。旧字と新字（「帝國大學」と「帝国大学」）、かなとカナも同じものとして引けます | [cjk-search_cb-add-on](https://github.com/CollectionBuilder/cjk-search_cb-add-on) |
| Static IIIF | ビルドのときにメタデータの CSV から IIIF マニフェストを作り、Universal Viewer で見せます。画像サーバは要りません | [static-iiif_cb-add-on](https://github.com/CollectionBuilder/static-iiif_cb-add-on) |
| Museum Theme | サイト全体の新しい見た目、美術館風のトップページ、ライト／ダークの切り替え | [museum-theme_cb-add-on](https://github.com/CollectionBuilder/museum-theme_cb-add-on) |

2 の画面の多言語化は、テンプレート [CB-multilingual](https://github.com/CollectionBuilder/cb-multilingual) で行います。
画面の文言を言語ごとのファイルに分け、日本語と英語のように複数の言語のサイトを一度に作ります。上の 3 つのアドオンも入っています。

## ほかのシステムとつなぐために

| アドオン | できること | リポジトリ |
|---|---|---|
| Static OAI-PMH | OAI-PMH 2.0 の応答を、ビルドのときにすべてファイルとして書き出します。OAI-PMH で資料を集めるシステム（ハーベスタ）に、メタデータを渡せます | [static_oai_pmh](https://github.com/nakamura196/static_oai_pmh) |
| Static ResourceSync | ResourceSync 1.1 の一覧（資料のページ・マニフェスト・画像と、過去 90 日の追加・更新・削除）を書き出します。受け取る側は、変わったものだけを取り直せます | [static_resourcesync](https://github.com/nakamura196/static_resourcesync) |

この 2 つは RubyGems にはまだ出しておらず、`Gemfile` で GitHub から直接入れます。

## Omeka S から移すときの対応

Omeka S で使われることの多いモジュールと、その代わりになるアドオンです。

| Omeka S | CollectionBuilder とアドオン |
|---|---|
| 資料の登録（管理画面・CSV Import） | メタデータの CSV を直して、サイトを作り直す |
| IIIF Server モジュール（マニフェスト） | Static IIIF |
| Image Server モジュール（画像の拡大） | Static IIIF の Rake タスク（IIIF Image API レベル 0 のファイル） |
| OAI-PMH Repository モジュール | Static OAI-PMH |
| 検索 | CJK Search |
| テーマ | Museum Theme |

サーバで動くプログラムとデータベースが無くなるので、ソフトの更新や管理画面の守りが要らなくなります。
そのかわり、資料の追加や修正のたびに、サイトを作り直します。

## 動画で見る

元の CB と、アドオンを足した版とを並べて比べた実演です（2 分 24 秒）。

<div class="video-embed">
<iframe src="https://www.youtube-nocookie.com/embed/B1PO2l3iPHo" title="CollectionBuilder 日本語対応の実演" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe>
</div>

英語版: [https://www.youtube.com/watch?v=me46kC3JU8Q](https://www.youtube.com/watch?v=me46kC3JU8Q)


## 使用例

- [CB-multilingual](https://collectionbuilder.github.io/cb-multilingual/)（[リポジトリ](https://github.com/CollectionBuilder/cb-multilingual)）: 英語と日本語の 2 か国語のテンプレート。3 つのアドオンと、デモの資料（CB-CSV の Idaho の資料と、CJK の試験用の資料 11 件。[ウォークスルー]({{ '/ja/docs/cjk/walkthrough/' | relative_url }})の題材）が入っています
- [cb-ja-demo](https://nakamura196.github.io/cb-ja-demo/)（[リポジトリ](https://github.com/nakamura196/cb-ja-demo)）: 東京大学の資料 60 件。日本語・中国語・韓国語を含み、3 つのアドオンをすべて使っています。日本語と英語の 2 か国語のサイトです
- [cb-theme-test](https://nakamura196.github.io/cb-theme-test/): CB-CSV のデモデータ（英語）に、Museum Theme と Static IIIF を入れたサイトです

## はじめ方

1. [ウォークスルー]({{ '/ja/docs/cjk/walkthrough/' | relative_url }})で、新しい CB-CSV のプロジェクトに 3 つのアドオンを順に足します（1 時間ほど）
2. 細かな設定は、[各アドオンの紹介]({{ '/ja/docs/cjk/add-ons/' | relative_url }})と、各リポジトリの README（日本語版あり）を見てください
3. CB そのものの使い方は、この日本語版のほかのページ（原文の訳）にあります。はじめての方は[ウォークスルー]({{ '/ja/docs/walkthroughs/' | relative_url }})の CSV の回からどうぞ

## 日本語で読める情報について

2026 年 12 月の時点で、CollectionBuilder を扱った日本語の記事・論文は、ほとんど見当たりません。
この日本語版は、その入口を作るために訳したものです。

英語では、次のような文献があります。

- Devin Becker, Evan Williamson, Olivia Wikle. "CollectionBuilder-CONTENTdm: Developing a Static Web 'Skin' for CONTENTdm-based Digital Collections." *Code4Lib Journal*, 49, 2020. <https://journal.code4lib.org/articles/15326>
- Olivia Wikle, Evan Peter Williamson. "Static Web Methodology as a Sustainable Approach to Digital Humanities Projects." *Code4Lib Journal*, 60, 2025. <https://journal.code4lib.org/articles/18372>
- Hanwen Dong, Perri Moreno, Tyler Rodrigues, Julia Stone. "Enhancing Discoverability: Transitioning a Board Game Collection from a LibGuide to a CollectionBuilder Site." *Information Technology and Libraries*, 44(1), 2025. <https://doi.org/10.5860/ital.v44i1.17075>
- Briar Rose Pelletier. "The MAPS Online Archive & Repository: Creating a Digital Twin of Community-Based Cultural Heritage with CollectionBuilder." *Journal of the Japanese Association for Digital Humanities*, 8(1), 2025. <https://doi.org/10.17928/jjadh.8.1_27>

## 問い合わせ

この節と日本語訳についてのご意見は、[このサイトのリポジトリの Issue](https://github.com/nakamura196/cb-docs/issues) へお寄せください。
CollectionBuilder そのものについては、[CollectionBuilder Discussion Forum](https://github.com/orgs/CollectionBuilder/discussions)（英語）があります。

文章: CC BY-SA 4.0。訳・この節の執筆: 中村 覚（東京大学）
