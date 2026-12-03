---
title: TimelineJS
parent: カスタマイズ
nav_order: 3
---

# TimelineJS の機能を作る

Knight Lab の [TimelineJS](http://timeline.knightlab.com/) は、スプレッドシートのデータをもとにインタラクティブな年表を作成できる人気のオープンソースツールです。
CollectionBuilder は、コレクションのメタデータを使って TimelineJS 用の JSON を生成できるため、この機能をサイトに直接組み込んで簡単に追加できます。

{:.alert .alert-yellow}
初期設定の CollectionBuilder の TimelineJS 機能では、コレクション全体のメタデータをもとに年表が作成されますが、厳選した資料だけを表示するように編集することもできます。
以下では手順を 2 つのステップに分けて説明します。[ステップ 1](#step-1-including-timelinejs-on-a-page) ではサイトに TimelineJS を追加する方法を、[ステップ 2](#step-2-curating-your-timelinejs-feature) では追加後に TimelineJS の内容を編集する方法を紹介します。

## ステップ 1: ページに TimelineJS を組み込む
{: id="step-1-including-timelinejs-on-a-page" }

CollectionBuilder のサイトに TimelineJS 機能を組み込むには、基本的な方法が 3 つあります。以下のとおりです。

1. [トップページに TimelineJS 機能を挿入する](#inserting-timelinejs-into-the-home-page)
2. [現在の年表ページを TimelineJS のページに置き換える](#replacing-the-current-timeline-page)
3. [新しい TimelineJS のページを作成する](#creating-a-new-timeline-page--nav-dropdown)

以下では、それぞれの方法について詳しく説明します。

### トップページに TimelineJS を挿入する
{: id="inserting-timelinejs-into-the-home-page" }

1. "_layouts" ディレクトリにある "home-infographic.html" ファイルを開きます。
2. "home-infographic.html" ファイルの列幅や配置を編集するとよいでしょう（トップページのレイアウトを変更するには、[トップページ]({{ '/ja/docs/pages/home/' | relative_url }}) のドキュメントの手順を参照してください）。TimelineJS 機能は狭いセクションでもそれなりに動作しますが、幅の広い形式の方が最も見やすく表示されます（たとえば、カルーセルを TimelineJS に置き換えることを検討してみてください）。
3. "home-infographic.html" ファイルの中で、この機能を表示したいセクションに次のコードを追加します。
``` 
{% raw %}{% include feature/timelinejs.html %}{% endraw %}
```
4. ファイルを保存します。

### 現在の年表ページを置き換える
{: id="replacing-the-current-timeline-page" }

1. "pages" ディレクトリに移動し、"timeline.md" ファイルを開きます。
2. ファイル先頭にある YAML フロントマター（2 本のハイフン行（`---`）に挟まれた `key: value` の組）を探します。
3. "layout" の値を次のように編集します。
```yaml
layout: page-full-width
```
4. YAML フロントマターの下にある `## Collection Timeline` の行を探します。
5. `## Collection Timeline` を次の include コマンドに置き換えます。
``` 
{% raw %}{% include feature/timelinejs.html %}{% endraw %}
```
6. ファイルを保存します。

### 新しい年表ページとナビゲーションのドロップダウンを作成する
{: id="creating-a-new-timeline-page--nav-dropdown" }

1. "pages" ディレクトリに移動し、"timeline.md" ファイルを開きます。
2. "timeline.md" の内容をコピーします。
3. "pages" ディレクトリに "timelinejs.md" という新しい Markdown ファイルを作成します。
4. "timeline.md" からコピーした内容を "timelinejs.md" に貼り付けます。
5. ファイル先頭にある YAML フロントマター（2 本のハイフン行（`---`）に挟まれた `key: value` の組）を探します。
6. フロントマターを次のように編集します。
```yaml
title: TimelineJS
layout: page-full-width
permalink: /timelinejs.html
```
なお、`title` と `permalink` の値は必ずしも `TimelineJS` と `timelinejs.html` にする必要はなく、好きな名前を付けられます。
ただし、`Timeline` と `/timeline.html` 以外の値にしてください（これらはコレクションの標準の年表ページで使われているためです）。
作成した `title` と `permalink` は、以下に説明するとおり "_data/config-nav.csv" ファイルに必ず記載してください。

7. YAML フロントマターの下にある `## Collection Timeline` の行を探します。
8. `## Collection Timeline` を次の include コマンドに置き換えます。
``` 
{% raw %}{% include feature/timelinejs.html %}{% endraw %}
```
9. ファイルを保存します。
10. "_data" ディレクトリに移動し、"config-nav.csv" ファイルを開きます。
11. "config-nav.csv" ファイルを編集し、次の 3 行を含めるようにします。
```
Timelines,,
Full Timeline,/timeline.html,Timelines
TimelineJS,/timelinejs.html,Timelines
```
これにより、両方の年表ページ（CollectionBuilder の年表と TimelineJS）へリンクするドロップダウンメニューが作成されます。

## ステップ 2: TimelineJS 機能の内容を絞り込む
{: id="step-2-curating-your-timelinejs-feature" }

上記の方法により、初期設定ではコレクションのメタデータファイル全体を使う TimelineJS 機能がサイトに組み込まれました。
**しかし、そのままでは件数が多すぎて年表がうまく動作しない可能性が高いです。**
以下では、年表をさらにカスタマイズし、表示する内容を絞り込む方法を詳しく説明します。

**なお、以下の手順は、上記のステップ 1 の手順に沿って TimelineJS 機能をすでにサイトへ追加済みであることを前提としています。**

### 含める資料を制限する

1. "/assets/data/" ディレクトリに移動し、"timelinejs.json" ファイルを開きます。
2. フロントマターの下にあるコードの 1 行目を編集して、コレクションの範囲を絞り込みます。
    - 画像である資料だけを年表に含めるように制限する場合:
``` 
{% raw %}{%- assign items = site.data[site.metadata] | where_exp: 'item','item.format contains "image"' -%}{% endraw %}
```
    - 特定の年に該当する資料だけを年表に含めるように制限する場合:
```
{% raw %}{%- assign items = site.data[site.metadata] | where_exp: 'item','item.date contains "1935"' -%}{% endraw %}
``` 
3. 年表を絞り込む方法はほかにもあります。厳選したスプレッドシートを作成して制限する方法については、以下を参照してください。

### 新しいデータスプレッドシートを作成する（TimelineJS 用の見出し付き）

この方法では、新しく作成した項目（"headline"）に値が入っている資料だけを載せる新しい CSV を使って、厳選した年表を作成します。

1. Google Sheets などのスプレッドシートソフトを使い、現在のメタデータファイルのコピーを作成します。
2. "title" 列のすぐ前に "headline" という列を追加します。
3. 年表に含めたい資料に新しい見出しの値を入力します（または、現在のタイトルをそのまま新しいセルにコピー＆ペーストしても構いません）。
4. ファイルを CSV 形式で保存し、名前を "timelinejs.csv" に変更します。
5. この CSV を "_data" ディレクトリに追加します。
6. "/assets/data/" ディレクトリに移動し、"timelinejs.json" ファイルを開きます。
7. 1 行目を次のように編集します。
```
{% raw %}{%- assign items = site.data.timelinejs | where_exp: "item","item.headline" -%}{% endraw %}
```

これにより、"headline" が入力されている資料だけを含む年表が生成されます。
