---
title: 複合オブジェクト
parent: テーマの設定
nav_order: 11
---

# 複合オブジェクト

<div class="alert alert-yellow" markdown="1"> 
コレクションに複合オブジェクトが含まれない場合は、**このセクションを無視してください。**
</div>

"_data/theme.yml" のこのセクションでは、サイトの可視化ページやデータページにおける複合オブジェクトの子オブジェクト（資料のファイル）の表示を設定します。
以下のルールに従うことで、対応する適切なメタデータ（地図用の緯度・経度、年表用の日付）を持つ子オブジェクトを可視化に追加したり、可視化から除外したりできます。

「複合オブジェクト」とは、コレクションのサイト上で 1 つのまとまった資料として扱い、1 つの資料のページに表示することを意図した、一連のデジタルファイルからなる資料を指します。
なお、このセクションで設定できるのはコレクションに追加済みの複合オブジェクトのみです。サイトに複合オブジェクトを追加したい場合は、ドキュメントの[複合オブジェクトのセクション]({{ '/ja/docs/metadata/compound-objects/' | relative_url }})を参照してください。

### map-child-objects:

- `true` に設定されており、子資料のメタデータに緯度と経度の値がある場合、子オブジェクトが地図に表示されます
    - 選択肢: `true`、`false`
```yaml
map-child-objects: true
```

### timeline-child-objects:

- `true` に設定されており、子オブジェクトのメタデータに日付の値がある場合、子オブジェクトが年表ページにサムネイルとして表示されます
    - 選択肢: `true`、`false`
```yaml
timeline-child-objects: true
```

### data-child-objects:
- `true` に設定されている場合、子オブジェクトがデータページの表にリンク付きで表示されます
    - 選択肢: `true`、`false`
```yaml
data-child-objects: false
```

### carousel-child-objects:
- `true` に設定されている場合、子オブジェクトがトップページのカルーセルに表示されます
    - 選択肢: `true`、`false`
```yaml
carousel-child-objects: false
```

### browse-child-objects:
- `true` に設定されている場合、子オブジェクトが一覧ページに表示され、子オブジェクトのメタデータが主題ページや場所ページなどのクラウドページや、トップページの注目の用語ボックスにも反映されます
    - 選択肢: `true`、`false`
```yaml
browse-child-objects: false
```

### search-child-objects:
- `true` に設定されている場合、子オブジェクトが親オブジェクトとともに検索ページに表示されます
    - 選択肢: `true`、`false`
```yaml
browse-child-objects: false
```
