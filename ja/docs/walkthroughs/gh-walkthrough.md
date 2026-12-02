---
title: GH ウォークスルー
parent: ウォークスルー
nav_order: 2
lazyload: true
---

# CollectionBuilder-GH ウォークスルー

このウォークスルーでは、アイダホ大学の [Psychiana Digital Collection](https://www.lib.uidaho.edu/digital/psychiana/) のデモ用メタデータ、**CollectionBuilder-GH テンプレート**、および **GitHub Pages** を使って、デジタルコレクションの例を作成する手順を説明します。

{:.alert .alert-blue}
**動画版について:** このウォークスルーを動画で進めたい場合は、[YouTube 再生リスト](https://www.youtube.com/playlist?list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H)をご覧いただくか、以下の各手順にリンクされている動画版をクリックしてください。

{:.alert .alert-yellow}
**注:** このウォークスルーではお使いのコンピュータにソフトウェアをインストールする必要はありませんが、無料の GitHub アカウントを作成する必要があります。

## 1. GitHub アカウントを作成する [(動画版)](https://www.youtube.com/watch?v=M5rvu_3GtIQ&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=1&ab_channel=CollectionBuilder){:.text-small}

- アカウントをお持ちでない場合は、[GitHub](https://www.github.com) にアクセスし、**Sign up**（サインアップ）ボタンをクリックしてください。CollectionBuilder を使うために有料アカウントは必要ありません。サインアップ後、メールを確認してアカウントを認証してください。

## 2. 新しいリポジトリを作成する [(動画版)](https://www.youtube.com/watch?v=R0Z5Ed-xhj4&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=2&ab_channel=CollectionBuilder){:.text-small}

- GitHub アカウントにログインし、[**collectionbuilder-gh リポジトリのページ**](https://github.com/CollectionBuilder/collectionbuilder-gh)にアクセスします。

- 緑色の **Use this template**（このテンプレートを使う）ボタンをクリックし、ドロップダウンの **Create a new repository**（新しいリポジトリを作成）をクリックします。

{% include feature/image.html img="use-template.gif" alt="Use this template ボタンをクリックし、Create a new repository を選ぶ操作" border=true width="80%" %}

- リポジトリの設定は **Public**（公開）のままにします。リポジトリ名を入力し（スペースや記号を含まない小文字の名前、例: **psychiana-demo**）、**Create repository from template**（テンプレートからリポジトリを作成）をクリックします。

{% include feature/image.html img="create-repository.gif" alt="リポジトリ名を入力し、Create repository from template ボタンをクリックする操作" border=true width="80%" %}

## 3. アップロードするメタデータを準備する [(動画版)](https://www.youtube.com/watch?v=5Iu_lods2Ts&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=3&ab_channel=CollectionBuilder){:.text-small}

- デモ用メタデータの [**Google Sheets**](https://docs.google.com/spreadsheets/d/1x48Te3duPAxh53foEihQVKTfCKUjaCCbH7TrMMd_yU4/copy) のコピーを作成します。

- **File**（ファイル）→ **Download**（ダウンロード）→ **Comma Separated Values (.csv)**（カンマ区切り値 (.csv)）の順にクリックして、スプレッドシートを CSV ファイルとしてダウンロードします。

{% include feature/image.html img="download-metadata.gif" alt="Google Sheets を CSV ファイルとしてダウンロードする操作" border=true width="80%" %}

- コンピュータ上で CSV ファイルの場所を確認します（通常はダウンロードフォルダにあります）。

{:.alert .alert-red}
**警告:** Microsoft Excel によって UTF-8 エンコーディングが崩れるのを防ぐため、CSV ファイルは開かないでください。**Excel では CollectionBuilder で使える CSV を正しく書き出せません。**

- **CSV ファイルを開かずに**、すべて小文字でスペースや特殊文字を含まないファイル名に変更します（例: **psychiana-demo.csv**）。

## 4. メタデータファイルをアップロードする [(動画版)](https://www.youtube.com/watch?v=KVTnTJWzetA&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=5&ab_channel=CollectionBuilder){:.text-small}



- GitHub.com 上にある自分のリポジトリのトップページで、**"_data"** フォルダをクリックします。

- 次に **Add file**（ファイルを追加）ボタンをクリックし、**Upload files**（ファイルをアップロード）を選びます。

{% include feature/image.html img="upload-metadata.gif" alt="Add file ボタンをクリックし、Upload files を選ぶ操作" border=true width="80%" %}

- **Choose your files**（ファイルを選択）をクリックして、メタデータの CSV ファイルがある場所（通常はダウンロードフォルダ）へ移動し、ファイルを選択します。Enter キーを押してアップロードを開始します。

- 下へスクロールして **Commit changes**（変更をコミット）欄に、行った作業を説明する短いコミットメッセージ（例: Add demo metadata）を入力し、緑色の **Commit changes** ボタンをクリックします。

{:.alert .alert-blue}
独自のメタデータの作成・更新・アップロード方法を知りたい場合は、[**CollectionBuilder-GH メタデータドキュメント**](/ja/docs/metadata/gh_metadata/)をご覧ください。

## 5. オブジェクト（資料のファイル）をアップロードする [(動画版)](https://www.youtube.com/watch?v=Pzy0wOao0rg&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=6&ab_channel=CollectionBuilder){:.text-small}

- [**demo-objects.zip**](https://www.lib.uidaho.edu/collectionbuilder/demo-objects.zip) ファイルをダウンロードします（画像ファイル、PDF、mp3 が含まれています）。

- このファイルをダブルクリックして解凍します。

- リポジトリのトップページで **"objects"** フォルダをクリックし、解凍した demo-objects フォルダを開いて、一覧をマウスでドラッグして追加するオブジェクトをすべて選択します。Enter キーを押してアップロードを開始します。

{:.alert .alert-red}
**警告:** demo-objects.zip ファイルをそのままアップロードするのではなく、必ず demo-objects フォルダの中にあるすべてのオブジェクトファイルを選択してください。

- コミットメッセージ（例: Add collection objects）を入力し、変更をコミットします。

## 6. サイトの設定を行う [(動画版)](https://www.youtube.com/watch?v=aO7wY-L0iQQ&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=7&ab_channel=CollectionBuilder){:.text-small}

- リポジトリのトップページで **"_config.yml"** ファイルをクリックします。

- 編集ボタン（鉛筆アイコン）をクリックしてファイルを編集します。

{% include feature/image.html img="edit-file.gif" alt="鉛筆アイコンをクリックしてファイルを編集する操作" border=true width="80%" %}

- **SITE SETTINGS** セクションにある `title` の仮テキストを、お好みのタイトルに書き換えます。

例:

```yaml
title: Psychiana Demo Collection
``` 

- **任意:** `tagline`、`description`、`author` も新しく書き換えます。

- **COLLECTION SETTINGS** セクションにある `metadata` の仮テキストを、アップロードしたメタデータファイルのファイル名に書き換えます（**_CSV の拡張子は付けません_**）。

例:

```yaml
metadata: psychiana-demo
``` 

- コミットメッセージ（例: Update site settings）を入力し、変更をコミットします。

## 7. サイトを生成する [(動画版)](https://www.youtube.com/watch?v=t-OJa3KBfng&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=8&ab_channel=CollectionBuilder){:.text-small}

- リポジトリのトップページの右上にある **Settings**（設定）タブをクリックし、左側のメニューから **Pages** をクリックします。

{% include feature/image.html img="GHpages.gif" alt="Settings をクリックし、Pages を選ぶ操作" border=true width="80%" %}

- **Source**（ソース）の下のドロップダウンは、**Deploy from a branch**（ブランチからデプロイ）のままにします。

- ドロップダウンを使って **“none”** から **“main”** に変更します（フォルダの選択は **“/root”** のままにします）。その後、**Save**（保存）ボタンをクリックします。

{% include feature/image.html img="generate-site.gif" alt="GitHub Pages サイトを生成する操作" border=true width="80%" %}

サイトが公開されるまで数分かかります。サイトが現在ビルド中であることを示すメッセージが表示されます。

{% include feature/image.html img="site-build.png" alt="「Your GitHub pages site is currently being built from the main branch.」と表示されたスクリーンショット" border=true width="80%" %}

少し待ってからページを再読み込みします。ビルドが成功すると、公開されたサイトの URL を知らせる通知が表示されます。URL は **https://username.github.io/repository-name** の形式になります。

{% include feature/image.html img="live-site.png" alt="「Your site is live at https://juliastone0729.github.io/psychiana-demo/.」と表示されたスクリーンショット" border=true width="80%" %}

この URL にアクセスすると、公開中のサイトへの変更を確認できます。コミットした変更が完了したかを確認するには、リポジトリのトップページの Code セクションで、_オレンジ色の点_ ではなく _緑色のチェックマーク_ が表示されているかを確認してください。

**ヒント:** 変更を表示するには、コレクションのサイトを再読み込みする必要がある場合があります。

## 8. メイン画像を追加する [(動画版)](https://www.youtube.com/watch?v=8b8UxgOQoLk&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=9&ab_channel=CollectionBuilder){:.text-small}

- リポジトリのトップページで **"_data"** フォルダをクリックし、次に **"theme.yml"** ファイルをクリックします。

- **HOME PAGE** セクションにある `objectid` の仮テキストを、トップページ上部の画像として表示したいコレクション内の画像の `objectid` に書き換えます。

例:

```yaml
featured-image: psychiana005
```

公開中のサイトにアクセスし、一覧ページを使ってメイン画像の候補を見てみましょう。

{% include feature/image.html img="browse-items.gif" alt="サイトのナビゲーションバーで一覧ページを選ぶ操作" border=true width="80%" %}

画像の `objectid` を調べるには、画像のタイトルをクリックし、資料のページの URL の末尾を確認します。URL の **id=** の後ろに `objectid` が含まれています。

{% include feature/image.html img="find-objectid.gif" alt="資料をクリックし、URL 内の object ID を選択する操作" border=true width="80%" %}

例:

URL が https://juliastone0729.github.io/psychiana-demo/item.html?id=**psychiana005** の場合、`objectid` は **psychiana005** です。

**ヒント:** できれば大きめの横長の画像を選ぶのがおすすめです。

- メイン画像を更新したら、コミットメッセージ（例: Add featured image）を入力して変更をコミットします。サイトの URL にアクセスして変更を確認してください。

## 9. 「このサイトについて」のページを編集する [(動画版)](https://www.youtube.com/watch?v=tOOoSHIQ2RY&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=10&ab_channel=CollectionBuilder){:.text-small}

- リポジトリのトップページで **"pages"** フォルダをクリックし、次に **"about.md"** ファイルをクリックします。

- [Markdown](/ja/docs/glossary/#markdown) を使ってこのページに文章を書いてみます。

- **任意:** [Feature Includes Bonanza ページ](https://collectionbuilder.github.io/collectionbuilder-gh/feature_options.html)にある機能部品（feature includes）のコード例を使って練習してみましょう。

- 「このサイトについて」のページの編集が終わったら、コミットメッセージ（例: Edit About page）を入力して変更をコミットします。サイトの URL にアクセスして変更を確認してください。

## 10. 次のステップを探る [(動画版)](https://www.youtube.com/watch?v=pBMB3HXE1ek&list=PLt9zT3xACQo7q72AfphJzH41OiPcZrF4H&index=11&ab_channel=CollectionBuilder){:.text-small}

コレクションのサイトが完成しました！さらに **カスタマイズ設定** を試すには、次のようなステップがあります。

- [テーマの設定をカスタマイズする](/ja/docs/theme/)
- [ページを設定する](/ja/docs/customization/)
- [ページを追加する](/ja/docs/pages/add_page/)

さらに **応用的な設定** に進みたい場合は、以下もご覧ください。
- [TimelineJS の機能を取り込む](/ja/docs/add-more/timelinejs/)
- [新しいクラウドページを作成する](/ja/docs/add-more/cloudpage/)
- [その他の応用的なカスタマイズ設定](/ja/docs/add-more/)

{:.alert .alert-blue}
自分だけのオリジナルなデジタルコレクションのサイトを作るには、[独自のメタデータファイルを作成](/ja/docs/metadata/gh_metadata/)したあと、ここまでの手順をもう一度実行してください。
