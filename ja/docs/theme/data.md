---
title: データ
parent: テーマの設定
nav_order: 10
---

# データ

データのセクションでは、メタデータを CollectionBuilder が作成できるさまざまな派生データと結びつけます。
これは強力な機能で、利用者がコレクションサイトからダウンロードしたり、作成者自身がコレクションデータの傾向を見つけるために使ったりできる、機械可読な派生メタデータを生成します。
たとえば、私たちはコレクションのワードクラウドでどの項目を可視化するかを決めるときに、"facets.json" ファイルをよく使います。

### metadata-export-fields:
- データダウンロードで書き出せるメタデータの項目の一覧です。
	- すべての項目を含めたい場合は、コレクションの CSV の 1 行目をそのまま貼り付けます。
	- この変数は、トップページやデータページの 'Download Data'（データをダウンロード）オプションからダウンロードできるメタデータを決めます。
	- 形式: 引用符で囲んだカンマ区切りの一覧
```yaml
metadata-export-fields: "title,description,subject,date,date is approximate,source,latitude,longitude,subject (lcsh),format-original,donor,identifier,format,language,type,rights,rightsstatement"
```

{:.alert .alert-green}
**ヒント:** **metadata-export-fields** の設定では、コレクションのメタデータ CSV の 1 行目（つまりメタデータの項目名）をコピーしてこの変数に貼り付けます。

### metadata-facets-fields:
- 指定した項目について、ファセット一覧のダウンロードオプションを生成します。
	- 形式: 引用符で囲んだカンマ区切りの一覧
```yaml
metadata-facets-fields: "subject,locations,format"
```

{:.alert .alert-green}
**ヒント:** 私たちはサイトを設計するとき、"facets.json" ファイルをとてもよく活用しています。ここにさまざまな項目を追加しておくと、特定のカテゴリで使われているメタデータの用語とその件数の概要をすばやく生成できます。これにより、[主題ページ]({{ '/ja/docs/theme/subjects/' | relative_url }})のセクションで説明している "subject-fields" オプションに、さらに項目を追加することになる場合がよくあります。
