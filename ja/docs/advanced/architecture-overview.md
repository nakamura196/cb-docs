---
title: テンプレート構造の概要
parent: 応用
nav_order: 2
---

# CollectionBuilder テンプレートのディレクトリ構造と規約の概要

CollectionBuilder は Jekyll をベースにしたプロジェクトのため、フォルダ構造や仕組みの大部分は基本的な [Jekyll のディレクトリ構造](https://jekyllrb.com/docs/structure/) に従っています。
このセクションでは、CollectionBuilder で使われるファイルやフォルダの全体像を紹介します。
*注意* CB-GH のプロジェクトには、これらのディレクトリがすべて含まれているわけではありません。

| ディレクトリ | 説明 |
| --- | --- |
| `_data/` | [Jekyll のデータ](https://jekyllrb.com/docs/datafiles/) フォルダには、サイトをビルドするときにテンプレートから参照される CSV や YAML が入ります。CB では、"_data/" にメタデータの CSV、可視化ページの設定を行う "config-" CSV、全体の設定を行う "theme.yml" が入ります。 |
| `_includes/` | [Jekyll の include](https://jekyllrb.com/docs/includes/) フォルダには、ページやレイアウトから呼び出されてサイトのコンテンツを生成する、部品化された HTML や JS が入ります。ほとんどの利用者はこれらのファイルを編集する必要はありませんが、詳しくは下の [CB Includes](#cb-includes) セクションを参照してください。 |
| `_layouts/` | [Jekyll のレイアウト](https://jekyllrb.com/docs/layouts/) フォルダには、サイト上のすべてのページをビルドするために使われる HTML テンプレートが入ります。CB の利用者は、ページの見た目を調整するために、["home-infographic.html"]({{ '/ja/docs/pages/home/' | relative_url }}) などのレイアウトを一部変更したい場合があります。CB-CSV では、"_layouts/item/" フォルダに、コレクションの資料で使う `display_template` に対応するレイアウトが入っています。すべてのレイアウトは最終的に "default.html" レイアウトを使っており、ここで head、バナー、ナビゲーション、フッター、JavaScript を含むページ全体の構造がまとめられます。 |
| `_plugins/` | [Jekyll のプラグイン](https://jekyllrb.com/docs/plugins/) フォルダには、Ruby で書かれた Jekyll の拡張機能が入ります。CB-CSV には、資料のページをビルドしてメタデータを効率よく処理するために必要な [CB 独自のプラグイン](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/docs/plugins.md) が同梱されています。 |
| `_sass/` | 部品化された [Sass](https://sass-lang.com/) CSS である「Sass パーシャル」が入ります。これらのパーシャルは、サイトをビルドするときに "assets/css/cb.scss" に読み込まれ、CB 独自のスタイルを追加します。利用者は "_custom.scss" ファイルを編集することで、Bootstrap や CB のスタイルをすべて上書きする独自の CSS を追加できます。基本的に、それ以外のパーシャルは編集しないでください。 |
| `_site/` | 手元のパソコンで Jekyll が出力した静的サイト一式が入ります。このフォルダはプロジェクトにコミットすべきではないため Git の管理対象から外されており、GitHub 上には表示されません。`rake deploy` または `jekyll build` を実行したあと、"_site" の中身をウェブの公開先にコピーできます。この処理は、GitHub Pages、Actions、Render などの [オンライン公開（デプロイ）サービス]({{ '/ja/docs/deploy/' | relative_url }}) によって自動的に行われます。 |
| `.github/` | GitHub 上でプラットフォームの機能を設定するための特別なファイルを置くフォルダです。中身は CB に必須のものではなく、GitHub に関する設定だけです。たとえば、GitHub Actions の YAML ファイルを追加する場所になります。CB-CSV では Issue やプルリクエストのテンプレートファイルが入っていますが、不要であればプロジェクトから削除してもかまいません。 |
| `.jekyll-cache` | Jekyll のビルド処理中に使われる一時フォルダです。Git の管理対象外になっており、そのまま気にしなくて大丈夫です。 |
| `assets/` | サードパーティ製ライブラリや、サイトで使われる CB 独自の CSS、JS、データが入ります。このフォルダの中身は、CB の利用者が普段編集する必要はありません。詳しくは下の [CB Assets セクション](#cb-assets) を参照してください。 |
| `docs/` | 各テンプレート固有の技術ドキュメントが入ります。テンプレートを高度にカスタマイズする場合、このフォルダ内の Markdown ファイルがより詳しい技術情報の参考になります。また、自分のプロジェクトのドキュメントやメモを置く場所としても適しています。 |
| `objects/` | コレクションで使うデジタルファイルが入ります。詳しくは [コレクションのオブジェクト（資料のファイル）のセクション]({{ '/ja/docs/objects/' | relative_url }}) を参照してください。 |
| `pages/` | デジタルコレクションの各ウェブページのもとになる Markdown ファイルが入ります。ほとんどのファイルは設定項目によって制御されるため、編集する必要はありません。ただし、利用者は [「このサイトについて」のページを編集したり、解説ページを追加したり]({{ '/ja/docs/pages/' | relative_url }}) することになります。 |
| `rakelib` | Ruby で書かれた補助スクリプトである個別の ".rake" ファイルが入ります。これらは Rake（リポジトリ内の "Rakefile" で設定）から使われます。詳しくは "docs/rake_tasks" のドキュメントを確認してください。 |
| `utilities/` | [サイトマップ](https://www.sitemaps.org/) やその他の技術的な出力ファイルが入ります。このフォルダは利用者が編集する必要はありません。 |
| `.gitignore` | [Git Ignore](https://git-scm.com/docs/gitignore) は、特定のファイルやフォルダを Git の追跡対象にしないよう指定するファイルです。CB には一般的な Jekyll テンプレートに沿った設定が入っています。なお、CB-CSV のプロジェクトではコレクションのファイルを別の場所にホストするため、"objects" ディレクトリは既定で無視される点に注意してください。 |
| `404.html` | 404 は、要求されたページが存在しないときにサーバが返す応答です。GitHub Pages をはじめ多くのサーバは、404 エラーが発生すると自動的にサイト内の "404.html" を表示するため、このページで 404 メッセージを設定します。 |
| `CITATION.cff` | [Citation File Format](https://citation-file-format.github.io/) は、ソフトウェアのリポジトリについて人間にも機械にも読める引用情報を記述するファイルです。ここでは CB ソフトウェアのクレジット情報が記載されています。 |
| `CODE_OF_CONDUCT.md` | オープンソースのプロジェクトでは、コミュニティにおける行動指針（Code of Conduct）を定めることが推奨されています。これは CB の行動指針ですが、自分のプロジェクトに合わせて内容を更新することもできます。 |
| `CONTRIBUTING.md` | オープンソースのプロジェクトでは、参加・貢献の方法に関する一般的な規約や方針をまとめた "contributing" ドキュメントを用意することが推奨されています。 |
| `_config.yml` | [CollectionBuilder サイトの基本機能を設定する]({{ '/ja/docs/config/' | relative_url }}) ために使うファイルです。 |
| `favicon.ico` | ブラウザのタブに表示されるアイコンです。独自のアイコンを追加または作成して、コレクションのサイトをカスタマイズできます。 |
| `Gemfile` | Gemfile は Ruby の依存関係を管理するために使います。CB では、基本的な Jekyll の Gemfile に加えて、Rake タスクやプラグインに必要なユーティリティが含まれています。 |
| `Gemfile.lock` | Gemfile.lock は、使用されている Ruby Gems の正確なバージョンを記録するためにパソコン上で生成されるファイルです。CB ではシンプルさを優先し、既定では Git の管理対象外にしています。ただし、安定性を高めたい場合は、プロジェクトのビルド環境を正確に再現できるよう、このファイルをコミットしておくこともできます。 |
| `LICENSE` | この MIT ライセンスは CB テンプレートのコードに適用されるため、どの CB プロジェクトでも残しておく必要があります。コンテンツに対して独自のライセンスを追加することはできますが、CB テンプレート自体は MIT ライセンスのままになります。 |
| `Rakefile` | Ruby で書かれた自動化タスクを提供します。CB テンプレートには、[Rake タスク](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/docs/rake_tasks.md) として書かれた便利なユーティリティがいくつか同梱されています。 |
| `README.md` | README はプロジェクトの説明やリポジトリの案内を記すファイルで、GitHub のトップページに表示されます。新しく CB プロジェクトを始めるときは、README にある CB の説明を削除し、自分のプロジェクトの説明に書き換えてください。 |

-----------

## CB Includes

[Jekyll の include](https://jekyllrb.com/docs/includes/) は、ページやレイアウトに読み込んでコンテンツを生成する、部品化された HTML や JS です。
CB テンプレートには、デジタルコレクションの機能のほとんどを作り出す一連の include が備わっています。

ほとんどの利用者は include を編集する必要はありませんが、多くのファイルの先頭にある「comment」タグ内の説明を参照すると役立ちます。
このコメントには、その include の使い方やオプションが案内されています。

CB の include は整理しやすいようにフォルダごとにまとめられています。

- "cb/" にはデモ用のコンテンツが入っています。
- "feature/" には、解説ページにコンポーネントを追加するための include が入っています。利用者にとって最も確認する価値のある場所です。すべてのファイルに使い方を説明するコメントが付いています。
- "head/" には、各ページの `<head>` 部分を出力する部品が入っています。独自のアクセス解析ツールを使う場合は、"analytics.html" にトラッキング用のスクリプトを貼り付けます。
- "index/" には、CB のトップページ向けに設計されたコンポーネントが入っています。
- "item/" には、CB-CSV の資料のページで使われるコンポーネントが入っています。
- "js/" には、可視化ページの下部に読み込まれる部品化された JavaScript が入っています。これにより、JavaScript が正しい順序で読み込まれます。
- "/"（includes フォルダの直下）には、テンプレートの主要な要素が入っています。主なファイルは次のとおりです。
    - "collection-banner.html" は、すべてのページのバナー（タイトルやタグラインを含むページ最上部）を制御します。
    - "collection-nav.html" は、ナビゲーションバーを作成します。
    - "footer.html" は、すべてのページに表示されるフッターを作成します。
    - "foot.html" は、すべてのページの下部に追加され、すべての JavaScript を含んでいます。これにより、ライブラリや依存関係が正しい順序で効率よく読み込まれます。

## CB Assets

サードパーティ製ライブラリや、サイトで使われる CB 独自の CSS、JS、データが入っています。
このフォルダの中身は重要ですが、CB の利用者が普段編集する必要はありません。

中身は整理しやすいようにフォルダごとに分けられています。

- "css/" には、ビルド時に "_sass" 内の Sass パーシャルを読み込む "cb.scss" ファイルが入っています。これにより、CB のスタイルや利用者が追加した独自のスタイル（"_sass/_custom.scss" 内）が、Bootstrap やその他のライブラリのスタイルを確実に上書きします。ほとんどの利用者は "cb.scss" を編集する必要はありません。代わりに "_sass/_custom.scss" を編集してください。
- "data/" には、メタデータから派生データ出力を生成するテンプレートが入っています。ビルドされたコレクションでは、サイトの利用者がダウンロードできるように設計されています。Frictionless Data の "Data Package" 仕様に沿って構造化されています。詳しくは ["data" のドキュメント](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/docs/data.md) を参照してください。
- "img/" には、テンプレートで使われる一部のメディアファイルが入っています。ロゴなど、プロジェクトで追加して使うファイルを置くのに適した場所です。
- "js/" には、可視化ページで使われる専用の JS ファイルや JSON ファイルが入っています。
- "lib/" には、サイトで使われるすべてのサードパーティ製ライブラリが入っています。これにより、プロジェクトは完全に自己完結し、外部の依存先やインターネットに接続しなくても動作させられます。これらのコードは外部プロジェクト由来で、それぞれ独自のライセンスが適用されます。含まれるライブラリは次のとおりです。
    - [Bootstrap](https://getbootstrap.com/)
    - [Bootstrap Icons](https://icons.getbootstrap.com/)
    - [DataTables](https://datatables.net/)
    - [Leaflet](https://leafletjs.com/)
    - [spotlight gallery](https://github.com/nextapps-de/spotlight)
    - [lazysizes](https://github.com/aFarkas/lazysizes)
    - [Lunr](https://lunrjs.com/)
