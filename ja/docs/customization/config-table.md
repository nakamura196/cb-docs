---
title: 表
parent: ページの設定
nav_order: 6
---

# 表の設定 (config-table.csv)

CollectionBuilder は [DataTables](https://datatables.net/) を使って、検索・並べ替えができ、全体または絞り込んだ状態でダウンロードできる表を生成します。
この表はコレクションのデータページに表示され、"_data/config-table.csv" を使って表に含めるデータを追加・削除したり、表示名を調整したりできます。

表が混み合ってしまうため、ここで指定する項目は 5〜6 個以下にすることをおすすめします。

各列の説明は以下のとおりで、参考として[例](#example)も載せています。

### field:
- 表に含めるメタデータの項目を指定します。

### display_name:
- その項目に表示するラベルを指定します。

------

### 例
{: id="example" }

```
field,display_name
title,Title
date,Date
creator,Photographer
subject,Subjects
```
