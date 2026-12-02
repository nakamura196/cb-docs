---
title: カスタムフォント
parent: カスタマイズ
nav_order: 5
---

# CDN 経由でカスタムフォントを追加する

Bootstrap は、さまざまな端末で効率的かつ一貫した表示を提供する ["native font stack"（ネイティブフォントスタック）](https://getbootstrap.com/docs/5.3/content/reboot/#native-font-stack) を使用しています。
しかし、コレクションのサイトに個性を出す方法の 1 つとして、フォントをカスタマイズすることができます。

ウェブフォントサービス（またはフォント CDN）は、フォントファイルをユーザーへ効率的に配信するため、どの端末でもカスタムフォントが同じように表示されます。
もっともよく使われているのは [Google Fonts](https://fonts.google.com/) ですが、ほかにも多くの選択肢があります（たとえば [Bunny Fonts](https://fonts.bunny.net/) は、プライバシーにより配慮した選択肢で、使い方もほとんど同じです）。
ここでの手順は Google Fonts の画面に沿っていますが、ほかのサービスでも手順は似ています。

*注:* 外部サービスに依存せず完全に自己完結したコレクションにしたい場合は、フォントのコピーをダウンロードしてプロジェクトに直接追加することもできます。

## フォントを選ぶ

ウェブフォントサービス（[Google Fonts](https://fonts.google.com/)）で、利用できるフォントを見て回り、プロジェクトの雰囲気に合うものを探します。
サイトの使いやすさに影響するため、フォントの読みやすさ、文字の幅、高さも考慮してください。

よい候補が見つかったら、そのフォントをクリックしてフォントのトップページを開きます。
たとえば、[National Park](https://fonts.google.com/specimen/National+Park) などです。

- "Get font"（フォントを取得）ボタンをクリックします。
- "Get embed code"（埋め込みコードを取得）ボタンをクリックします。すると、フォントのスタイルシート用の CDN リンクと CSS クラスという 2 つのコードボックスが表示されます。これらのボックスからいくつかの値をプロジェクトにコピーします。

## CB プロジェクトに追加する

目的に応じて、コレクションにカスタムフォントを追加する方法はいくつかあります。
以下では 2 つの方法を説明します。

- "theme.yml" を使う方法 — フォントを 1 つだけ使う場合のもっとも簡単な方法です。
- "_custom.scss" を使う方法 — 複数のフォントやクラスを使える、少し応用的な方法です。

### theme.yml を使う方法

これはもっとも簡単な方法で、サイト内のすべてのテキストを 1 つのカスタムフォントで表示します。
選択しているフォントが 1 つだけであることを確認してください（複数選んでいる場合は、余分なものを外します）。

CB プロジェクトで、"_data/theme.yml" というファイルを開きます。
ファイルの下のほうにある「Theme Fonts」セクションを探します。
`base-font-family` と `font-cdn` に値を追加します。

#### base-font-family を追加する

Google Fonts のフォント埋め込みコードを確認します。
"CSS class"（CSS クラス）のコードボックスに、次のような記述が表示されます。

```
.national-park-<uniquifier> {
  font-family: "National Park", sans-serif;
  font-optical-sizing: auto;
  font-weight: <weight>;
  font-style: normal;
}
```

`font-family:` の後ろの値をコピーし、"theme.yml" の `base-font-family:` の後ろに貼り付けます。
末尾のセミコロン `;` は含めないでください。
値の中にカンマが含まれる場合は、全体を引用符で囲む必要があります。値の中でダブルクォートが使われている場合はシングルクォートで囲み、逆の場合はダブルクォートで囲みます。
たとえば、National Park フォントの場合、"theme.yml" は次のようになります。

```
base-font-family: '"National Park", sans-serif'
```

"National Park" がダブルクォートで囲まれており、フォールバックフォントとの間にカンマが入っている点に注意してください。
Jekyll がこの値を正しく読み取れるようにするため、全体をシングルクォートで囲む必要があります。

#### font-cdn を追加する

次に、Google Fonts のフォント埋め込みコードに戻ります。
"Embed code in the head"（head 用の埋め込みコード）のボックスに、次のような記述が表示されます。

```
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=National+Park:wght@200..800&display=swap" rel="stylesheet">
```

コード全体をコピーし、"theme.yml" の `font-cdn:` の後ろに貼り付けます。
各 `<link` タグの間の改行を削除し、すべて 1 行につなげてください。
たとえば、National Park フォントの場合、"theme.yml" は次のようになります。

```
font-cdn: <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=National+Park:wght@200..800&display=swap" rel="stylesheet">
```

### _custom.scss を使う方法

より複雑な使い方をする場合は、"_sass/_custom.scss" にカスタムスタイルを追加します。
たとえば、見出しと本文で別々のフォントを使いたい場合などです。

ウェブフォントサービスで 2 つ（またはそれ以上）のフォントを選び、埋め込みコードのボックスを確認します。
サービス側で、選んだすべてのフォントをまとめて読み込む 1 つの埋め込みコードが用意されます。

まず、フォントを読み込めるようにフォントの CDN を追加します。
ウェブフォントサービスが提供する形式に応じて、次の 2 通りの方法があります。

- `<link` 形式のスタイルシートとして提供されている場合は、埋め込みコードをコピーして、プロジェクトの "_includes/head/head.html" の 17 行目あたり（ほかの CSS の `<link` タグの上）に貼り付けます。
- `@import` 形式の CSS として提供されている場合は、`@import` 文をコピーして、プロジェクトの "_sass/_custom.scss" に貼り付けます。

次に、サイトのコンテンツにフォントを適用するためのカスタムスタイルを書きます。
"_sass/_custom.scss" を開き、サービスが提供する埋め込み例を貼り付けて、目的に合わせて調整します。

#### 2 つのフォントを使う例

例として、本文のフォントに [Roboto](https://fonts.google.com/specimen/Roboto)、見出しのフォントに [Orbitron](https://fonts.google.com/specimen/Orbitron) を追加してみます。

まず、Google Fonts で 2 つのフォントを選択し、"Get embed code" をクリックしてコードボックスを確認します。
"@import" オプションを選び、埋め込みコードを CSS 形式に切り替えます。
すると、次のような記述が表示されます。

```
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400..900&family=Roboto:ital,wght@0,100..900;1,100..900&display=swap');
</style>
```

`<style` タグは除き、`@import` の行だけをコピーして、プロジェクトの "_sass/_custom.scss" に貼り付けます。
各フォントについて、次のような CSS クラスが表示されます。

```
.orbitron-<uniquifier> {
  font-family: "Orbitron", sans-serif;
  font-optical-sizing: auto;
  font-weight: <weight>;
  font-style: normal;
}
```

各フォントの CSS クラスもコピーして、"_sass/_custom.scss" に貼り付けます。
その後、用途に合わせてセレクタと太さ（weight）を編集します。

この例では、メインのフォントに Roboto を使いたいので、Bootstrap の既定を上書きする `body` をセレクタに指定します。
見出しには Orbitron を使いたいので、Bootstrap での見出しフォントの指定に合わせて、セレクタに `.h1,.h2,.h3,.h4,.h5,.h6,h1,h2,h3,h4,h5,h6` を使います。
太さ（weight）には標準の「normal」にあたる `400` を使います。

これらを "_custom.scss" にまとめると、次のようになります。

```
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400..900&family=Roboto:ital,wght@0,100..900;1,100..900&display=swap');

body {
    font-family: "Roboto", sans-serif;
    font-optical-sizing: auto;
    font-weight: 400;
    font-style: normal;
    font-variation-settings:
      "wdth" 100;
}
.h1,.h2,.h3,.h4,.h5,.h6,h1,h2,h3,h4,h5,h6 {
    font-family: "Orbitron", sans-serif;
    font-optical-sizing: auto;
    font-weight: 400;
    font-style: normal;
}
```

ほかによく使われるセレクタには、メインタイトルのフォントだけを上書きする `.display-1` や、特定の要素にだけカスタムクラスとしてフォントを適用するためのフォント名を使ったクラス（たとえば `.roboto-font`）などがあります。
