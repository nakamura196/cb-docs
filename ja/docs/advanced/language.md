---
title: サイトのデフォルト言語を変更する
parent: 応用
nav_order: 6
---

# サイトのデフォルト言語をカスタマイズする

*複数言語の翻訳が組み込まれ、さらに翻訳を追加する方法を備えた試作テンプレートについては、[cb-translate](https://github.com/CollectionBuilder/cb-translate) をご確認ください。*
*以下の手順は、標準のテンプレートを手動で翻訳する方法を説明したものです。*

サイトのボタンの文字やその他のデフォルトの文言は編集できますが、そのためにはコードの中を少し探す必要があります。
以下のセクションでは、**CollectionBuilder-GH テンプレート**を対象に、この文言をどこで変更できるかをページごとに示しています。
GH ではなく CollectionBuilder-CSV を使っている場合は、これらの内容の一部が別のファイルにあることがあります。
目的の箇所が見つかりにくいときは、テキストエディタやブラウザの検索・置換機能を使うのがいちばんの手がかりになります。

## トップページ
トップページのボタンやタイトルを編集するには、CollectionBuilder リポジトリの _includes/index フォルダを開きます。
そこには複数の html ファイルがあり、それぞれがトップページの各カードに対応しています。
たとえば、"description.html" はトップページの説明（Description）カードに対応しています。
そのファイルを開くと、`<h5 class="card-title">Description</h5>` という 1 行のコードが見つかります。
"Description" という文字を、お好みの言葉に書き換えられます。
Description カード内のボタンのタイトルを変更するには、description.html ファイルのもう少し下を見て、次のコードを探します。`<a class="btn btn-outline-primary" href="{{ '/about.html' | relative_url }}" >Learn More &raquo;</a>`
"Learn More" の文字をお好みの言葉やフレーズに書き換えると、Description カード内の青い枠線のボタンにその文字が表示されるようになります。
トップページのほかのボタンやタイトルもすべて同じ方法で、_includes/index フォルダにある残りの html ファイルを順に編集して変更できます。

## ナビゲーションメニュー
ナビゲーションバーに表示される文字を変更するには、_data フォルダにある config-nav.csv ファイルを編集します。
display_name 列の文字をお好みの言葉に書き換えるだけです。

## 一覧ページ
一覧ページのフィルタ欄のそばにあるボタンを編集するには、_layouts フォルダの browse.html ファイルを探します。
このファイル内で "Filter…"、"Search"、"Reset"、"Sort by"、"Random" の文字を見つけて書き換えられます。
見つかりにくい場合は、キーボードショートカットの ctrl + F を使ってファイル内を検索してみてください。

ページ上部にある Browse Items の文字を変更するには、pages フォルダを開き、browse.md ファイルを探します。
このファイルの中に「## Browse Items」という行があります。
"Browse Items" の文字をお好みの言葉に書き換えてください。

一覧ページのフィルタ欄の下に表示される "5 of 5 items" の行を編集するには、JavaScript のコードを変更する必要があります。
こちらは少し複雑です。
_includes/js/browse-js.html ファイルを探します。
次に、以下のコードを探します。

```
// add number 
$("#numberOf").html(filteredItems.length + " of {{ items | size }} items");
```

"of" と "items" を新しい言葉に書き換えます。

この browse-js.html ファイルでは、"View Full Record" ボタンの文字も変更できます。
以下のコードを探します。

```
// view button
card += '<hr><a href="' + itemHref + '" class="btn btn-sm btn-light" title="link to ' + obj.title + '">View Full Record</a>';
```

"View Full Record" をお好みの言葉に書き換えます。

一覧ページのカードに表示される項目は、_data/config-browse.csv で編集できます。
display_name 列の文字をお好みの言葉に差し替えるだけです。

## 主題、場所、年表、データ、検索ページ
主題ページ、場所ページ、年表ページ、データページ、検索ページの上部に表示される文字を編集するには、pages フォルダにあるそれぞれのファイル（例: subjects.md、search.md など）を探し、browse.md ファイルのときと同じように "##" の後ろにある文字を編集します。

## 地図ページ
地図のポップアップにある "View Item" ボタンを編集するには、_includes/js フォルダの map-js.html ファイルを探します。
以下のコードを探します。

```
/* add object link button to popup */
popupTemplate += '</p><div class="text-center"><a class="btn btn-light" href="' + itemHref + '" >View Item</a></div>';
```

"View Item" の文字を変更します。
ポップアップに表示される項目名は、_data フォルダの config-map.csv で変更できます。

## データページ
データページの表に表示される項目名は、_data フォルダの config-table.csv ファイルを使って変更できます。
このページの右上にある Download Data ボタンの文字を変更するには、_includes/data-download-modal.html を開きます。
以下のコードを探します。

`<button type="button" class="btn btn-info btn-lg float-md-right" data-toggle="modal" data-target="#dataModal">Download Data</button>`

"Download Data" の文字を編集します。
Download Data ボタンをクリックすると、コレクションのデータをさまざまな形式でダウンロードするための説明とボタンが入ったモーダルが表示されます。
ここに表示される文章は、data-download-modal.html ファイルのさらに下の部分で編集できます。
モーダルの各セクションは、次のような個別の div に分かれています。

```
<div class="card my-3">
<div class="card-body">
    <h5 class="card-title">Complete Metadata</h5>
    <p class="card-text">All metadata fields for all collection items, available as a CSV spreadsheet (usable in Excel, Google Sheets, and similar programs) or JSON file (often used with web applications).</p>
    <a href="{{ '/assets/data/metadata.csv' | relative_url }}" class="btn btn-outline-dark" target="_blank">Metadata CSV</a>
    <a href="{{ '/assets/data/metadata.json' | relative_url }}" class="btn btn-outline-dark" target="_blank">Metadata JSON</a>
</div>
</div>
```

"card-title" の行と "card-text" の行の文章を変更します。
必要に応じて、ボタンのタイトル（上記の "Metadata CSV" や "Metadata JSON"）も変更できます。

データテーブルの上部にある "show entries" と "search" の文字については、DataTables という JQuery プラグインを使っており、あらかじめ組み込まれた文言になっているため、簡単に編集する方法はありません。

## 「このサイトについて」のページ
「このサイトについて」のページは、こちらのドキュメントに沿って作成・カスタマイズできます: <https://collectionbuilder.github.io/cb-docs/docs/pages/interpretive/>。
このページのナビゲーションメニューに表示される "Contents" という文字を変更するには、_includes/feature フォルダにある "nav-menu.html" ファイルを探します。
コードは次のようになっています。

```
<p class="h6 shadow-sm p-3 about-nav sticky-top bg-white" style="line-height: 1.5em;">
Contents: {% for section in sections %}<a class="mx-2" href="#{{ section | slugify }}">{{ section }}</a> | {% endfor %}<a class="mx-2" href="#technical">Tech</a>
</p>
```

"Contents" という文字を見つけて、お好みの言葉に変更します。
また、pages フォルダの about.md ファイルから以下の 1 行を削除すれば、このナビゲーションメニュー自体を完全に消すこともできます。

```
{% raw %}{% include feature/nav-menu.html sections="About the Collection;About the About Page" %}{% endraw %}
```

## 検索ページ
_layouts フォルダの search.html ファイルを探します。
Search Operators! ボタンの文字を変更するには、このファイル内で次のコードを探します。

`<button type="button" class="btn btn-primary float-right" data-toggle="modal" data-target="#operators">Search Operators!</button>`

Search Operators ボタンをクリックしたときに表示されるモーダル内の文章を変更するには、このファイルのもう少し下を見て、モーダルに表示される文章を見つけて書き換えます。
たとえば、次の箇所です。

`<h5 class="modal-title" id="modalLabel">Lunr Search Operators</h5>`

および、次の箇所です。

```
<li>Specific fields (e.g. title:foo, date:1911, subject:tree)</li>
<li>Wildcards (e.g. foo*, *oo)</li>
<li>Fuzzy match, helps with misspelling (e.g. foo~1)</li>
<li>Boost term (e.g. foo^10)</li>
```
