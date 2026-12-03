---
title: 新しいクラウドページ
parent: カスタマイズ
nav_order: 2
---

# クラウドの可視化を作成する

## 組み込みのクラウド

使いやすさのため、既定の CollectionBuilder テーマには、"subjects" と "locations" という 2 つのクラウド可視化があらかじめ設定されています。
これらは、["_data/theme.yml"]({{ '/ja/docs/theme/' | relative_url }}) ファイルの変数を使って簡単に編集・制御でき、任意の項目からクラウドを生成できます（*必ずしも "subject" や "location" の項目である必要はありません*）。
"pages/subjects.md" と "pages/locations.md" のファイルは、これらのテーマの値を読み込んで既定のクラウドページを作成し、さらに "assets/data/" フォルダ内に対応するデータ出力も作成します。
"Subject" と "Location" から変更する場合は、新しく取り上げる項目に合わせて Markdown スタブのタイトルも忘れずに編集してください。

一般的には、新しくページを作る前に、まずこれらの組み込みのクラウドページをコレクションのニーズに合わせてカスタマイズするのが最も簡単です。
ただし、以下の手順に従えば、新しいカスタムクラウドページをすばやく作成したり、コンテンツページに用語クラウドを機能部品（feature include）として追加したりすることもできます。

## クラウドレイアウトとフロントマターを使って新しいクラウドページを作成する
{: id="create-a-new-cloud-page-using-cloud-layout-and-front-matter" }

カスタムクラウドページは、クラウドのレイアウトとページのフロントマターを使って簡単に作成できます。

{:.alert .alert-yellow}
**重要な注意:** 新しいクラウドページを作成したら、上部のナビゲーションメニューからアクセスできるように、この新しいページを config-nav.csv ファイルに追加する必要があります。詳しくは、[新しいページを追加するドキュメント](/ja/docs/pages/add_page/#add-a-new-page-to-the-nav)をご覧ください。

新しいクラウドページを作成するには、次の手順に従ってください。

1. まず、"pages" ディレクトリに移動し、新しい Markdown ファイルを作成します（たとえば、Authors のクラウドページを作る場合は、"authors.md" という名前のファイルを作成します）。
2. 新しい Markdown ファイルを編集し、ファイルの先頭に次の内容を追加します。

```yaml
---
title: Authors
layout: cloud
permalink: /authors.html
cloud-fields: creator
cloud-min: 
cloud-stopwords:
---

## Browse Authors

Example custom cloud page.
```
3. 新しいページの名前に合わせて、"title" と "permalink" をご自身の値に置き換えます。
4. "layout" の値は `cloud` のままにしておきます（クラウドページを生成するためにこの値が必要です）。
5. 残りの 3 つの変数には、次のパラメータに従って値を入力します。
    - `cloud-fields:`（必須）クラウドに表示するメタデータの項目、または `;` で区切った複数のメタデータの項目。
    - `cloud-min:`（任意）`2` のような整数値。
    - `cloud-stopwords:`（任意）表示から除外する値、または `;` で区切った複数の値。

クラウドの追加オプション（シャッフル、背景、ボタンの色）も調整できます。すべてのオプションについては、クラウドの機能部品 "_includes/feature/cloud.html" のコメントに記載されている説明を確認してください。

## クラウドの機能部品

解説的な「このサイトについて」のページなど、既存のページにクラウドの可視化を追加したい場合もあります。
ページの本文中で "feature/cloud.html" の include を使えば、どのページにもクラウドを追加できます。

用語クラウドを表示したい場所に、次のように単独の行として include を追加します。

`{% raw %}{% include feature/cloud.html fields="subject;creator" min=2 %}{% endraw %}`

"fields" オプションは必須で、クラウドに表示したい 1 つ以上のメタデータの項目を指定します。
すべてのオプションについては、プロジェクト内の include ファイル "_includes/feature/cloud.html" の先頭にあるコメントを確認してください。
