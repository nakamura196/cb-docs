---
title: Markdown
link: https://daringfireball.net/projects/markdown/
---

[Markdown](https://daringfireball.net/projects/markdown/) は、ウェブ用の文章を簡単に書くための規格です。
「軽量」マークアップ言語とされており、HTML に変換できる文書をプレーンテキストで作成するための一連の決まりごとを提供しています。
基本は直感的で、メールを自然に書くときの書き方を手本にしており、人間にとって読みやすいことを目指しています（HTML のソースコードと比べると特にそうです！）。

Markdown には、追加機能を提供するさまざまな「方言（フレーバー）」があります。
[GitHub flavored markdown](https://help.github.com/articles/basic-writing-and-formatting-syntax/) (GFM) は、GitHub 上のどこでも、また Jekyll でも使うことができます。

Markdown パーサーは、書いた Markdown コードを読み込んで HTML（または他の形式）を出力する仕組みで、書き方の選択肢を拡張することもあります。
Jekyll は、Ruby ベースの [kramdown](https://kramdown.gettalong.org/) を使って Markdown を HTML に変換しており、[属性リスト](https://kramdown.gettalong.org/syntax.html#attribute-list-definitions)などの追加機能に対応しています。

参考資料:

- [kramdown クイックリファレンス](https://kramdown.gettalong.org/quickref.html)
- GitHub の [Mastering Markdown チュートリアル](https://guides.github.com/features/mastering-markdown/)と [Markdown リファレンス](https://help.github.com/en/github/writing-on-github/basic-writing-and-formatting-syntax)
- CommonMark の[チートシート](https://commonmark.org/help/)と [10 分間チュートリアル](https://commonmark.org/help/tutorial/)
- [1 分でわかる Markdown](https://evanwill.github.io/_drafts/notes/markdown-minute.html)！
- [学術執筆のための Markdown と Pandoc](https://evanwill.github.io/write-md/)
- [Markdown](https://daringfireball.net/projects/markdown/)（John Gruber による原仕様）
