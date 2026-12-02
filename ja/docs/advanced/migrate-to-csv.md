---
title: CB-GH から CB-CSV への移行
parent: 応用
nav_order: 5
---

# CollectionBuilder-GH プロジェクトを CollectionBuilder-CSV に移行する

CB-GH や CB-Sheets を使って試作のコレクションを作ったあと、より高機能な CB-CSV のテンプレートで開発を続けたくなることがあります。
メタデータを更新し、オブジェクト（資料のファイル）を新しい CB-CSV プロジェクトにコピーすれば、簡単に移行できます（ほとんどの場合、既存のリポジトリのテンプレートを更新するよりずっと簡単です！）。

まず、[CB-CSV テンプレート](https://github.com/CollectionBuilder/collectionbuilder-csv)から新しいプロジェクトのリポジトリを作成します。

## オブジェクトをコピーする

CB-GH プロジェクトの "objects" フォルダにあるファイルをコピーします。
新しい CB-CSV プロジェクトの "objects" フォルダに貼り付けます。

ターミナルを開き、`rake generate_derivatives` を実行します（詳しくは[オブジェクトの派生画像](/ja/docs/objects/derivatives/)を参照してください）。

".gitignore" の中で `objects/` をコメントアウトします。

オブジェクトをリポジトリにコミットします。

## メタデータを更新する

既存の CB-GH のメタデータを Sheets または OpenRefine で開きます。
[CB-CSV の技術的なメタデータの項目](/ja/docs/metadata/csv_metadata/#strongly-suggested-fields)を追加する必要があり、既存の列を数式で変換して作成できます（[オブジェクトの置き場所の項目を生成するレシピ](/ja/docs/metadata/object-paths/)を参照してください）。

- "display_template": CB-GH の "format" 項目をもとに、新しい列 "display_template" を作成します。すべての "image/jpeg" を `image` に、"application/pdf" を `pdf` に編集します。
- "object_location": CB-GH の "filename" 項目をもとに、新しい列 "object_location" を作成します。
    - ローカルのファイル名を持つ資料では、ファイル名の値の前に `/objects/` を付けます。
    - 完全な URL を持つ資料では、そのままにします。
    - "youtubeid" または "vimeoid" を持つ資料では、その ID を使って "object_location" に完全な YouTube リンクを作成します。
- "filename" をもとに "image_small" と "image_thumb" を設定します。

## 設定を移行する

CB-GH プロジェクトの各種設定ファイルと、新しい CB-CSV プロジェクトの初期設定ファイルを注意深く見比べます。
CB-CSV には CB-GH 版よりやや多くの選択肢があるため、ファイルをそのままコピーすることはできません。
対応する項目について、CB-GH プロジェクトの設定値を CB-CSV に移します。
次のファイルを確認してください:

- "_config.yml"
- "_data/theme.yml"
- "_data/" 内の設定ファイル: "config-browse.csv"、"config-map.csv"、"config-metadata.csv"、"config-nav.csv"、"config-search.csv"、"config-table.csv"、"config-theme-colors.csv"
- "_sass/_custom.scss"

## コンテンツページとカスタマイズを移行する

直接カスタマイズしたり、コンテンツを追加したりしたページを注意深く確認してください。
最も一般的な対象は次のとおりです:

- "pages/about.md"
- "_layouts/home-infographic.html"

## GitHub Actions で公開（デプロイ）するための設定

[GitHub Actions を使って公開するためのドキュメント](/ja/docs/deploy/actions/)を参照してください。
