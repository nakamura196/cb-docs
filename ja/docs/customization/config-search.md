---
title: 検索
parent: ページの設定
nav_order: 5
---

# 検索の設定 (config-search.csv)

"_data/config-search.csv" を使うと、GH や CSV の利用者は、[Lunr.js](https://lunrjs.com/) を使ったコレクションのオブジェクト（資料のファイル）検索で、どのメタデータの項目をインデックス対象にするか選べます。
ここで設定した値によって、サイトの利用者がヘッダー右側の検索ボックスから語句を検索したときに表示される結果が決まります。
この CSV の 3 つの列で検索を設定できます。

各列の説明は以下のとおりで、参考として [例](#example) も用意しています。

### field:
- 検索のインデックス対象にするメタデータの項目を指定します。
    - *例:* `title`、`date`、`description` など

### index:
- その項目を検索対象にするかどうかを指定します。
    - *選択肢:* `true`、`false`

### display:
- そのメタデータの項目の値を検索結果に表示するかどうかを指定します。
    - *選択肢:* `true`、`false`

------

## 例
{: id="example" }

```
field,index,display
title,true,true
date,true,true
creator,true,false
description,true,true
subject,true,true
location,true,false
```
