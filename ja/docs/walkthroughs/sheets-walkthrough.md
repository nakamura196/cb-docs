---
title: Sheets ウォークスルー
parent: ウォークスルー
nav_order: 1
lazyload: true
---

# SHEETS ウォークスルー: Part 1

このウォークスルーの前半では、CollectionBuilder-Sheets に組み込まれている開発モードを使い、デジタルコレクションサイトの試作版を作成・テスト・共有する手順を紹介します。

このパートでは、アイダホ大学の [Carleton Watkins Mine Interiors Collection](https://www.lib.uidaho.edu/digital/watkins/) のデモのメタデータと、[CollectionBuilder-Sheets の既定のテンプレートサイト](https://collectionbuilder.github.io/collectionbuilder-sheets/)を使用します。

**試作はすでに終わっていますか？** CollectionBuilder-Sheets を使って、継続的な共同作業用のサイトや恒久的なコレクションサイトを公開する準備ができている場合は、このウォークスルーの [Part 2](#sheets-walkthrough-part-2) に進んでください。

{:.alert .alert-yellow}
**注意:** このウォークスルーではお使いのコンピュータにソフトウェアをインストールする必要はありませんが、無料の GitHub アカウントを作成する必要があります。

## 1. デモのメタデータのコピーを作成する

- あらかじめ用意されたデモのメタデータが入った Google Sheets のコピーを作成します: [Watkins Digital Collection Metadata](https://docs.google.com/spreadsheets/d/1uXM0_fV7fHm9UX2QAI4bP2VY7ThXdpC-UYqf_p9pNcY/copy)

## 2. Google Sheets をウェブに公開する
{: id="2-publish-your-google-sheet-to-the-web" }

- Google Sheets で、メタデータがスプレッドシート内の最初のシート（既定の名前は **Sheet1**）になっていることを確認します。デモのメタデータでは、シート名は **watkins_cbdemo** になっています。必要に応じてタブをドラッグして並べ替えることができます。

- **File**（ファイル） → **Share**（共有） → **Publish to web**（ウェブに公開）をクリックして、スプレッドシートをウェブに公開します。

{% include feature/image.html img="publish-sheet-web.gif" alt="Google Sheets をオンラインで公開するために、File、Share、Publish to web の順にクリックする様子" border=true width="80%" %}

- 表示されたダイアログの **Link**（リンク）タブにあるドロップダウンから **Entire Document**（ドキュメント全体）と **Comma-separated values (.csv)**（カンマ区切り値 (.csv)）を選択し、**Publish**（公開）ボタンをクリックします。

- _「Are you sure you want to publish this selection?（この選択範囲を公開してもよろしいですか？）」_ という確認メッセージが表示されることがあります。このメッセージが表示されたら、OK を選択します。

{% include feature/image.html img="publish-button-sheets.gif" alt="ドロップダウンから Entire Document と Comma-separated values を選び、Publish ボタンをクリックする様子" border=true width="80%" %}

- これにより、公開された CSV への共有リンクが次のように生成されます:

`https://docs.google.com/spreadsheets/d/e/2PACX-1vRJhe6UcNZXItEtHlxQFOaHBBD2SDU8nyNOAROtcLWLrl83sYaCNBNYHOvhM_xZ7SVnnOrjCzo6U5_o/pub?output=csv`

- リンクの末尾が **output=csv** になっており、メタデータが CSV 形式でウェブに公開されていることを示しています。

- 共有リンクをコピーします（このリンクは次のステップで使います）。

- **Automatically republish when changes are made**（変更が加えられたときに自動的に再公開する）のチェックボックスはオンのままにしておきます。

{:.alert .alert-blue}
**Google Sheets の公開を停止する:** **Published content & settings**（公開コンテンツと設定）をクリックし、**Stop publishing**（公開を停止）ボタンを押すことで、いつでもシートのウェブ公開を停止できます。

## 3. 試作サイトを設定する
{: id="3-set-up-your-prototype-site" }

- [CollectionBuilder-Sheets の既定のテンプレートサイト](https://collectionbuilder.github.io/collectionbuilder-sheets/)を開きます。この設定用サイトは、メタデータがデジタルコレクションサイトとしてどのように表示されるかを試すのに便利なツールです。

- **Use Metadata CSV Link (e.g. Google Sheet)**（メタデータ CSV のリンクを使う）をクリックし、[ステップ 2](#2-publish-your-google-sheet-to-the-web) で取得した共有リンクを貼り付けて、**Submit**（送信）をクリックします。

{% include feature/image.html img="submit-csv-sheets.gif" alt="Use Metadata CSV Link の入力欄に Google Sheets の共有リンクを貼り付ける様子" border=true width="80%" %}

- これで、Watkins Digital Collection のオブジェクト（資料のファイル）とメタデータが表示された試作サイトが開きます。**次のステップで使うため、このサイトは別のタブで開いたままにしておいてください。**

{% include feature/image.html img="sheets-site-populated.gif" alt="Watkins のメタデータが表示された試作サイトのトップページを下にスクロールする様子" border=true width="80%" %}



{:.alert .alert-yellow}
**重要:** 試作サイトでオブジェクトを表示するには、ファイルがウェブ上の外部からアクセスできる場所にある必要があります（例: 所属機関のサーバ、または [Digital Ocean](https://www.digitalocean.com/products/spaces) や [Reclaim Hosting](https://reclaimhosting.com/) などのサービスで公開する）。[GitHub Pages を使って無料でファイルを公開する](https://medium.com/@jeftachibiya360/how-to-host-images-for-your-website-on-github-a98d917284c5)こともできます。<br><br>オブジェクトへの外部リンクは、メタデータのスプレッドシートの filename 列に記載します。外部の資料ファイルについて詳しくは、[メタデータのドキュメント](/ja/docs/metadata/gh_metadata/#filename)をご覧ください。

## 4. メタデータの変更をリアルタイムで確認する
{: id="4-view-live-changes-to-your-metadata" }

- [ステップ 2](#2-publish-your-google-sheet-to-the-web) でウェブに公開したメタデータのスプレッドシートで、`objectid` が "watkins0" の行の description セルに「This is a test change」と追記します。

{% include feature/image.html img="edit-cell.gif" alt="Google Sheets の description セルに「This is a test change」と入力する様子" border=true width="80%" %}

- このオブジェクトの新しい description は次のようになります: "Anaconda Mine 1000 level East. Wealth of ore 45 ft. This is a test change."

- [ステップ 3](#3-set-up-your-prototype-site) で作成した試作サイトに戻ります。

- 上部のナビゲーションメニューにある **Browse**（一覧）をクリックします。

- **Browse Items**（資料の一覧）の下にある空の入力欄に "Anaconda Mine 1000 ft. level East [no. 1163]" と入力し、表示された結果をクリックします。

{% include feature/image.html img="find-item-sheets.gif" alt="資料を検索して検索結果をクリックする様子" border=true width="80%" %}

- "Anaconda Mine 1000 ft. level East [no. 1163]" の資料のページが開いたら、画面右上の **Refresh metadata**（メタデータを更新）をクリックします。description の項目に「This is a test change」という文が表示されるはずです。

{% include feature/image.html img="test-change-sheets.gif" alt="Refresh metadata をクリックすると description 項目に新しいテキストが表示される様子" border=true width="80%" %}

- メタデータのシートを編集し、**Refresh metadata** を使って変更をリアルタイムで確認する練習ができます。

{:.alert .alert-yellow}
**注意:** メタデータの編集内容がすぐに反映されない場合があります。データを保存しているサーバの更新に 1〜2 分ほどかかることがあります。

## 5. URL でテストサイトを共有する

- テストサイトを他の人と共有するには、CB-Sheets の既定のテンプレートサイトの URL の末尾に、"csv" オプションとしてメタデータの完全なリンクを次のように付け加えます:
https://collectionbuilder.github.io/collectionbuilder-sheets/?csv=**メタデータの URL をここに入れる**

例:

[https://collectionbuilder.github.io/collectionbuilder-sheets/?csv=**https://docs.google.com/spreadsheets/d/e/2PACX-1vRJhe6UcNZXItEtHlxQFOaHBBD2SDU8nyNOAROtcLWLrl83sYaCNBNYHOvhM_xZ7SVnnOrjCzo6U5_o/pub?output=csv**](https://collectionbuilder.github.io/collectionbuilder-sheets/?csv=https://docs.google.com/spreadsheets/d/e/2PACX-1vRJhe6UcNZXItEtHlxQFOaHBBD2SDU8nyNOAROtcLWLrl83sYaCNBNYHOvhM_xZ7SVnnOrjCzo6U5_o/pub?output=csv)

{:.alert .alert-red}
**警告:** メタデータの URL に & 記号（追加のクエリ文字列パラメータ）を含めることはできません。URL に '&' 記号が含まれていると、読み込みに失敗します。

- このリンクと作業用メタデータのスプレッドシートへのリンクを共同作業者に共有すれば、相手もメタデータを変更しながらサイトのテストを続けられます。
この試作サイトは、プロジェクトの開発やテストの段階に適しています。

- CollectionBuilder-Sheets を使って恒久的なデジタルコレクションサイトを公開するには、ウォークスルーの Part 2 へ進んでください。

<hr>

# SHEETS ウォークスルー: Part 2
{: id="sheets-walkthrough-part-2" }

このウォークスルーの後半では、継続的な共同作業用のサイトや恒久的なコレクションサイトを公開する手順を紹介します。コレクションの設定に公開済みの Google Sheets を連携させて変更をリアルタイムで確認する方法や、恒久的なコレクションサイトを公開するために CSV ファイルを assets フォルダに追加する方法を学びます。

このパートでは、アイダホ大学の [Carleton Watkins Mine Interiors Collection](https://www.lib.uidaho.edu/digital/watkins/) のデモのメタデータ、**CollectionBuilder-Sheets テンプレート**、および **GitHub Pages** を使用します。

## 6. GitHub アカウントを作成する [(動画版)](https://www.youtube.com/watch?v=M5rvu_3GtIQ&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=1&ab_channel=CollectionBuilder){:.text-small}

- アカウントをお持ちでない場合は、[GitHub](https://www.github.com) にアクセスして **Sign up**（新規登録）ボタンをクリックします。CollectionBuilder の利用に有料アカウントは不要です。登録後、メールを確認してアカウントの認証を行ってください。

## 7. 新しいリポジトリを作成する

- GitHub アカウントにログインしていることを確認したら、[cb-sheets のリポジトリページ](https://github.com/CollectionBuilder/collectionbuilder-sheets)を開きます。

- 緑色の **Use this template**（このテンプレートを使う）ボタンをクリックし、ドロップダウンから **Create a new repository**（新しいリポジトリを作成）を選択します。

{% include feature/image.html img="create-sheets-repo.gif" alt="Use this template をクリックし、Create a new repository を選択する様子" border=true width="80%" %}

- リポジトリは **Public**（公開）のままにします。リポジトリ名（スペースや特殊な文字を含まない小文字の名前、例: **watkins-demo**）を入力し、**Create repository**（リポジトリを作成）ボタンをクリックします。

{% include feature/image.html img="generate-sheets-repo.gif" alt="リポジトリ名を入力し、Public を選んで Create repository ボタンをクリックする様子" border=true width="80%" %}

## 8. リポジトリにオブジェクトを直接追加する _（必要な場合）_

{:.alert .alert-yellow}
**重要！** このウォークスルーのデモのメタデータには、filename 項目に外部オブジェクトへのリンクがすでに含まれているため、**このウォークスルーではオブジェクトファイルをリポジトリに直接追加する必要はありません。**

- ただし、メタデータのスプレッドシートで外部の資料ファイル（所属機関のサーバ、または [Digital Ocean](https://www.digitalocean.com/) や [Reclaim Hosting](https://reclaimhosting.com/) などのサービスで公開しているオブジェクト）にリンクしていない場合は、**"objects"** フォルダにオブジェクトファイルを追加する必要があります。

- リポジトリにオブジェクトを追加するには、リポジトリのトップページを開き、**"objects"** フォルダをクリックします。

- **"objects"** フォルダのページで、**Add file**（ファイルを追加）ボタンをクリックし、**Upload files**（ファイルをアップロード）を選択します。

- **Choose your files**（ファイルを選択）をクリックし、コンピュータ上のオブジェクトファイルがある場所（通常はフォルダ内）を開きます。

- 追加するオブジェクトをすべて選択するには、一覧の最初のオブジェクトファイルをクリックし、`Shift` キーを押しながら下にスクロールして最後のファイルをクリックします。Enter キーを押してアップロードを開始します。

{:.alert .alert-red}
**警告:** zip ファイルをそのまま追加するのではなく、すべてのオブジェクトファイルを選択するようにしてください。

- 下にスクロールして **Commit changes**（変更をコミット）欄に移動し、作業内容を説明する短いコミットメッセージ（例: Add objects）を入力して、緑色の **Commit changes** ボタンをクリックします。

## 9. _config.yml ファイルに Google Sheets をリンクする

{:.alert .alert-green}
**注意:** このステップは、Google Sheets がまだ完成していない継続的な共同作業を行っている場合におすすめです。共同でのメタデータ作業が完了し、より恒久的で安全な方法でサイトを公開する準備ができている場合は、[ステップ 11](#11-add-your-metadata-csv-file-to-the-assets-folder) に進んでください。

- リポジトリのトップページで、**"_config.yml"** ファイルをクリックします。

- 編集ボタン（鉛筆のアイコン）をクリックしてファイルを編集します。

{% include feature/image.html img="edit-file-sheets.gif" alt="鉛筆のアイコンをクリックして _config.yml ファイルを編集する様子" border=true width="80%" %}

- **COLLECTION SETTINGS** セクションの `metadata-csv` の箇所に、公開した Google Sheets などの CSV ファイルの完全な URL を貼り付けます（Google Sheets をウェブに公開する手順を確認したい場合は、[ステップ 2](#2-publish-your-google-sheet-to-the-web) をご覧ください）。

例:

```yaml
metadata-csv: https://docs.google.com/spreadsheets/d/e/2PACX-1vRJhe6UcNZXItEtHlxQFOaHBBD2SDU8nyNOAROtcLWLrl83sYaCNBNYHOvhM_xZ7SVnnOrjCzo6U5_o/pub?output=csv
``` 

- **SITE SETTINGS** セクションの `title` の仮テキストを、お好みのタイトルに書き換えます。

例:

```yaml
title: Watkins Demo Collection
``` 

- **任意:** `tagline`、`description`、`author` も新しく記入します。

- 下にスクロールして **Commit changes** 欄に移動し、作業内容を説明する短いコミットメッセージ（例: Update site settings）を入力して、緑色の **Commit changes** ボタンをクリックします。

## 10. Google Sheets を編集してリアルタイムに変更を確認する

- ウェブに公開したメタデータのスプレッドシートを変更し、公開中のサイト上でその変更を確認できます。

- 手順をもう一度確認したい場合は、[ステップ 4](#4-view-live-changes-to-your-metadata) に戻って、メタデータのシートを編集し **Refresh metadata** で変更をリアルタイムに確認する練習をしてください。

{:.alert .alert-green}
**公開の準備ができたら:** 以下のステップは、共同でのメタデータ作業が完了し、より安全な方法でサイトを公開する準備ができたときの手順です。

## 11. メタデータの CSV ファイルを "assets" フォルダに追加する
{: id="11-add-your-metadata-csv-file-to-the-assets-folder" }

- **File** → **Download**（ダウンロード） → **Comma Separated Values (.csv)**（カンマ区切り値 (.csv)）をクリックして、Google Sheets を .csv ファイルとしてダウンロードします。

{% include feature/image.html img="download-sheets-csv.gif" alt="File、Download、Comma separated values の順にクリックしてメタデータを CSV ファイルとしてダウンロードする様子" border=true width="80%" %}

- コンピュータ上で CSV ファイルの場所を確認します（通常はダウンロードフォルダにあります）。

{:.alert .alert-red}
**警告:** Microsoft Excel によって UTF-8 の文字コードが崩れるのを防ぐため、CSV ファイルは開かないでください。**Excel は CollectionBuilder で使える CSV を正しく書き出すことができません。**

- **CSV ファイルを開かずに**、すべて小文字でスペースや特殊な文字を含まない名前（例: **watkins-demo.csv**）に変更します。

- GitHub.com のリポジトリのトップページで、**"assets"** フォルダをクリックします。

- 次に、**Add file** ボタンをクリックし、**Upload files** を選択します。

{% include feature/image.html img="add-file-sheets.gif" alt="Add file ボタンをクリックして Upload files を選択する様子" border=true width="80%" %}

- **Choose your files** をクリックし、メタデータの CSV がある場所（通常はダウンロードフォルダ）を開いてファイルを選択します。Enter キーを押してアップロードを開始します。

- 下にスクロールして **Commit changes** 欄に移動し、作業内容を説明する短いコミットメッセージ（例: Add metadata file）を入力して、緑色の **Commit changes** ボタンをクリックします。

## 12. サイトの設定を構成する

- **COLLECTION SETTINGS** セクションの `metadata-csv` の箇所に、`/assets/filename.csv` の形式に従って "assets" フォルダ内の CSV への相対パスを記入します。

例:

```yaml
metadata-csv: /assets/watkins-demo.csv
```

- 次に、下にスクロールして **BUILD SETTINGS** セクションに移動します。`development-mode: true` と書かれた行を見つけ、`true` を `false` に書き換えます。これにより、公開中のサイト上でメタデータを変更できる機能が無効になります。

- 下にスクロールして **Commit changes** 欄に移動し、作業内容を説明する短いコミットメッセージ（例: Update site settings）を入力して、緑色の **Commit changes** ボタンをクリックします。

## 13. GitHub Pages を使ってサイトを公開する

{:.alert .alert-green}
**注意:** 以下の手順は、[CB-GH ウォークスルー](/ja/docs/walkthroughs/gh-walkthrough/)の GitHub Pages サイトを公開する手順と同じです。

- リポジトリのトップページで、右上の **Settings**（設定）タブをクリックし、左側のメニューから **Pages**（ページ）をクリックします。

{% include feature/image.html img="settings-pages-sheets.gif" alt="Settings をクリックし、次に Pages をクリックする様子" border=true width="80%" %}

- **Source**（ソース）のドロップダウンは **Deploy from a branch**（ブランチから公開）のままにします。

- ドロップダウンで **“none”** から **“main”** に変更します（フォルダの選択は **“/root”** のままにします）。その後、**Save**（保存）ボタンをクリックします。

{% include feature/image.html img="generate-site.gif" alt="GitHub Pages サイトを生成する様子" border=true width="80%" %}

- サイトが公開されるまで数分かかります。サイトが現在ビルドされていることを示すメッセージが表示されます。

{% include feature/image.html img="site-build.png" alt="「Your GitHub pages site is currently being built from the main branch.」と表示されたスクリーンショット" border=true width="80%" %}

- しばらく待ってからページを再読み込みします。ビルドが成功すると、公開サイトの URL が書かれた通知が表示されます。URL は **https://username.github.io/repository-name** という形式になります。

{% include feature/image.html img="sheets-site-live.png" alt="「Your site is live at https://juliastone0729.github.io/watkins-demo/.」と表示されたスクリーンショット" border=true width="80%" %}

- この URL にアクセスすると、公開サイトへの変更を確認できます。コミットした変更の反映が完了したかどうかを確認するには、リポジトリのトップページの Code セクションで、_オレンジ色の丸_ ではなく _緑色のチェックマーク_ が表示されているかを見てください。

**ヒント:** 変更を表示するには、コレクションサイトを再読み込みする必要がある場合があります。

## 14. 代表画像を追加する

- リポジトリのトップページで **"_data"** フォルダをクリックし、次に **"theme.yml"** ファイルをクリックします。

- **HOME PAGE** セクションで、`objectid` の仮テキストを、トップページの最上部に表示したいコレクション内の画像の `objectid` に書き換えます。

例:

```yaml
featured-image: watkins37
```

- 公開サイトを開き、一覧ページから代表画像の候補を探します。

{% include feature/image.html img="browse-sheets-site.gif" alt="デジタルコレクションサイトで資料を閲覧する様子" border=true width="80%" %}

- 画像の `objectid` を調べるには、画像のタイトルをクリックして、資料のページの URL の末尾を確認します。URL の **id=** の後ろに `objectid` が含まれています。

{% include feature/image.html img="objectid-watkins.gif" alt="資料をクリックして URL 内の objectid を強調表示する様子" border=true width="80%" %}

例:

URL が https://juliastone0729.github.io/watkins-demo/item.html?id=**watkins37** の場合、`objectid` は **watkins37** です。

**ヒント:** 可能であれば、大きめの横長の画像を選ぶのが最適です。

- 代表画像を更新したら、コミットメッセージ（例: Add featured image）を入力して変更をコミットします。サイトの URL を開いて変更を確認してください。

## 15. 「このサイトについて」のページを編集する

- リポジトリのトップページで **"pages"** フォルダをクリックし、次に **"about.md"** ファイルをクリックします。

- [Markdown](/ja/docs/glossary/#markdown) を使ってこのページに文章を書きます。

- **任意:** [機能部品（feature includes）のサンプル集ページ](https://collectionbuilder.github.io/collectionbuilder-gh/feature_options.html)のサンプルコードを使って練習してみましょう。

- 「このサイトについて」のページの編集が終わったら、コミットメッセージ（例: Edit About page）を入力して変更をコミットします。サイトの URL を開いて変更を確認してください。

## 16. 次のステップを探る

コレクションサイトが完成しました！さらに **カスタマイズ設定** を行うには、次のようなステップに進めます:

- [テーマの設定をカスタマイズする](/ja/docs/theme/)
- [ページを設定する](/ja/docs/customization/)
- [ページを追加する](/ja/docs/pages/add_page/)

さらに **応用設定** に取り組みたい場合は、次のような機能も試せます:
- [TimelineJS の機能を取り入れる](/ja/docs/add-more/timelinejs/)
- [新しいクラウドページを作成する](/ja/docs/add-more/cloudpage/)
- [その他の応用的なカスタマイズ設定を見る](/ja/docs/add-more/)

{:.alert .alert-blue}
独自のデジタルコレクションサイトを構築するには、[独自のメタデータファイルを作成した](/ja/docs/metadata/gh_metadata/)あと、同じ手順をもう一度進めてください。
