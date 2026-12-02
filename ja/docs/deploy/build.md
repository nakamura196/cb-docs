---
title: Jekyll ビルド
parent: 公開
nav_order: 3
---

# 手元でビルドして独自サーバーで公開する

CB-CSV のサイトをビルドする最も一般的な方法は、手元のパソコンで Jekyll を使う方法です（希望すれば CB-GH でも同じことができます）。

Jekyll のビルドは、[開発用サーバーを使う場合]({{ '/ja/docs/repository/generate/' | relative_url }})とは少し異なり、[設定オプション]({{ '/ja/docs/config/url/' | relative_url }})に基づいて、サイト内で使われるすべての URL を最終的な公開（デプロイ）先の場所に合わせて出力します。
ビルド版には実際の URL が含まれ、`jekyll s` で使われる `http://localhost:4000/` から始まる開発用リンクが、設定した本番用の URL（例: `https://example.org`）に置き換わります。

## Rake Deploy でビルドする

開発用サーバー (jekyll s) を実行している場合は、ターミナルで `Ctrl + C` を押してサーバーを止めてください。
そうでない場合は、プロジェクトのリポジトリでターミナルのウィンドウを開きます（通常はテキストエディタに内蔵されているターミナルを使います）。
次に、以下のコマンドを入力します。

```
rake deploy
```

これにより Jekyll のビルドコマンドが実行されますが、Jekyll serve よりかなり時間がかかることがあります（理由の詳細は下記をご覧ください）。
完了すると、完成したサイト一式が "_site" ディレクトリに出力されます。

*追伸:* `rake deploy` は `JEKYLL_ENV=production bundle exec jekyll build` の省略形で、元のコマンドは長すぎて覚えにくいと考えて用意したものです。

## ファイルを移動する

ビルドが完了したら、"_site" の中にあるファイルがデジタルコレクションの本体であり、最終的な公開先へ移す準備が整っています。
"_site" の中身をすべてウェブサーバーにコピーする必要があります。

ファイルの移動方法は、サーバーに設定されている接続方法によって異なります。
静的サイト用サーバーの場合、一般的な方法には次のようなものがあります。

- **ネットワークドライブ / 共有フォルダ:** 所属機関の IT 部門から、パソコン上の通常のフォルダと同じように使えるネットワークドライブが提供されている場合があります。"_site" を開いてすべてを選択 (`Ctrl + A`) し、コピー (`Ctrl + C`) します。公開したい場所のウェブ用フォルダを開き、"_site" の中身を貼り付け (`Ctrl + V`) ます。
- **SFTP:** 従来型のサーバーの多くは FTP で接続できます。FTP クライアントを使い、"_site" の中身をサーバー上の公開したい場所へアップロードします。
- **cPanel:** 多くのホスティングサービス（Reclaim など）では、サーバーを操作するウェブ画面として cPanel を提供しています。"File Manager"（ファイルマネージャー）をクリックして、ウェブ画面からファイルをアップロードします。サーバーには通常、サイトのルート（最上位階層）にあたる "public_html" のような名前のフォルダがあります。

*ヒント:* サーバーを持っていない場合でも、すべての CB プロジェクトは GitHub Pages を使ってビルドと公開ができます。
オブジェクト（資料のファイル）を別の場所に置いている場合は、リポジトリの容量制限に引っかからないため、この方法がうまく機能します。
詳しくは [GitHub Actions]({{ '/ja/docs/deploy/actions/' | relative_url }}) と [サードパーティのビルドサービス]({{ '/ja/docs/deploy/thirdparty/' | relative_url }}) をご覧ください。

{:.alert .alert-yellow}
"_site" 内のファイルでは、"_config.yml" に設定した内容に基づく URL が使われます。
["URL variables"（URL 変数）]({{ '/ja/docs/config/url/' | relative_url }}) の設定が実際の公開先の場所と一致していないと、一部の機能やナビゲーションが正しく動かなくなる場合があります。

--------------

# ビルド処理の詳細

ビルド処理の間、Jekyll はデータ、設定、Markdown、そしてテンプレートの各部品をまとめ上げ、完成したサイトを出力します。
出力されるのは、1999 年のウェブのような構成、つまり静的サイトを形づくる HTML、CSS、JS ファイルが入ったフォルダです。

Jekyll serve とビルドのどちらでも、プロジェクトのコードが処理されて "_site" フォルダに出力されます。

`bundle exec jekyll s` を使ってテスト用サイトを生成すると、Jekyll は開発用サーバーに基づいたリンクですべてのページを自動的にビルドし、既定では `http://127.0.0.1:4000/` または `http://localhost:4000/` から始まる URL が使われます。

公開にあたっては、`bundle exec jekyll build` コマンドを実行することで、"_config.yml" に設定した本番用の URL に基づくリンクを使ってサイトをビルドします。

ただし、*すべての要素*を漏れなくビルドするには、もう 1 つオプションとして Jekyll の ["production" 環境](https://jekyllrb.com/docs/configuration/environments/) を指定する必要があります。
一部の機能（メタタグやアクセス解析）は、"production" 環境でビルドしたときに*だけ* CollectionBuilder のサイトに追加されます。
これにより、開発中の時間を節約し、アクセス解析に誤ったデータが混ざるのを防げます。

production 環境では、以下が追加されます。

- **メタデータのマークアップ:** ["config-metadata.csv"]({{ '/ja/docs/customization/config-metadata/' | relative_url }}) の設定に従い、[Open Graph](https://opengraphprotocol.org/)、[Dublin Core](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)、[Schema](https://schema.org/) といった機械可読なマークアップをすべてのページの `<head>` に追加します。
- **アクセス解析:** すべてのページに include の "_includes/head/analytics.html" を追加します。これにより、[設定されている場合はアクセス解析のスニペット]({{ '/cb-docs/docs/add-more/analytics/' | relative_url }})が埋め込まれます。最終的な公開時までアクセス解析の追加を待つことで、テスト中のアクセスが誤って集計されるのを防ぎます。

環境の指定は、`JEKYLL_ENV=production bundle exec jekyll build` のように Jekyll コマンドの前に付け加えます。
これを簡単に行えるように、CollectionBuilder では代わりとなる `rake deploy` コマンドを用意しています。
これは、GitHub Pages の自動ビルドでも使われている環境です。
