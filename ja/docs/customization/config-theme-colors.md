---
title: 色
parent: ページの設定
nav_order: 7
---

# テーマの色の設定 (config-theme-colors.csv)

シンプルさを保つため、CollectionBuilder ではコンパイル済みの Bootstrap CSS を使用しています。
ただし、基本的なテーマ設定ができるように、[Bootstrap Sass](https://getbootstrap.com/docs/5.0/customize/sass/#colors) に基づいたコードを "_sass/_theme-colors.scss" に追加しており、btn-、btn-outline-、text-、bg- の各クラス用に独自の色の CSS を生成できるようになっています。
独自のクラスを使うことで、既存の Bootstrap のテーマカラーを上書きしたり、新しい色クラスを作成したりできます。

初期設定では、これらのオプションは使用されていません。

独自の色を追加するには、"_data/config-theme-colors.csv" の 2 つの列を編集します。
各列の値は以下で説明しています。また、[例](#example)も参考にしてください。

{:.alert .alert-red}
*注意:* "color" 列に無効な値を指定すると、サイトのビルド時に SASS エラーが発生する可能性があります！
HTML の [16 進カラーコード表記](https://www.w3schools.com/colors/colors_picker.asp)を使用することをおすすめします。

## color_class:

- 色を指定するために使う名前（つまり、`btn-primary` の `-` より後の部分）です。
- スペースや特殊な記号を含まない文字列にする必要があります。通常、クラス名には英字と `-` のみを使用します。
- 既存の Bootstrap の色クラス名と一致する場合、指定した `color` の値で Bootstrap の色が上書きされます。
- 独自の `color_class` を指定すると、サイト上で使える新しい色ユーティリティクラスのセットが作成されます。
- 指定した `color_class` は Bootstrap の接頭辞（btn-、btn-outline-、text-、bg-）の後ろに追加され、新しいクラスが生成されます。
- Bootstrap の色を上書きする例 --> `primary`
- 新しいクラスの例 --> `special-gold`

## color:

- 有効な HTML カラーコードです。通常は 16 進コード表記で指定します（たとえば、こちらの[カラーピッカー](https://www.w3schools.com/colors/colors_picker.asp)を確認してください）。
- CSS として無効な値は SASS エラーを引き起こし、Jekyll がサイトをビルドできなくなるため、`; ! @ $ % ^ * { }` のような文字は絶対に含めないでください！
- 例 --> `#4232a8`

## テーマカラーの詳細

有効な "color" の値を持つ各 "color_class" に対して、その色の btn-、btn-outline-、text-、bg- の各クラスが生成されます（例: `btn-primary`、`btn-outline-primary`、`text-primary`、`bg-primary`）。
"color" が空欄の "color_class" は無視されます。

便宜上、標準の Bootstrap テーマカラーがあらかじめ用意されており、必要に応じて値を入力すると既存の Bootstrap の色を上書きできます。
Bootstrap にない "color_class" を追加すると、新しい独自の btn カラーが生成されます。
たとえば、"color_class" に `special` を指定すると、`.btn-special` と `.btn-outline-special` の CSS が生成されます。

CollectionBuilder はページのレイアウトで `btn-primary`、`btn-outline-primary`、`btn-success`、`btn-info`、`btn-outline-info`、`btn-outline-secondary`、`btn-light`、`btn-outline-light` を使用しているため、これらのスタイルを上書きすると色の変化がすぐに反映されます。
ナビゲーション要素では、初期設定で `bg-dark` と `text-dark` が使用されています。

---------

## 例
{: id="example" }

```
color_class,color
primary,green
secondary,red
success,#32a89c
info,#4232a8
warning,#90a832
danger,#a83259
light,#a4c9e8
dark,#080812
```

上記の例を設定すると、サイトの見た目が大きく変わります！
ここではある程度ランダムに色を選んでいますが、統一感のある配色を考えたり、所属機関のブランドカラーを使ったりして、そのうちのいくつかを変えるだけでも、サイトの雰囲気や見た目を大きく変えることができます。

使いやすさに悪影響を与えるテーマカラーを作ってしまいがちなので、注意してください！
リンクやボタンなどのページ要素に十分なコントラストがないと、利用者がサイトを移動したり内容を読んだりするのが難しくなります。
デザインをテストする際は、必ずコントラストチェッカーやブラウザに組み込まれているアクセシビリティのテストツールを使用してください。
