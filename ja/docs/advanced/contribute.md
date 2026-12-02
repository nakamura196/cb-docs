---
title: 貢献する
parent: 応用
nav_order: 9
---

# CollectionBuilder への貢献

GitHub 上での [CollectionBuilder](https://github.com/CollectionBuilder) のテンプレートやドキュメントの開発には、外部からの貢献を歓迎・推奨しています。

CollectionBuilder は、図書館や博物館でデジタル情報を扱う担当者が「自分でもできる」と感じられる親しみやすいツールにし、ウェブシステムを主体的に管理できるようにするため、実用的で持続可能、かつシンプルな基盤づくりを優先しています。
コアチームは専任の開発者では*なく*、私たちは図書館員です。
そのため、貢献のハードルが低く、互いに支え合う開かれたコミュニティづくりに力を入れています（[行動規範](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/CODE_OF_CONDUCT.md)をご覧ください）。

正直なところ、私たちは遠回りだったり、古かったり、非効率だったり、誤っていたりするやり方をたくさんしています……それでも動く形にしており、皆さんと一緒に学び合い、教え合いたいと考えています！

## プロジェクトのリソース

- 開発の大部分は、メインのリポジトリである [CollectionBuilder-CSV](https://github.com/CollectionBuilder/collectionbuilder-csv) で行われています。ほかのテンプレートや Built Ons は、CB-CSV をベースに取り込んでいます。
- 技術ドキュメントは、各プロジェクトのリポジトリ内の "/docs" フォルダにあります。
- ほとんどのテンプレートファイルの冒頭やコード内に、詳しいコメントが書かれています。
- プロジェクト全般の進行管理は、各テンプレートのリポジトリの Issue、または [CollectionBuilder のホームリポジトリ](https://github.com/CollectionBuilder/collectionbuilder.github.io/issues) で行われています。

## Issue

比較的小さなプロジェクトであるため、GitHub の Issue は気軽に運用しており、連絡のきっかけとして新しい Issue を立てていただくのを歓迎しています。
不具合の報告、機能のアイデア、不足しているドキュメントのリクエストについては、お使いのテンプレートのリポジトリで Issue を作成してください。
チームでも、CollectionBuilder プロジェクトに関する進行管理に Issue を使っています。

いくつかポイントがあります。

- 不具合や提案の内容が伝わるよう、十分な詳細やリンクを添えて、わかりやすく伝えることを心がけてください。
- 関連する報告がすでに立てられていないか、Issue を検索してみてください（すでにあれば、コメントやリアクションを付けてください！）。
- より気軽に質問したりアイデアを共有したりしたい場合は、メインの [CollectionBuilder Discussions フォーラム](https://github.com/orgs/CollectionBuilder/discussions) を利用できます。

## プルリクエスト

CollectionBuilder は、外部からの[プルリクエスト](https://help.github.com/en/articles/about-pull-requests)を歓迎しています。
プロジェクトチームが貢献内容を十分に理解できるよう、PR には詳しい説明を書いてください。

- [PR の作成方法](https://help.github.com/en/github/collaborating-with-issues-and-pull-requests/creating-a-pull-request)

## 規約

- コードを説明するコメントをコード内にたくさん書いてください！CollectionBuilder プロジェクト全体が、教育的な視点を大切にしています。
- コードの構造は*比較的*シンプルに保ってください。テンプレートは、必ずしも完全に最適化された仕組みではなく、デジタル図書館員や DH 実践者が理解して使ったり手を加えたりできることを目指しています。
- 読みやすさのためにスペースを入れてください。たとえば、Liquid では `{%if site.example%}{{site.example}}{%endif%}` ではなく `{% if site.example %}{{ site.example }}{% endif %}` のように書きます。
- 読みやすさを高めるため、余分な空白や不統一なインデントは避けてください。
- インデントにはスペースを使ってください。HTML、JS、CSS および関連ファイルはスペース 4 つ、YAML はスペース 2 つでインデントします。
- メタデータで複数の値を持つ項目を表すときは `;` を使ってください。
- 新機能は段階的に追加し、既存のデータ構成との後方互換性を保つようにしてください。可能であれば、新しい設定変数がないプロジェクトでも動作するよう、Liquid や JS に適切なデフォルト値を設定してください。
- メインブランチには、いつでも使える状態のコードを置いてください。開発には機能ごとのブランチを使い、わかりやすいコミットメッセージを付けてください。
