---
title: 機能部品のオプション
parent: ページの編集
nav_order: 5
---

# 機能部品（feature includes）

[「このサイトについて」やその他の解説ページ]({{ '/ja/docs/pages/interpretive/' | relative_url }})に*目を引く*視覚的な機能を追加するため、CollectionBuilder にはさまざまな機能部品が用意されています。
これらの [Liquid include](https://jekyllrb.com/docs/includes/) はいずれも、コレクションの資料や外部メディア、Bootstrap コンポーネントを Markdown の本文へ手軽に追加する方法を提供します。

実際に動いている様子は、デモのコレクションの[「このサイトについて」のページ](https://collectionbuilder.github.io/collectionbuilder-gh/about.html)で確認できます。

{:.alert .alert-green}
**コード例を見てみたいですか？** CollectionBuilder-gh のデモサイトにある [Feature Includes Bonanza ページ](https://collectionbuilder.github.io/collectionbuilder-gh/feature_options.html)をご覧ください。このページの例は、どの CollectionBuilder テンプレートでも動作します。

すべての機能部品は、プロジェクトのリポジトリ内の "_includes/feature/" フォルダにあります。
各 include ファイルの先頭には詳しいコメント欄があり、使い方やコードの使用例が書かれています（Liquid のコメントは `{% raw %}{% comment %} {% endcomment %}{% endraw %}` のタグの間に書かれます）。
ファイル自体が最も確かな情報源であり、コメント欄からコードの行をそのままコピーして Markdown ファイルに貼り付けられるので便利です。

すべての include コマンドは、次の構成になっています。

- 開始の Liquid タグとコマンド `{% raw %}{% include {% endraw %}` で始まります
- 使用する include ファイルを指定します（例: `feature/jumbotron.html`）
- その include で使うオプションの値を指定*できます*（例: `objectid="demo_001"`）
- 終了の Liquid タグ `{% raw %} %}{% endraw %}` で終わります

たとえば、"feature/image.html" の include を使ってコレクションの画像をページに追加するには、次のように書きます。

```
{% raw %}{% include feature/image.html objectid="demo_001" %}{% endraw %}
```

{:.alert .alert-red}
**注意:** コレクションの資料を埋め込むときは、include コマンドに `filename` ではなく `objectid` を必ず使ってください。

機能部品には、大きく分けていくつかの種類があります。

- コレクションの資料や外部メディアの追加: 音声（audio）、画像（image）、PDF（pdf）、動画（video）。
- コレクションの資料をもとにした機能の追加: 語句クラウド（term cloud）と Timeline JS。
- Bootstrap コンポーネントの追加: accordion、alert、button、card、icon、jumbotron、modal。

それぞれの見た目や目的に合わせて調整できるコード例については、[Feature Includes Bonanza ページ](https://collectionbuilder.github.io/collectionbuilder-gh/feature_options.html)をご覧ください。
詳しい説明やコード例、オプションについては、"_includes/feature/" フォルダ内のファイルも必ず確認してください。
