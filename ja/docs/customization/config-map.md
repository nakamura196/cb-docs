---
title: 地図
parent: ページの設定
nav_order: 4
---

# 地図ページの設定 (config-map.csv)

"_data/config-map.csv" は、地図上のポップアップにどの情報を表示するかを決めます。
地図の設定オプションの詳細は、[テーマの設定 - 地図]({{ '/ja/docs/theme/map/' | relative_url }})のページをご覧ください。

各列の説明は以下のとおりで、参考として[例](#example)も載せています。

### field:
- ポップアップに含めるメタデータの項目を指定します。

### display_name:
- その項目に表示するラベルを指定します。

### search:
- その項目を検索対象にするかどうかを指定します。
    - *オプション*: `true` または空欄のまま

------

## 例
{: id="example" }

```
field,display_name,search
date,Date,true
creator,Creator,true
location,Location,true
```
