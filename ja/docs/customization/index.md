---
title: ページの設定
has_children: true
nav_order: 8
---

# ページの設定とカスタマイズ

CollectionBuilder のさまざまなナビゲーション機能や可視化ページは、"config" CSV ファイルで設定します。
プロジェクトの "_data" ディレクトリを開くと、名前の先頭に "config-" が付いた一連の CSV ファイルがあります。

これらの設定は、["theme.yml" ファイル]({{ '/ja/docs/theme/' | relative_url }})で指定するページの設定項目よりも細かな内容になる傾向があります。

これらの CSV ファイルは比較的小さく単純なため、テキストエディタで直接編集することをおすすめしますが、Google Sheets や LibreOffice を使うこともできます。
VS Code をお使いの場合は、[Rainbow CSV](https://marketplace.visualstudio.com/items?itemName=mechatroner.rainbow-csv) プラグインを追加すると、プレーンテキスト形式の CSV を読みやすくなります。
