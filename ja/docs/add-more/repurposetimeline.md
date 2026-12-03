---
title: 年表を別のデータに活用する
parent: カスタマイズ
nav_order: 8
---

# 年表の可視化で別のデータを表示する

場合によっては、年表の可視化に自然になじむ別のデータがあるかもしれません（たとえば、私たちはかつて[水深（depth）](https://www.lib.uidaho.edu/digital/watkins/depth.html)の可視化に使ったことがあります）。

年表に表示する情報の種類を変えるには、"_layouts" フォルダ内にある "timeline.html" ファイルの Liquid コード内の変数を変更する必要があります。

### 年表を生成する項目を変更する
{: id="change-the-field-generating-the-timeline" }

{:.alert .alert-yellow .mt-4}
**注:** この可視化にはどの項目でも選んで追加できますが、項目のデータ型が数値（"integer"）ではなくテキスト（"text"）の場合は、まずこのセクションの手順を終えてから、[以下の手順](#change-timeline-visualization-to-include-text-values-rather-than-integers)に進んでテキスト項目を取り込む必要があります。

1. "_layouts" ディレクトリに移動し、"timeline.html" ファイルを開きます。
2. "timeline.html" ファイルの 2 行目のコードで、"map" の値を "date" から表示したい別のメタデータの項目に変更します。
3. 変更する行は次のようになっています。

{% raw %}`{%- assign raw-dates = site.data[site.metadata] | map: 'date' | compact | uniq -%}`{% endraw %}

`depth` 項目を割り当てるように変更すると、次のようになります。

{% raw %}`{%- assign raw-dates = site.data[site.metadata] | map: 'depth' | compact | uniq -%}`{% endraw %}

{:.alert}
以下の手順では例として `depth` を使います。
参考例として、水深の[可視化](https://www.lib.uidaho.edu/digital/watkins/depth.html)や、その作成に使った改訂版 "timeline.html" [レイアウト](https://github.com/uidaholib/collectionbuilder-cdm-template/blob/watkins/_layouts/timeline.html)のコードも確認できます。

### 新しい項目を出力に結び付ける

新しい項目（この例では `depth`）で可視化を生成できるようにするには、もう 1 か所変更する必要があります。

- そのために、"timeline.html" ファイル内で Liquid フィルタ "where_exp" を検索します。Visual Studio Code で `Ctrl + F` (PC) または `Command + F` (Mac) を押して、検索と置換のテキストボックスを開きます。探している行は次のようになっています。

{% raw %}`{%- assign inYear = items | where_exp: 'item', 'item.date contains year' -%}`{% endraw %}

- "where_exp" が見つかったら、"where_exp" の後ろの部分を書き換え、"item.date contains year" を "item.depth contains year" にします。結果は次のようになります。

{% raw %}`{%- assign inYear = items | where_exp: 'item', 'item.depth contains year' -%}`{% endraw %}

*注: ここではコード全体を編集してどこかで不具合を起こすリスクを避けるため、`year` 変数はそのままにしています。ただし、コードを読みやすく保ちたい場合は、ページ内のすべての `year` 変数を `depth` に書き換えても構いません。*

### ページタイトルとナビゲーションを変更して年表機能の名前を変える

これで `date` ではなく別の項目（この例では `depth`）を扱うようになったので、年表ページの名前やリンクの張り方も変更しておくとよいでしょう。

1. "_data/config-nav.csv" を編集し、`Timeline,/timeline.html` の行を削除して `Depth,/depth.html`（または新しいページに合う内容）に置き換えます。
2. 次に "pages" ディレクトリに移動し、Markdown ファイルの "timeline.md" を開きます。
3. ファイル先頭の YAML フロントマターを見つけます（フロントマターとは、2 本のハイフン行（`---`）に挟まれた `key: value` の組のことです）。
4. フロントマターの値を次のように編集します（`depth` の部分は、実際に使用する項目名に置き換えてください）。

```yaml
---
title: Depth
layout: timeline
permalink: /depth.html
# a timeline visualization will be added below the content in this file
---

## Collection Depth
```

### 年表の可視化で数値ではなくテキストの値を扱うように変更する
{: id="change-timeline-visualization-to-include-text-values-rather-than-integers" }

データ型が数値（"integer"）ではなくテキスト（"text"）のメタデータの項目も可視化できます。
まず[上記の手順](#change-the-field-generating-the-timeline)に従って `date` を選んだ項目に置き換えてから、以下の手順に進みます。

- "timeline.html" ファイル内で次のコードの行を見つけます。

{% raw %} `{%- assign uniqueYears = clean-years | remove: " " | split: ";" | uniq | sort -%}` {% endraw %}

- このコードから `| remove: " "` の部分を削除し、次の行のようになるようにします。

{% raw %}`{%- assign uniqueYears = clean-years | split: ";" | uniq | sort -%}`{% endraw %}

これで、年表の可視化は選んだ項目のテキストの値に基づいて表示されるようになります。

### 年表のボタン表示を変更する

ここまでの手順を終えても、新しい年表ページには "Year"（年）と書かれた青いボタンが残っています。

これを更新するには、"_layouts" フォルダ内の "timeline.html" ファイルを開き、ボタンの値を "Year" から独自の項目名に変更します（コードの 22 行目を参照してください）。

{% include feature/image.html img="change-button-value.gif" alt="Visual Studio Code で timeline.html ファイルのボタンの値を year から depth に変更している画面" border=true width="80%" %}
