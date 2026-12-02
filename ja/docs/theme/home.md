---
title: トップページ
parent: テーマの設定
nav_order: 1
---

# トップページ

"_data/theme.yml" のこのセクションでは、コレクションのトップページの機能を設定します。

## トップページのバナー:

### featured-image: 

- コレクションのトップページの上部に表示される画像です。また、メタタグの代表画像としても参照されるため、ソーシャルメディアでコレクションが共有された際に画像が表示されます。
- 次のうち***いずれか 1 つ***を指定できます。
	- トップページで取り上げたい、このコレクション内の画像の objectid: 
```yaml
featured-image: demo_psychiana15
```
	- ***または***、リポジトリ内にある画像の相対パス: 
```yaml
featured-image: /images/palouse.jpg
```
	- ***または***、別の場所にある画像の完全な URL:
```yaml
featured-image: https://ctrl-shift.org/images/splash/armantrout.jpg
```
	- "featured-image" を空欄にするかコメントアウトすると、コレクションのトップページには背景画像のない標準のページバナーが表示されます。

{:.alert .alert-green}
**ヒント**: メイン画像には大きな画像を選ぶのが最適です。「縦長」よりも「横長」、つまり縦よりも横のほうが長い画像が適しています。

### home-title-y-padding: 

- コレクションのバナーの上下に余白を加えることで、メイン画像の表示範囲を決めます。
	- 数値が小さいほど、画像の表示範囲は狭くなります。
	- 数値が大きいほど、ナビゲーションやコンテンツが画面の下のほうへ押し下げられます（使いにくくなることがあります）。
	- 指定範囲: `2em` - `20em`
```yaml
home-title-y-padding: 12em
```

### home-banner-image-position: 

- 画像のどの部分を表示するかを決めます。
	- 選択肢: `top`、`center`、`bottom`
```yaml
home-banner-image-position: bottom
```

{:.alert .alert-blue}
**注:** トップページの機能は、"_layouts" フォルダ内の "home-infographic.html" ファイルを編集してカスタマイズできます。
詳しくは、[「ページの編集」のトップページのセクション]({{ '/ja/docs/pages/home/' | relative_url }})をご覧ください。
