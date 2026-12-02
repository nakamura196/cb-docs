---
title: コレクションの設定
parent: サイトの設定
nav_order: 3
---

# コレクションの設定

"_config.yml" のこのセクションでは、資料を読み込めるように、メタデータを CollectionBuilder サイトと結びつけます。
この値に指定したメタデータをもとに、閲覧機能や資料のページの生成が行われます——ここが CollectionBuilder プロジェクトのまさに中核です！

## コレクションのメタデータ

このオプションは、GH と Sheets で設定が異なる重要な箇所です（実際にはここだけです！）。
GH と CSV では `metadata` オプションが**必須**です（Sheets では使用しません）。
Sheets では代わりに `metadata-csv` オプションを**使用します**（GH や CSV では使用しません）。
Sheets ではメタデータの扱い方が独自であるため、これらのオプションを分けています。
{:.alert .alert-blue}

### metadata:

- *GH と CSV のみ*
- メタデータの CSV ファイル（"_data/" フォルダ内）の、**拡張子を除いた**ファイル名。
- この値に指定したメタデータをもとに、閲覧機能や資料のページの生成が行われます——ここが CollectionBuilder プロジェクトのまさに中核です！
```yaml
metadata: boxing
```

*繰り返しますが、metadata の値には拡張子 ".csv" を**付けない**点に注意してください。これはよくある間違いなので気をつけましょう！*
2 番目によくある間違いは、CSV ファイルと綴りや大文字・小文字が**完全に**一致していないことです——ファイル名をよく確認してください！

### metadata-csv:

- *Sheets のみ！* この値は通常使用しますが、必須ではありません——詳しくは[開発モード]({{ '/ja/docs/config/additional/#development-mode-sheets-only' | relative_url }})を参照してください。
- メタデータの CSV ファイルの完全な URL、またはプロジェクトのリポジトリ内にある CSV ファイルの相対パスとファイル名
- プロジェクト内に含まれる CSV を使う場合は、スラッシュ `/` で始まる相対パスを指定します。
```yaml
metadata-csv: /assets/demo-metadata.csv
```
- 公開した Google Sheets を使う場合は、発行された完全な URL を指定します。
```yaml
metadata-csv: "https://docs.google.com/spreadsheets/d/e/2PACX-1vSn7AA-cbsXT3_nNUGftc1ab-CKXOJHMQCIENeR9NHElbyI9_qA99o0-HNZdG04v-M2_N21bUe_krQQ/pub?output=csv"
```
- 別の GitHub リポジトリにある CSV を使う場合は、raw リンクを指定します。
```yaml
metadata-csv: "https://raw.githubusercontent.com/CollectionBuilder/collectionbuilder-sample-data/main/psychiana_cbdemo_gh.csv"
```

------

## ページ生成の設定（CSV のみ・任意！）

CollectionBuilder-CSV は、カスタムの Jekyll プラグインを使って、メタデータの CSV に含まれる各資料（行）ごとに個別の HTML ページを生成します。
既定では、"CollectionBuilder Page Generator" プラグインに追加の設定は不要で、`metadata` に設定された値を自動的に使ってページを生成します。

*高度な利用方法に限りますが*、CB の既定の動作を調整したり、複数のデータファイルからページを生成したりしたい場合もあるでしょう。
ページ生成をカスタマイズするには、`page_gen` キーの下の値を設定します。

詳しくは、お使いのプロジェクトのテンプレート内にある "docs/plugins.md" を参照してください。
