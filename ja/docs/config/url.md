---
title: URL の変数
parent: サイトの設定
nav_order: 1
---

# URL の変数

"_config.yml" のこのセクションは、公開ウェブ上でサイトをホストする場所を定義するために使います。
これらの値は、**GH/Sheets の利用者が GitHub Pages で公開（デプロイ）する場合は省略できます**！

すべてのリンクやマークアップが正しい場所を指すようにするため、最終的な公開では `url` と `baseurl` を正しく設定することが欠かせません。

### url:

- `url` は、生成されたサイトが*最終的に*ウェブ上で置かれる URL を表します。カスタマイズの最後にサイトをビルドするとき、リンクを生成するために使われます。通常は、ホストのドメインまたはサブドメインと一致します。値の末尾にスラッシュ `/` を**付けないでください**。
- 既定の GitHub Pages ホスティングを使う **GH/Sheets の利用者にとって、`url` の値の設定は任意**です。テンプレートの "_config.yml" では、この値はコメントアウトされています。GitHub Pages でホストする場合、`url` は `<your github user name>.github.io` の形式になります。
```yaml
url: https://dcnb.github.io
```
- 自分でホストする場合、`url` はサイトを配置するドメインまたはサブドメインになります。
```yaml
url: https://www.lib.uidaho.edu
```

### baseurl:

- `baseurl` は、ウェブサーバ上でサイトが配置されるフォルダやパスを示し、**必ず**スラッシュ `/` で始まります。値の末尾にスラッシュを**付けないでください**。
- 既定の GitHub Pages ホスティングを使う **GH/Sheets の利用者にとって、`baseurl` の値の設定は任意**です。テンプレートの "_config.yml" では、この値はコメントアウトされています。GitHub Pages でホストする場合、`baseurl` はプロジェクトのリポジトリ名になります。
```yaml
baseurl: /example-collection
```
- 自分でホストする場合、`baseurl` はサイトをホストしたいフォルダになります（該当する場合）。たとえば、"*pink-poodle*" というプロジェクトをサイトの "*projects*" フォルダに置く予定であれば、baseurl には `/projects/pink-poodle` と記入します。
```yaml
# for site to be at https://www.lib.uidaho.edu/digital/boxing
url: https://www.lib.uidaho.edu
baseurl: /digital/boxing
```
- サイトをドメインのルート（パスなし）に置く場合は、`baseurl` をコメントアウトするか空欄にしてください。

### source-code:

- `source-code` は、CollectionBuilder プロジェクトのコードが入っている GitHub リポジトリの完全な URL です。プロジェクトのリポジトリへ戻るリンクを追加するために使われます。
```yaml
source-code: https://github.com/exampleuser/interesting-project
```
