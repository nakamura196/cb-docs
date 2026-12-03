---
title: ナビゲーション
parent: ページの設定
nav_order: 1
---

# ナビゲーションバーの設定 (config-nav.csv)

"_data/config-nav.csv" の CSV は、コレクションサイトのナビゲーションバーとフッターのナビゲーションに、どのリンクをどの順番で表示するかを制御します。
この設定を使うと、サイト上で見つけやすくしたい内容を柔軟にカスタマイズできます。
以下で詳しく説明しますが、[例](#example)もご覧ください。

この CSV には、`display_name`、`stub`、`dropdown_parent` の 3 つの列があります。
CSV の各行は、次の規則に従ってナビゲーションバーの 1 つの要素（直接のリンクまたはドロップダウン内の項目）になります。

### display_name:

- ナビゲーションバーまたはドロップダウンに表示されるテキストです。

### link:

- 表示テキストのリンク先となる URL です。
- ほとんどの場合、`stub` の値は、"pages" フォルダにある各ページファイルのフロントマター内の `permalink` の値と一致します。この場合、`stub` はプロジェクト内の相対リンク（例: `/browse.html`）となり、先頭にスラッシュ `/` を付ける必要があります。
- 外部ページへリンクする場合は、`https://example.com/about.html` のように完全な URL を貼り付けます。
- ドロップダウンの親項目（クリックするとドロップダウンが開くナビゲーションのラベル）の場合は、`stub` を空欄にします。

### dropdown_parent:

- ドロップダウンの中にのみ表示したい項目については、親となるドロップダウンの `display_name` を記入します。
- ドロップダウンではない通常のナビゲーション項目の場合は、ここを空欄にします。
- ナビゲーションのドロップダウンを設定するときは、次のルールに従います。
    - `stub` に値があり、`dropdown_parent` が空欄の場合、通常のナビゲーション項目になります。
    - `stub` が空欄の場合、ドロップダウンメニューになります。
    - `dropdown_parent` に値がある場合、一致する親ドロップダウンの下にのみ表示されます。

<div class="alert alert-blue" markdown="1">

**重要な注意点:**

- config-nav に記載されていないページは、サイト上から直接見つけられなくなります。"pages" 内のファイルを削除するよりも、この方法がコレクションからページを外すいちばん手早いやり方です。
- 新しいページを作成したときも同様です。ナビゲーションへ追加するのを忘れないようにしてください。詳しくは[ページの追加]({{ '/ja/docs/pages/add_page/' | relative_url }})をご覧ください。
- データページ、トップページの "Collections as Data" ボックス、およびデータマークアップのスキーマに表示されるダウンロード用データは、"config-nav.csv" の `stub` 項目にどのページが含まれているかに基づいて決まります。`stub` に "subject"、"location"、"map"、"timeline" のいずれか（または複数）が含まれていると、対応するデータ形式がダウンロード用に表示され、マークアップにも含まれます。詳しくはリポジトリ内の "docs/data.md" をご覧ください。

</div>

------

## 例
{: id="example" }

```
display_name,stub,dropdown_parent
Home,/,
Browse,/browse.html,
Subjects,/subjects.html,
Map,/map.html,
Timeline,/timeline.html,
Data,/data/,
About,,
About the Collection,/about.html,About
CollectionBuilder,/tech.html,About
```

### 例の解説

上の例では、指定されたページへの 7 つのリンクが上部のナビゲーションバーに作成されます。同じナビゲーション項目がフッターにも自動で表示されます。

この例のナビゲーションバーのスクリーンショットは次のとおりです。

{% include feature/image.html img="example-nav-bar.png" alt="Home、Browse、Subjects、Map、Timeline、Data、および About the Collection と CollectionBuilder の 2 つのドロップダウン項目を持つ About を含むナビゲーションバーの例" border=true width="80%" %}

この例では場所ページが削除されているため、ナビゲーションバーに表示されないことに気づいたかもしれません。元に戻して追加したい場合は、`Subjects,/subjects.html,` の次の行に `Locations,/locations.html,` と書き足すだけです。

### ドロップダウンの仕組み

この CSV の最後の 2 行は、"About" ドロップダウンメニューの中に表示されます。
これを有効にするには、"About" の行の `stub` と `dropdown_parent` のセルをどちらも空欄にする必要があります。そうすることで、"About" がドロップダウンボタンになり、`dropdown_parent` に "About" が指定されたリンクがすべてそのドロップダウンメニューの中に格納されます。

そのため、上の例で About をクリックすると、"About the Collection" と "CollectionBuilder" が並んだドロップダウンメニューが開き、それぞれ対応するページへリンクされます。

{:.alert .alert-red}
**注意**: フッターのナビゲーションにはドロップダウンは表示されません。親項目だけが表示され、いちばん上の子項目へのリンクになります。
