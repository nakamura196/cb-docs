---
title: ページの基本
parent: ページの編集
nav_order: 1
---

# ページの基本

コレクションのサイトに表示されるページは、プロジェクトのリポジトリ内の "pages" フォルダにある [Markdown]({{ '/ja/docs/glossary/#markdown' | relative_url }}) ファイルから作られます。
Jekyll がその内容を処理し、テンプレートの要素で包んで最終的な HTML ページを出力するため、通常はこれらを「スタブ」と呼びます。

ページのスタブのほとんどは、"Browse"（一覧）や "Subjects"（主題）といった CollectionBuilder の可視化機能のためのプレースホルダーであるため、**既定のページスタブを編集する必要はほとんどありません。**

ただし、["about.md" の編集]({{ '/ja/docs/pages/interpretive/' | relative_url }}) や、必要に応じて [解説ページの追加]({{ '/ja/docs/pages/add_page/' | relative_url }}) は *ぜひ* 行ってみてください。

以下の節では、ページファイルの重要な基本事項を説明します。

## YAML フロントマター

Jekyll がページのスタブを処理するには、ファイルの先頭に [「YAML フロントマター」](https://jekyllrb.com/docs/front-matter/) が含まれている必要があります。
"pages" フォルダにあるいずれかのスタブを開くと、その例を見ることができます。
次のような形をしています。

```yaml
---
title: Browse
layout: browse
permalink: /browse.html
---
```

フロントマターのブロックは `---` で始まり、`---` で終わります。
その行と行の間の内容は、Jekyll によって [YAML]({{ '/ja/docs/glossary/#yaml' | relative_url }}) データとして読み込まれます（重要な点として、ここは Markdown ではありません）。
"_config.yml" や "theme.yml" を編集するときと同様に、この部分はキーと値のペアで記述し、Jekyll が参照する特別なキーがいくつか含まれます。

- `title` はページのメタタグに使われます。
- `layout` は "_layouts" フォルダ内のテンプレートファイルに対応します（詳しくは [Jekyll のレイアウト](https://jekyllrb.com/docs/layouts/) を参照してください）。CollectionBuilder には、特定のページ種別に応じたさまざまなレイアウトが用意されています。
- `permalink` は、サイト内のどこにページを出力するかを Jekyll に伝えます。スラッシュ `/` で始まり、スタブに対応するファイル名に拡張子 `.html` を付けたものにします。

ページや設定の選択肢に関する補足情報が、コメント（`#` に続く行）として書かれていることもあります。

フロントマターのブロックは、最終的なページには *表示されません*。
フロントマターのブロックより下の行は Jekyll によって Markdown として解釈され、生成されたウェブページに表示される本文になります。

## Markdown (.md)

CollectionBuilder の既定のページスタブは [Markdown](https://daringfireball.net/projects/markdown/syntax) で書かれているため、拡張子が ".md" になっています。
Markdown は、ウェブ向けの内容を手軽に書くための標準的な記法です。
Jekyll がサイトをビルドすると、Markdown の内容は最終的なページ用の HTML に変換されます。

Markdown を使って、[「このサイトについて」のページやその他の解説ページ]({{ '/ja/docs/pages/interpretive/' | relative_url }}) の内容を書くことができます。
Markdown は多くのブログサービスや静的サイトジェネレータ、GitHub の至る所で使われているため、この種の開発を進めていくうえで身につけておくと役立つスキルです。

参考資料やチュートリアルについては、[用語集の Markdown の項目]({{ '/ja/docs/glossary/#markdown' | relative_url }}) をご覧ください。

ほとんどのページでは、Markdown の本文が h2 の見出し（`##`）から始まることに注意してください。
この決まりに沿うことで、出力される HTML の標準的なレイアウトと整合します。
ページ内の主な見出しには h2（`##`）を使ってください。

".md" の代わりに ".html" でページのスタブを作成し、HTML を直接書くこともできます。
Markdown ではきれいに扱いにくい複雑なレイアウトにしたい場合（あるいは、山括弧がたくさん並ぶ HTML を書く方が好みの場合）に役立ちます。

## ナビゲーション

["config-nav.csv"]({{ '/ja/docs/customization/config-nav/' | relative_url }}) に記載しない限り、ページはナビゲーションバーに表示されない点に注意してください。

すべてのページスタブをナビゲーションに載せる必要はありません（特に使っていないページであればなおさらです）。
ページのスタブが存在すれば、ナビゲーションに載っているかどうかに関係なく、Jekyll はそのページを生成します。
メインのナビゲーションに載っていないページであっても、他の本文ページからリンクを張ることができます。
