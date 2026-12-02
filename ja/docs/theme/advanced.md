---
title: 詳細設定
parent: テーマの設定
nav_order: 12
---

# テーマの詳細設定

"_data/theme.yml" のこのセクションでは、画像やフォントのサイズ、Bootstrap のテーマといった詳細設定を行います。
このセクションは任意であり、これらの変数を調整しなくてもサイトは問題なく動作しますが、さらにカスタマイズしたい場合に利用できます。

------

## ナビゲーションバーの設定:

これらの設定では、Bootstrap の組み込みオプションを使ってサイトのナビゲーションバーの基本的な色を調整します（詳しくは [Bootstrap のナビゲーションバーのドキュメント](https://getbootstrap.com/docs/5.1/components/navbar/)を参照してください）。

### navbar-color:

- 明るい背景色を使う場合は `navbar-light`、暗い背景色を使う場合は `navbar-dark` から選びます。
	- 選択肢: `navbar-light`, `navbar-dark`

```yaml
navbar-color: navbar-dark
```

### navbar-background:

- Bootstrap の背景色から選びます。
	- 選択肢: `bg-primary`, `bg-secondary`, `bg-success`, `bg-danger`, `bg-warning`, `bg-info`, `bg-light`, `bg-dark`, `bg-white`, `bg-dark`

```yaml
navbar-background: bg-dark
```

---------

## Bootswatch:

[Bootswatch](https://bootswatch.com/) は、Bootstrap ベースのサイト向けに個性的なテーマを提供しています。
以下の設定で既定の Bootstrap を Bootswatch 版に差し替えると、CSS によって見た目や雰囲気をどれほど変えられるかを楽しく試すことができます。
通常、本番環境でこれらの設定を使うことはありませんが、どのくらい大きく変化するかを確認できるため、教育や学習の場では興味深い機能です。

### bootswatch:

- 通常の Bootstrap を使う場合は、空欄にするかコメントアウト（変数の前に `#` を付けてコメントにすること）してください。
	- 選択肢: `cerulean`, `cosmo`, `cyborg`, `darkly`, `flatly`, `journal`, `litera`, `lumen`, `lux`, `materia`, `minty`, `pulse`, `sandstone`, `simplex`, `sketchy`, `slate`, `solar`, `spacelab`, `superhero`, `united`, `yeti`

```yaml
bootswatch: cerulean
```

------------

## テーマのフォント:

これらの設定では、コレクション全体でのフォントの見え方を変更します。
いずれかの設定を空欄にした場合は、CollectionBuilder の既定値に戻ります。

### base-font-size:

- サイト全体の基本となるフォントサイズを変更します。
	- Bootstrap は多くの要素に個別のサイズを設定しているため、すべてのテキストに影響するわけでは*ありません*。この設定は、本文を読みやすくするために文字サイズを*わずかに*微調整したいときに最も役立ちます。Bootstrap の標準は "1em" です。CB では既定で "1.2em" に大きくしています。

```yaml
base-font-size: 1.2em
```

### text-color:

- 基本フォントの色を変更します。たいていは黒系の色を選ぶことになるでしょう。この設定を調整するのは、主にコンテンツの読みやすさを保つためです。

```yaml
text-color: "#191919"
```

### link-color:

- サイト全体で使われるリンクの色を変更します。既定の色は標準的な青です。色を変えるのは、サイトに少しアクセントを加えてカスタマイズする簡単な方法です。ただし、読みやすさのために十分なコントラストがあることを確認してください！

```yaml
link-color: "#17a2b8"
```

{:.alert .alert-green}
**ヒント:** リンクや文字の色を選ぶときは、有効な HTML カラーコードを使用します（通常は 16 進数表記で指定します。例としてこちらの[カラーピッカー](https://www.w3schools.com/colors/colors_picker.asp)を参照してください）。

### base-font-family:

- フォントファミリーを変更します。
	- この設定を使う場合、通常は下の font-cdn 設定も併用して、フォントのスタイルシートへのリンクを head に追加する必要があります。これにより、閲覧者の環境でも設定したフォントが確実に表示されるようになります。詳しくは[カスタムフォント](/ja/docs/add-more/add-font/)を参照してください。

```yaml
base-font-family: "'Roboto', sans-serif"
```

### font-cdn:

- これにより、Google Fonts や、コンテンツ配信ネットワーク（CDN）で提供されるその他のオンラインリソースからフォントを追加できます。
	- 正しいリンクは、通常利用しているサービスから提供されます。一般的には、フォント情報とフォントファイルへのリンクを含む CSS スタイルシートで構成されています。

```yaml
font-cdn: <link href="https://fonts.googleapis.com/css?family=Roboto&display=swap" rel="stylesheet">
```

-------------

## テーマのアイコン

CB では、一部の資料やナビゲーション要素を表すために [Bootstrap Icons](https://icons.getbootstrap.com/) の SVG を使用しています。
既定で使われるアイコンは、Theme Icons セクションで設定できます。

テンプレートの既定の可視化では、画像がない資料のサムネイルや、一般的な資料の種類・形式を表すものとして、"icon-image"、"icon-audio"、"icon-video"、"icon-pdf"、"icon-default" を使用しています。
"icon-back-to-top" は、長いページの右下に表示されるトップへ戻るボタンに使われます。

### icons:

- `icons` キーの下には、一連のキー（`icon-image`、`icon-audio`、`icon-video`、`icon-pdf`、`icon-default`、`icon-back-to-top`）が入れ子になっています。これらのサブキーはそれぞれ、既定のテンプレートで使われるアイコンを表しています。値には、"assets/lib/icons/" にあるアイコンの SVG 名と一致する名前を指定する必要があります。
- "assets/lib/icons/" にあるアイコンは [Bootstrap Icons](https://icons.getbootstrap.com/) のコピーなので、同サイトでアイコンを視覚的に検索・閲覧できます。
- 存在しない値をアイコンに設定すると、そのアイコンはスキップされます。テンプレート内でそのアイコンが使われている場所には何も表示されません。このとき、エラーが一切表示されない*こともあります*！
- アイコンをカスタマイズするには、"_theme.yml" にある `icons` オブジェクト全体（既定のアイコンをすべて含む）のコメントを解除します。カスタマイズするのが 1 つだけであっても、既定のアイコン*すべて*の値を含める必要があります。
- 例:

```yaml
icons: 
  icon-image: image
  icon-audio: file-earmark-play
  icon-video: camera-video
  icon-pdf: file-earmark-text 
  icon-default: file-earmark # fall back icon
  icon-back-to-top: arrow-up-square # scroll to top icon
```

- キーと値のペアを増やすことで、追加のアイコンを登録できます。たとえば、`icon-example: arrow-right-square` のように記述します。
- これらのアイコンは、アイコンスプライトの手法に従ってテンプレート内で使用できます。

```html
<svg class="bi icon-sprite" role="img" aria-label="example">
	<use xlink:href="{{ '/assets/lib/cb-icons.svg' | relative_url }}#icon-example"/>
</svg>
```

*注:* CB-GH と CB-CSV のどちらも、基本的な "theme.yml" のアイコン設定は共通です。
ただし、CB-CSV にはカスタム Jekyll プラグインを使ったより強力なアイコンのテーマ機能があります。詳しくはテンプレート内の "docs" フォルダを参照してください。
