---
title: トップページ
parent: ページの編集
nav_order: 3
---

# トップページの編集

コレクションを作り終えたあとで、トップページの内容を削除したり配置を変えたりしたくなることがあります。
このページの内容を編集するには、"_layouts/" ディレクトリに移動して "home-infographic.html" ファイルを開きます。

いくつかの選択肢があります。

- [トップページの機能を削除する](#delete-a-home-page-feature)
- [トップページの機能を移動する](#move-a-home-page-feature-around)
- [注目の用語カード](#featured-terms-cards)
- [列のサイズと数を調整する](#adjust-the-size-and-number-of-columns)

## トップページの概要

トップページは、3 つの [Bootstrap の列](https://getbootstrap.com/docs/5.1/layout/grid/) に配置された複数の include コマンドで構成されています。

Jekyll の [include コマンド](https://jekyllrb.com/docs/includes/) は、部品化された要素やコンテンツを 1 か所からサイトのページへ呼び出せる便利な機能です。

include コマンドの例は次のとおりです。
`{% raw %}{% include index/carousel.html title="Sample Items" %}{% endraw %}`

この例では、読み込まれるファイル ("carousel.html") は "_includes/index" ディレクトリの中にあります。

デフォルトの "home-infographic.html" レイアウトは次のようになっています。


```{% raw %}
<div class="col-md-8">

{% include index/description.html %}
{% include index/carousel.html title="Sample Items" %}

</div>
<div class="col-md-4">

{% include index/time.html %}

{% include index/featured-terms.html field="subject" title="Top Subjects" btn-color="info" %}

{% include index/featured-terms.html field="location" title="Locations" btn-color="outline-secondary" %}

{% include index/content.html %}

</div>
<div class="col-md-12">

{% include index/data-download.html %}

</div>
{% endraw %}
```

この構成により、いくつかの簡単なカスタマイズができます。

- include コマンドのオプションを変更する（"_includes/index" フォルダ内のファイルにあるコメントを確認してください）
- include コマンドを移動または削除する
- Bootstrap の列を調整する

よく使われる方法を以下で詳しく説明します。

### トップページの機能を削除する
{: id="delete-a-home-page-feature" }

たとえば、コレクションのメタデータに日付が含まれていないとします。
この場合、トップページから "Time Span"（期間）の機能ボックスを取り除くには、次の行を

```
{% raw %}{% include index/time.html %}{% endraw %}
```

"home-infographic.html" ファイルから削除します。

このファイルで行う編集で最も多いのは、行の削除です。
場所の include コマンドや、ほかの機能を削除したい場合もあるでしょう。

### トップページの機能を移動する
{: id="move-a-home-page-feature-around" }

たとえば、カルーセルを高くしてより目立たせるためのスペースを作りたいとします。
スペースを空けるには、次の行をコピーして貼り付け、

```
{% raw %}{% include index/description.html %}{% endraw %}
```

1 つ目の列から 2 つ目の列へ移す（そして 1 つ目の列から削除する）ことで、コレクションの説明をページの左上から右上へ移動できます。

そのあと、include コマンドに "height" オプションを追加してカルーセルの高さを調整できます。たとえば次のようになります。

```
{% raw %}{% include index/carousel.html title="Sample Items" height=500 %}{% endraw %}
```

### 注目の用語カード
{: id="featured-terms-cards" }

デフォルトの home-infographic レイアウトには 2 つの注目の用語カード（"Top Subjects" と "Locations"）が含まれており、関連する資料を探すための一覧ページへのリンク付きでメタデータの語句を表示して、利用者に主題の入り口を示すとともにコレクションの内容を要約します。

各カードは同じ include に異なるオプションを指定して生成されており、デフォルトではメタデータの項目 "subject" と "location" で動作するように設定されています。

```{% raw %}
{% include index/featured-terms.html field="subject" title="Top Subjects" btn-color="info" %}

{% include index/featured-terms.html field="location" title="Locations" btn-color="outline-secondary" %}{% endraw %}
```

オプションの変数を編集することでカードをカスタマイズできます（詳しくは "_includes/index/featured-terms.html" の先頭にあるコメントを参照してください）。

たとえば、コレクションに含まれる著者を強調したい場合、"subject" カードの代わりに著者を使うように差し替えることができます。
この場合、"field" と "title" のオプションを編集して新しいカードをカスタマイズします。

```{% raw %}
{% include index/featured-terms.html field="author" title="Authors" btn-color="info" %}{% endraw %}
```

デフォルトでは、メタデータの項目に含まれる上位 5 件の著者の値のみが表示されます。
さらに多く表示したい場合は、"max" オプションを追加して表示したい件数を指定します。

```{% raw %}
{% include index/featured-terms.html field="author" max=15 title="Authors" btn-color="info" %}{% endraw %}
```

別の例として、メタデータの項目から主な主題を自動生成するのではなく、最も重要な語句を厳選したリストを表示したい場合もあります。
この場合、"field" オプションを削除して "featured" オプションを追加し、値にリストを指定します（各語句はセミコロン `;` で区切ります）。
次のようになります。

```
{% raw %}{% include index/featured-terms.html featured="Example term;Another;Third term" title="Subjects" btn-color="info" %}{% endraw %}
```

### 列のサイズと数を調整する
{: id="adjust-the-size-and-number-of-columns" }

ここまでの編集ではコンテンツを移動したり削除したりしましたが、トップページの列のサイズやレイアウトも調整できます。
列は Bootstrap Grid に従っているため、レイアウトをさらに詳しくカスタマイズしたい場合は [Bootstrap ドキュメント](https://getbootstrap.com/docs/5.1/layout/grid/) を参照してください。

ここにはカスタマイズの可能性がたくさんあります。
CollectionBuilder は、コレクションのニーズに合わせて調整できる柔軟なテンプレートとして設計されています。
ご自身に最も合う形を見つけるために、いろいろ試してみることをおすすめします。

次の例では、上部に大きなカルーセルを 1 つ置き、その下に期間・主題・オブジェクト（資料のファイル）のデータの 3 つのセクションを並べ、最後の行に説明とデータダウンロードボタンを配置しています。

```{% raw %}
<div class="col-md-12">

{% include index/carousel.html height=600 %}

</div>
<div class="col-md-4">

{% include index/time.html %}

</div>
<div class="col-md-4">

{% include index/featured-terms.html field="subject" title="Top Subjects" btn-color="info" %}

</div>
<div class="col-md-4">

{% include index/content.html %}

</div>

<div class="col-md-6">

{% include index/description.html %}

</div>
<div class="col-md-6">

{% include index/data-download.html %}

</div>
{% endraw %}
```
