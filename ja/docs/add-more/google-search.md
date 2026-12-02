---
title: Google 検索
parent: カスタマイズ
nav_order: 7
---

# Google カスタム検索ページを追加する

サイトを公開してからしばらく経つと、[Google Programmable Search Engine](https://programmablesearchengine.google.com/about/)（以前は Custom Search Engine / CSE と呼ばれていました）を使って、コンテンツを質の高い検索機能で探せるようになります。
Programmable Search は、コレクションサイトのページに直接埋め込むことができます。

## カスタム検索を設定する

まず、カスタム検索を設定します。

- <https://programmablesearchengine.google.com/> に Gmail アカウントでログインします。
- メインの "Programmable Search"（プログラム可能な検索）ページには、すでに設定済みのカスタム検索が表示されます。新しく作成するには、"Add"（追加）ボタンをクリックします。
- カスタム検索にわかりやすい名前を付けます。
- "Search specific sites"（特定のサイトを検索）欄に、コレクションサイトの完全な URL の末尾にワイルドカード（`*`）を付けて貼り付けます。たとえば、`username.github.io/repository/*` のように入力します。
- "Create"（作成）をクリックします。
- "Customize"（カスタマイズ）をクリックします（または、メインページから検索エンジンの名前をクリックします）。
- 左側のメニューにある "Look and Feel"（デザイン）をクリックします。
- "Layout"（レイアウト）タブで、"Full width"（全幅）を選びます。
- "Themes"（テーマ）タブで、"Minimalist"（ミニマリスト）を選び、"Save"（保存）をクリックします。
- "Get Code"（コードを取得）をクリックし、表示された埋め込みコードをコピーします。

埋め込みコードは次のようになります。

```
<script async src="https://cse.google.com/cse.js?cx=a7dexampledf5">
</script>
<div class="gcse-search"></div>
```

上記の "Look and Feel" の設定にしておくと、埋め込みコードが検索ページに自然になじみますが、他のオプションも自由に試してみてください。
詳しくは、[Programmable Search のドキュメント](https://developers.google.com/custom-search)をご確認ください。

## Google 検索ページを作成する

次に、利用者が検索できるように、埋め込みコードを追加するページを用意します。
方法は 2 つあり、新しいページを作成するか、既存の Lunr の検索ページを置き換えます。

### 新しい検索ページを作成する

通常どおり、サイトに[新しいページを追加]({{ '/cb-docs/docs/pages/add_page/' | relative_url }})します。
一般的には、"google.md" というファイル名にして、次のような内容にします。

```
---
title: Google Search
layout: page
permalink: /search/google.html
---

## Google Site Search

<script async src="https://cse.google.com/cse.js?cx=a7dexampledf5">
</script>
<div class="gcse-search"></div>

```

Programmable Search で取得した埋め込みコードが、ファイル内に貼り付けられている点に注目してください。
この新しいページへのリンクを追加するのを忘れないようにしてください。

### 既存の検索ページを置き換える

標準の Lunr の検索ページを置き換えると、サイトのナビゲーションバーにある検索ボックスと直接連携する Google 検索を利用できるようになります。

"pages/search.md" ファイルを開きます。
レイアウトの値を `search` から `page` に変更します。
ページの見出しの下に、埋め込みコードを貼り付けます。

たとえば、編集後の "search.md" は次のようになります。

```
---
title: Site Search
layout: page
permalink: /search/
---

## Google Search

<script async src="https://cse.google.com/cse.js?cx=a7dexampledf5">
</script>
<div class="gcse-search"></div>
```

必要に応じて、「ご注意：カスタム検索は Google が提供する無料サービスです。検索結果は外部のインデックス作成に依存しており、広告が表示される場合があります。」といった注意書きを利用者向けに追加してもよいでしょう。

{:.alert .alert-yellow}
Google は、サイトに追加できる高機能で（ほぼ）無料のサービスを提供しています。
Google のプラットフォームサービスを利用するのは非常に人気のある選択肢で、定番とも言えます。
ただし、利用者のプライバシーが外部にさらされることやトラッキングに関する懸念があるため、ご自身の状況で本当に必要かどうか、他の選択肢がないかを慎重に検討してください。
