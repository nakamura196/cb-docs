---
title: オブジェクトの派生画像
parent: オブジェクト（資料のファイル）
nav_order: 4
---

# サムネイルと小サイズの派生画像の生成

このセクションでは、CollectionBuilder-CSV における派生画像の表示仕様を説明し、CollectionBuilder-CSV に組み込まれている Rake タスクを使ってサムネイルと小サイズの派生画像を生成する手順を紹介します。

## サムネイルと小サイズの派生画像の仕様
{: id="thumb-and-small-derivative-specifications" }

フルサイズのオブジェクト（資料のファイル）を整理できたら、表示用の派生画像を準備できます。
この作業は、tif、jpg、png、pdf ファイルであれば [「派生画像を生成する」Rake タスク](#generate-derivatives-rake-task) を使って自動化できます。

この Rake タスクは、コレクションのウェブページに表示するため、各オブジェクトの「thumb（サムネイル）」と「small（小サイズ）」の jpg 画像を生成します。

はじめに、フルサイズのファイルをプロジェクトの "objects" フォルダ内に整理して配置します。

### "objects/"
- フルサイズのオブジェクトのファイルをプロジェクトの "objects/" フォルダに入れます。

Rake タスクを使って派生画像を生成する場合、タスクの実行中に "objects/small/" と "objects/thumbs/" の 2 つの新しいサブフォルダが自動的に作成されます。

### "objects/small/"
- "small/" サブフォルダには、各オブジェクトのウェブ表示に適した小サイズの .jpg 画像が格納されます。この画像は、フルサイズのオブジェクトの鮮明なプレビューを提供するために資料のページで使用されます。
    - **命名規則**: [元のファイル名] + `_sm.jpg`。
    - **サイズ**: 幅およそ 800px。

### "objects/thumbs/"
- "thumbs/" サブフォルダには、各オブジェクトのサムネイルサイズの .jpg 画像が格納されます。この画像は、オブジェクトの小さなプレビューを提供するために、CollectionBuilder の各種ビジュアライゼーションページ全体で使用されます。
    - **命名規則**: [元のファイル名] + `_th.jpg`。
    - **サイズ**: 幅およそ 450px。

たとえば、コレクションのオブジェクトとして "example_document1.pdf" がある場合、Rake タスクを実行すると objects フォルダおよびサブフォルダ内のファイルは次のようになります。

- "objects/example_document1.pdf"
- "objects/small/example_document1_sm.jpg"
- "objects/thumbs/example_document1_th.jpg"

{:.alert .alert-purple}
**注記**: "objects/small/" フォルダや "objects/thumbs/" フォルダを手動で作成する必要はありません。
Rake タスクが自動的に作成してくれます。

---

## 派生画像を生成する Rake タスク
{: id="generate-derivatives-rake-task" }

こうした細かい仕様は少し大変に思えるかもしれませんが、幸いこの準備作業は自動化できます。
[Rake](https://github.com/ruby/rake) は、Ruby で書かれた自動化ツールです。
すべての Ruby インストールに標準で含まれているため、Jekyll を使っていればすでにインストールされています。
CB-CSV にはオブジェクトを準備するための Rake 補助ユーティリティがいくつか用意されています。各タスクのドキュメントについては、"docs/rake_tasks/" を参照してください。

CB-CSV の "generate_derivatives" Rake タスクは、プロジェクトのリポジトリ内の "objects/" ディレクトリに含まれるすべての画像および PDF から、小サイズ画像とサムネイル画像を自動で作成します。
Mac および Linux では、画像ファイルの最適化もあわせて行います。
生成された派生画像は、上記の命名規則に従って "objects/small/" と "objects/thumbs/" に出力されます。

{:.alert .alert-yellow}
**重要**: `rake generate_derivatives` コマンドを使用する前に、手元のマシンに [ImageMagick と Ghostscript をインストールする]({{ '/ja/docs/software/optional/#imagemagick-and-ghostscript' | relative_url }}) 必要があります。

必要なソフトウェアをインストールしたら、次の手順で派生画像を生成します。

1. コレクションのファイルをすべてプロジェクトの "objects" ディレクトリに配置します。すべてのファイル名が [ベストプラクティス]({{ '/ja/docs/objects/csv-objects/#object-guidelines-for-collectionbuilder-csv' | relative_url }}) に従っていることを確認してください。
2. プロジェクトのリポジトリでターミナルを開きます。プロジェクトのフォルダを開いた状態の VS Code を使っている場合は、``Ctrl + ` `` で統合ターミナルを開きます。それ以外の場合は、通常のターミナルウィンドウを開き、プロジェクトのリポジトリフォルダに移動します（Windows では Git Bash、Mac および Linux では Terminal を使用します）。
3. `rake generate_derivatives` コマンドを入力します。
4. 処理が終わるまで待ちます。大規模なコレクションを扱っている場合、派生画像の生成にはしばらく時間がかかることがあります。エラーやスキップされたファイルがあれば通知されるため、ターミナルに表示されるタスクのメッセージを確認してください。タスクが完了すると、ターミナルのコマンドプロンプトが戻ります。
5. ターミナルウィンドウを上にスクロールして、エラーが出ていないか確認します。
6. リポジトリの "objects/small/" フォルダと "objects/thumbs/" フォルダに、新しく生成された派生画像が入っているはずです。
7. `bundle exec jekyll s` でサイトをテストします。

"generate_derivatives" Rake タスクでファイルの処理が終わったら、必要に応じて "objects" ディレクトリを外部の場所に公開（デプロイ）することもできます。つまり、フォルダの中身をまるごとファイルサーバやプラットフォームにコピーします。
その場合は、[オブジェクトの置き場所のメタデータの項目]({{ '/ja/docs/objects/csv-objects/#object-location-metadata-fields' | relative_url }}) を更新して、外部の場所を指すようにしてください。

"generate_derivatives" コマンドは、必要に応じていくつかのオプションでさらにカスタマイズできます。詳しくは、CB-CSV リポジトリ内の "docs/rake-tasks.md" を確認してください。

{:.alert .alert-blue}
オブジェクトのホスティングについて疑問がありますか？ CollectionBuilder-CSV の [オブジェクトの公開]({{ '/ja/docs/objects/csv-objects/#object-hosting' | relative_url }}) を参照してください。

---

## その他の種類のオブジェクトの派生画像

[YouTube]({{ '/ja/docs/metadata/object-paths/#path-for-youtube-objects' | relative_url }}) の派生画像については、[オブジェクトのパス]({{ '/ja/docs/metadata/object-paths/' | relative_url }}) ページを参照してください。

その他の種類の資料については、上記の [派生画像の作成](#thumb-and-small-derivative-specifications) セクションで説明した規則に従って、"small" 画像と "thumbs" 画像を手動で作成するとよいでしょう。
