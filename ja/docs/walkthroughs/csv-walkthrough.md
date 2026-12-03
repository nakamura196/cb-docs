---
title: CSV ウォークスルー
parent: ウォークスルー
nav_order: 3
lazyload: true
---

# CollectionBuilder-CSV ウォークスルー

このウォークスルーでは、アイダホ大学の [Psychiana Digital Collection](https://www.lib.uidaho.edu/digital/psychiana/) の既存デモ用メタデータ、**CollectionBuilder-CSV テンプレート**、および **GitHub Actions** 機能を使って、デジタルコレクションのサンプルを作成する手順を説明します。

{:.alert .alert-red}
**重要な注意：** このウォークスルーを進めるには、無料のオープンソースソフトウェアをパソコンにインストールし、無料の GitHub アカウントを作成する必要があります。

{:.alert .alert-blue}
**動画版について：** 動画を見ながらこのウォークスルーを進めたい場合は、[YouTube の再生リスト](https://www.youtube.com/playlist?list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ)をご覧いただくか、以下の各ステップにある動画版へのリンクをクリックしてください。

## 1. GitHub アカウントを作成する [(動画版)](https://youtu.be/zNp6bqBDRr0?si=z_eiNcrUnvck668i){:.text-small}  

- アカウントをお持ちでない場合は、[GitHub](https://www.github.com) にアクセスし、**Sign up**（新規登録）ボタンをクリックします。CollectionBuilder を使うために有料アカウントは必要ありません。登録後、届いたメールを確認してアカウントの認証を完了してください。

## 2. パソコンにソフトウェアをダウンロードしてインストールする（Git、GitHub Desktop、Visual Studio Code、Ruby、Jekyll、ImageMagick、Ghostscript） [(動画版)](https://www.youtube.com/watch?v=cvYQiJBHo3k&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=1){:.text-small}

- 各無料オープンソースソフトウェアの詳しいインストール手順については、以下のドキュメントへのリンクをクリックして確認してください。

    - [Git をインストールする](/ja/docs/software/git/)
    - [GitHub Desktop をインストールする](/ja/docs/software/git/#using-git-and-guis)
    - [Visual Studio Code (VS Code) をインストールする](/ja/docs/software/texteditor/)
    - [Ruby をインストールする](/ja/docs/software/ruby/)
    - [Jekyll をインストールする](/ja/docs/software/jekyll/)
    - [ImageMagick と Ghostscript をインストールする](/ja/docs/software/optional/#imagemagick-and-ghostscript)（*任意：* オブジェクト（資料のファイル）の派生画像を作成したい場合にのみ必要です）

- ドキュメントでは、よくある問題への対処法をあらかじめまとめるよう努めていますが、それでも解決しない場合は、具体的なキーワード（表示されたエラーメッセージも含めてください）で Google 検索してみてください。 

- それでもソフトウェアのインストールがうまくいかない場合は、お気軽に CollectionBuilder チーム（[collectionbuilder.team@gmail.com](mailto:collectionbuilder.team@gmail.com)）までご連絡ください。

## 3. 新しいリポジトリを作成する [(動画版)](https://www.youtube.com/watch?v=sjwhM7wGNYs&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=2){:.text-small}

- GitHub アカウントにログインしていることを確認したら、[**collectionbuilder-csv リポジトリのページ**](https://github.com/CollectionBuilder/collectionbuilder-csv)にアクセスします。 

- 緑色の **Use this template**（このテンプレートを使う）ボタンをクリックし、ドロップダウンから **Create a new repository**（新しいリポジトリを作成）を選びます。 

{% include feature/image.html img="use-csv-template.gif" alt="Use this template ボタンをクリックし、Create a new repository を選ぶ操作画面" border=true width="80%" %}

- リポジトリの公開設定は **Public**（公開）のままにします。リポジトリ名を入力し（スペースや特殊な記号を使わず小文字で入力します。例：**demo-repository**）、**Create repository from template**（テンプレートからリポジトリを作成）をクリックします。

{% include feature/image.html img="create-repo-csv.gif" alt="リポジトリ名を入力し、Create repository from template ボタンをクリックする操作画面" border=true width="80%" %}

## 4. GitHub Desktop を使ってリポジトリをクローンする [(動画版)](https://www.youtube.com/watch?v=OdHfBF0doN4&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=3){:.text-small}

- 新しく作成したリポジトリのトップページで、緑色の **Code**（コード）ボタンをクリックします。表示されたメニューで **Open with GitHub Desktop**（GitHub Desktop で開く）ボタンをクリックします。すると、パソコン上の GitHub Desktop が起動します。

{% include feature/image.html img="clone-launch-repo.gif" alt="Code ドロップダウンをクリックし、Open with GitHub Desktop ボタンをクリックする操作画面" border=true width="80%" %}

- GitHub Desktop が、クローンするリポジトリの保存先パスの確認を求めます。青い **Clone**（クローン）ボタンをクリックすると、パソコン上にリポジトリ名と同じ名前の新しいフォルダが作られ、GitHub からリポジトリの中身がクローンされます。 

{% include feature/image.html img="clone-demo.gif" alt="GitHub Desktop の Clone ボタンをクリックして GitHub からリポジトリをクローンする操作画面" border=true width="80%" %}

- **注意：** リポジトリはファイルをまとめたフォルダなのでどこに保存しても構いませんが、パソコン上の既定の保存場所（documents/GitHub）を使うことをおすすめします。

{:.alert .alert-green}
**Fetch、Pull、Push の簡単な説明：** GitHub Desktop の右上では、Fetch origin（origin から取得）、Pull origin（origin から取り込む）、Push origin（origin へ送信）を実行できます。これらのコマンドをクリックすると、Git を使って変更をプッシュしたりプルしたりして、手元のリポジトリと GitHub 上のリポジトリを同期できます。 

- **覚えておきたいこと：** 複数のパソコンで作業する場合や、他の人と共同作業する場合は、作業を始める前に必ず GitHub から変更をフェッチ（Fetch）およびプル（Pull）してください。

{% include feature/image.html img="fetch-pull-gh-desktop.gif" alt="GitHub Desktop で Fetch origin ボタンをクリックし、続けて Pull origin ボタンをクリックする操作画面" border=true width="80%" %}

## 5. GitHub Desktop から VS Code でリポジトリを開く [(動画版)](https://www.youtube.com/watch?v=q4VBBUcwZpY&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=4){:.text-small}

- GitHub Desktop の左上を見て、正しいリポジトリが開かれているか確認します。リポジトリを切り替えるには、**Current Repository**（現在のリポジトリ）ドロップダウンから開きたいリポジトリを選びます。 

- 上部メニューの **Repository**（リポジトリ）をクリックし、**Open in Visual Studio Code**（Visual Studio Code で開く）を選びます。 

{% include feature/image.html img="open-repository-menu.gif" alt="GitHub Desktop で Repository をクリックし、Open in Visual Studio Code を選ぶ操作画面" border=true width="80%" %}

- あるいは、**Open the repository in your external editor**（外部エディタでリポジトリを開く）と書かれた枠の中にある **Open in Visual Studio Code** ボタンをクリックしても開けます。

{% include feature/image.html img="open-vs-code.gif" alt="GitHub Desktop で Open in Visual Studio Code ボタンをクリックして VS Code を起動する操作画面" border=true width="80%" %}

## 6. 必要に応じてオブジェクトをリポジトリに直接追加する [(動画版)](https://www.youtube.com/watch?v=xgSnRN4aT9Q&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=5){:.text-small}

{:.alert .alert-red}
**重要：** このウォークスルーで使うデモ用メタデータには、`object_location`、`image_small`、`image_thumb` の各項目に外部のオブジェクト（画像ファイル、PDF、MP3 など）へのリンクがすでに入っているため、**VS Code でリポジトリにオブジェクトファイルを直接追加する必要はありません。**

- デモ用メタデータを使ってすぐにコレクションのサイトを作り始めたい場合は、このウォークスルーの[ステップ 7 に進んでください](/ja/docs/walkthroughs/csv-walkthrough/#7-prepare-your-metadata-for-upload)。

- **オブジェクトファイルをリポジトリに直接追加する方法を知りたい場合：** [オブジェクトの派生画像ウォークスルー](/ja/docs/walkthroughs/derivatives-walkthrough/)をご覧ください。このウォークスルーでは、CollectionBuilder-CSV に組み込まれた rake タスクを使ってサムネイル（thumb）や縮小版（small）の派生画像を生成する方法や、それらの派生画像をメタデータのスプレッドシートに反映する方法も解説しています。

- **object_location** 項目の詳しい説明については、オブジェクトの正しいファイルパスや URL の指定方法を解説している[オブジェクトの置き場所の項目に関するドキュメント](/ja/docs/metadata/csv_metadata/#object-location-fields)をご覧ください。

## 7. アップロード用のメタデータを準備する [(動画版)](https://www.youtube.com/watch?v=qG-7WtUtR4A&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=6){:.text-small}
{: id="7-prepare-your-metadata-for-upload" }

- あらかじめ用意されたデモ用メタデータの Google Sheets をコピーします：[Psychiana Digital Collection メタデータ](https://docs.google.com/spreadsheets/d/1U_DAC_YW_ryoJ2Ub6gEqxMXh3Y6xrDUIUbKjFqhBTsM/copy)

- **File**（ファイル） → **Download**（ダウンロード） → **Comma Separated Values (.csv)**（カンマ区切り値 (.csv)）の順にクリックし、スプレッドシートを .csv ファイルとしてダウンロードします。

{% include feature/image.html img="download-csv-metadata.gif" alt="Google Sheets で File、Download、Comma Separated Values を順にクリックしてメタデータを CSV ファイルとしてダウンロードする操作画面" border=true width="80%" %}

- パソコンの「ダウンロード」フォルダに保存されたファイルを見つけます。 

{:.alert .alert-red}
**警告：** Microsoft Excel が UTF-8 の文字エンコーディングを壊してしまう問題を防ぐため、ダウンロードした CSV ファイルは開かないでください。Excel では CollectionBuilder 用の CSV を正しく書き出せません。とても厄介ですが、ご注意ください。

- ファイルを開かずに、すべて小文字でスペースや特殊記号を含まない名前に変更します。例：**"demo-repository.csv"**

## 8. メタデータファイルをアップロードする [(動画版)](https://www.youtube.com/watch?v=u9WEx_nOBtM&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=7){:.text-small}

- VS Code で **"_data"** フォルダをクリックします。

{% include feature/image.html img="open-data-folder-vscode.gif" alt="Visual Studio Code で _data フォルダをクリックして展開する操作画面" border=true width="80%" %}

- 保存したメタデータの CSV ファイルがある場所（通常は「ダウンロード」フォルダかデスクトップ）を開き、ファイルを選択します。

- そのファイルを VS Code 上の **"_data"** フォルダにドラッグします。

{% include feature/image.html img="drag-metadata.gif" alt="メタデータファイルをクリックして Visual Studio Code の _data フォルダへドラッグする操作画面" border=true width="80%" %}

- **注意：** VS Code の左側にあるフォルダやファイルは、パソコン上の通常のフォルダやファイルと同じように扱えるため、自由にファイルをドラッグして移動できます。

## 9. VS Code を使って変更をコミットする [(動画版)](https://www.youtube.com/watch?v=h8mt9i6JoEI&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=8){:.text-small}
{: id="9-commit-your-changes-using-visual-studio-code" }

- VS Code の左側にある **Source Control**（ソース管理）アイコン（ネットワークのような形のアイコン）をクリックするか、Ctrl + Shift + G を押します。

{% include feature/image.html img="click-source-control.gif" alt="Visual Studio Code で Source Control アイコンをクリックする操作画面" border=true width="80%" %}

- 変更されたファイルは **Changes**（変更）の下に一覧表示されます。ファイル名にカーソルを合わせてプラス（+）アイコンをクリックすると個別のファイルを追加でき、**Changes** の横にカーソルを合わせてプラスアイコンをクリックするとすべてまとめて追加できます。追加されたファイルは **Staged Changes**（ステージングされた変更）という新しい一覧に移り、コミットできる状態になります。

{:.alert .alert-blue}
**ヒント：** VS Code のアイコンにカーソルを合わせると、そのアイコンの役割がポップアップで表示されます。

- 上部にある **Message**（メッセージ）と書かれたテキストボックスをクリックします。そこに**コミットメッセージ**を入力します（例：Add metadata）。

- メッセージ欄の下にある青い **Commit**（コミット）ボタンをクリックして変更をコミットします。

{% include feature/image.html img="commit-csv.gif" alt="Visual Studio Code でプラスアイコンをクリックして変更をステージングし、コミットメッセージを入力して Commit ボタンを押す操作画面" border=true width="80%" %}

## 10. _config.yml ファイルでサイトの設定を行う [(動画版)](https://www.youtube.com/watch?v=9K52tsTQq0o&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=9){:.text-small}

- VS Code で **"_config.yml"** ファイルをクリックします。

- **COLLECTION SETTINGS** セクションにある `metadata` の仮のテキストを、アップロードしたメタデータファイルのファイル名に書き換えます（**_拡張子 .csv は付けません_**）。 

例：

```yaml
metadata: demo-repository
``` 

{% include feature/image.html img="change-metadata-file.gif" alt="Visual Studio Code で metadata の仮のテキストをメタデータファイルのファイル名に書き換える操作画面" border=true width="80%" %}

- **SITE SETTINGS** セクションにある `title` の仮のテキストを、お好みのタイトルに書き換えます。 

例：

```yaml
title: Demo Repository
``` 

{% include feature/image.html img="change-title.gif" alt="Visual Studio Code で title の仮のテキストをサイトのタイトルに書き換える操作画面" border=true width="80%" %}

- **任意：** 新しい `tagline`、`description`、`author` も入力できます。

{:.alert .alert-blue}
**注意：** **_config.yml** ファイルの詳細や、このファイルで変更できるサイト設定については、[サイトの設定ドキュメント](/ja/docs/config/)をご覧ください。

- Ctrl + S を押すか、File（ファイル） → Save（保存）をクリックして変更を保存します。

- [（ステップ 9）](/ja/docs/walkthroughs/csv-walkthrough/#9-commit-your-changes-using-visual-studio-code)と同じ手順で、VS Code から変更をコミットします。コミットメッセージは「Update site settings」のようにします。

## 11. VS Code でターミナルを開く [(動画版)](https://www.youtube.com/watch?v=UH7JVpUZOoU&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=10){:.text-small}

- VS Code の上部メニューバーから **Terminal**（ターミナル）をクリックし、**New Terminal**（新しいターミナル）をクリックしてターミナルを開きます。

{% include feature/image.html img="newterminal.gif" alt="Visual Studio Code で Terminal から New Terminal をクリックして新しいターミナルを開く操作画面" border=true width="80%" %}

## 12. "bundle install" コマンドを実行する（プロジェクトで初めて作業するときのみ必要） [(動画版)](https://www.youtube.com/watch?v=iEsEy3Zf3Vo&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=11){:.text-small}

- あるパソコンの VS Code でプロジェクトを初めて開いたときは、ターミナルに **bundle install** と入力して Enter キーを押します。これにより、手元のパソコンでサイトを生成できるようになります。

- ターミナルのウィンドウにたくさんの文字が表示されます。Bundler のインストールが終わると、ターミナルのプロンプト（末尾がパーセント記号 % の表示）に戻ります。

{% include feature/image.html img="bundle-install.gif" alt="Visual Studio Code のターミナルで bundle install コマンドを実行する操作画面" border=true width="80%" %}

## 13. "bundle exec jekyll serve" コマンドを実行してサイトを生成する [(動画版)](https://www.youtube.com/watch?v=Shqm2Uwk4K8&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=12){:.text-small}

- **bundle exec jekyll serve** コマンドを実行すると、手元のパソコン上で開発用サーバーが起動し、サイトを構成する HTML、CSS、JavaScript のファイルを配信（閲覧可能な状態に）します。これらのファイルは **"_site"** フォルダ内にビルド（および再ビルド）されます。 

{:.alert .alert-blue}
**注意：** 開発用サーバーを起動したあとは、プロジェクトフォルダ内のファイルを変更して保存するたびに、Jekyll がサイトを自動で再ビルドします。jekyll serve コマンドの詳細は、[サイトを生成するドキュメント](/ja/docs/repository/generate/)をご覧ください。

- VS Code のターミナルに **bundle exec jekyll s** と入力し、Enter キーを押します。

- Jekyll からのメッセージがいくつか表示され、その中に **Server address:** に続けて URL が表示されます。サーバーアドレスは通常、**http://127.0.0.1:4000/** で始まります。

{% include feature/image.html img="bundle-exec-jekyll-s.gif" alt="Visual Studio Code のターミナルで bundle exec jekyll serve コマンドを実行する操作画面" border=true width="80%" %}

- **Ctrl / Command** キーを押しながらサーバーアドレスのリンクをクリックしてブラウザでサイトを開くか、URL をコピーしてブラウザに貼り付けます。

{% include feature/image.html img="open-csv-site.gif" alt="Visual Studio Code でサーバーアドレスのリンクをクリックしてブラウザでサイトを開く操作画面" border=true width="80%" %}

- サーバーを起動したあとにファイルを変更して保存すると、サイトを何秒で再ビルドしたかがターミナルに表示されます。 

- **重要な注意：** **"_config.yml"** ファイルを変更した場合、そのファイルは開発用サイトを最初にビルドするときしか読み込まれないため、サーバーを再起動するまで変更は反映されません。 

- ビルドをやり直すには、Ctrl + C で現在のセッションを終了してから、もう一度ターミナルで **bundle exec jekyll s** コマンドを実行します（**便利なコツ：** ターミナルで上矢印キーを押すと、直前に入力したコマンドを自動で再入力できます）。準備ができたらサーバーアドレスをクリックすると、変更が反映されています。

- Jekyll のセッションを終了したいときは、ターミナルで Ctrl + C を入力します。これでサーバーが停止します。

## 14. トップページの注目画像を追加する [(動画版)](https://www.youtube.com/watch?v=nZcBduxKLTM&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=13){:.text-small}

- サイトを開き、一覧ページ（Browse）からトップページの注目画像（featured image）にしたい候補を探します。

{% include feature/image.html img="browse-images-csv.gif" alt="Browse ボタンをクリックしてコレクションの画像を見て回る操作画面" border=true width="80%" %}

- 画像の `objectid` を調べるには、画像のタイトルをクリックして、資料のページの URL の末尾を確認します。URL の **/items/** のあとに続く部分が `objectid` です。 

例：

URL が http://127.0.0.1:4000/items/**psychiana005**.html の場合、`objectid` は **psychiana005** です。

{% include feature/image.html img="find-objectid-csv.gif" alt="資料のページの URL 末尾にある objectid を選択して確認する操作画面" border=true width="80%" %}

{:.alert .alert-blue}
**ヒント：** できれば大きめの横長の画像を選ぶのがおすすめです。

- VS Code で **"_data"** フォルダをクリックし、次に **"theme.yml"** ファイルをクリックします。

- **HOME PAGE** セクションにある `objectid` の仮のテキストを、トップページの最上部に表示したいコレクション内の画像の `objectid` に書き換えます。 

例：

```yaml
featured-image: psychiana005
```

{% include feature/image.html img="featured-image-csv.gif" alt="Visual Studio Code で theme.yml ファイルの注目画像を更新する操作画面" border=true width="80%" %}

- Ctrl + S を押すか、File → Save をクリックして変更を保存します。

- 注目画像を更新したら、コミットメッセージ（例：Add featured image）を書き、[（ステップ 9）](/ja/docs/walkthroughs/csv-walkthrough/#9-commit-your-changes-using-visual-studio-code)の手順に従って変更をコミットします。 

- ブラウザのウィンドウでサイトを再読み込みし、変更を確認します。 

{% include feature/image.html img="refresh-site.gif" alt="サイトを再読み込みして新しいトップページの注目画像を確認する操作画面" border=true width="80%" %}

{:.alert .alert-green}
**カスタマイズの設定をもっと知りたい場合は：** **theme.yml** ファイルを編集してサイトの表示をカスタマイズする方法については、[テーマの設定ドキュメント](/ja/docs/theme/)をご覧ください。さらに詳しいカスタマイズについては、[ページの設定とカスタマイズ](/ja/docs/customization/)、[テーマカラーの設定](/ja/docs/customization/config-theme-colors/)、[カスタム CSS の追加](/ja/docs/add-more/custom-css/)もご覧ください。

## 15. 任意：「このサイトについて」のページを編集する [(動画版)](https://www.youtube.com/watch?v=nCK_cuAz66U&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=14){:.text-small}

- VS Code で **"pages"** フォルダをクリックし、次に **"about.md"** ファイルをクリックします。

- Markdown を使って、このファイルに文章を書いてみてください。 

{:.alert .alert-blue}
**Markdown が初めての方は：** Markdown とは何か、また学習リソースについては、[用語集の Markdown のページ](/ja/docs/glossary/#markdown)をご覧ください。

- [機能部品（feature includes）のサンプルページ（Feature Includes Bonanza）](https://collectionbuilder.github.io/collectionbuilder-gh/feature_options.html)にあるコード例を使って練習してみましょう。

- Ctrl + S を押すか、File → Save をクリックして変更を保存します。

- [（ステップ 9）](/ja/docs/walkthroughs/csv-walkthrough/#9-commit-your-changes-using-visual-studio-code)と同じ手順で、VS Code から変更をコミットします。コミットメッセージは「Update the About page」のようにします。

- ブラウザのウィンドウでサイトを再読み込みし、変更を確認します。 

## 16. GitHub Actions で公開するためのリポジトリの準備をする [(動画版)](https://www.youtube.com/watch?v=3LAtMRoTUx0&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=15){:.text-small}

- このウォークスルーでは、**GitHub Actions** 機能を使った別のビルド方法を設定して、**GitHub Pages** 上でサイトをホスティングします。GitHub Actions を使う前に、このビルド処理に向けてリポジトリを準備する必要があります。

- VS Code で **"_config.yml"** ファイルを開きます。**URL VARIABLES** セクションにある `url` と `baseurl` の値を、次の形式に従って更新します。 

```yaml
URL: https://username.github.io
baseurl: /repository-name
```

例：

```yaml
URL: https://juliastone0729.github.io
baseurl: /demo-repository
``` 

{% include feature/image.html img="change-url-variables.gif" alt="Visual Studio Code で _config.yml ファイルに新しい URL 変数を入力する操作画面" border=true width="80%" %}

- Ctrl + S を押すか、File → Save をクリックして変更を保存します。

- [（ステップ 9）](/ja/docs/walkthroughs/csv-walkthrough/#9-commit-your-changes-using-visual-studio-code)と同じ手順で、VS Code から変更をコミットします。コミットメッセージは「Update URL variables」のようにします。

{:.alert .alert-yellow}
**サイトを公開（デプロイ）する別の方法：** サイトをホスティングするための独自サーバーをお持ちの場合は、Jekyll でサイトをビルドしてから、生成されたファイルをウェブサーバーへ移すこともできます。この方法を使えば、個人や所属機関のウェブサーバー上で CollectionBuilder のサイトを公開できます。詳しくは[サイトのビルドに関するドキュメント](/ja/docs/deploy/build/)をご覧ください。 

## 17. VS Code を使って変更を GitHub にプッシュする [(動画版)](https://www.youtube.com/watch?v=YXLju-mJX-E&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=16){:.text-small}

- 手元でコミットした変更をすべて GitHub にプッシュするには、左側にある **Source Control** アイコン（ネットワークのような形のアイコン）をクリックするか、Ctrl + Shift + G を押します。

- 次に、青い **Sync Changes**（変更の同期）ボタンをクリックします。これで手元の変更が GitHub のリポジトリと同期されます。

{% include feature/image.html img="push-changes.gif" alt="Visual Studio Code で青い Sync Changes ボタンをクリックして GitHub に変更をプッシュする操作画面" border=true width="80%" %}

## 18. GitHub Actions を使ってサイトを公開する [(動画版)](https://www.youtube.com/watch?v=__iuI5-PBpc&list=PLt9zT3xACQo6aLD8ayLFOGp5T_mEw3tMQ&index=17){:.text-small}

- [github.com](https://github.com/) にアクセスし、アカウントにログインします。

- リポジトリのページを開きます。右上にある **Settings**（設定）タブをクリックし、左側のメニューから **Pages**（ページ）をクリックします。

{% include feature/image.html img="settings-then-pages-csv.gif" alt="GitHub で Settings をクリックし、左側のメニューから Pages をクリックする操作画面" border=true width="80%" %}

- **Pages** ページの **Source**（ソース）の下にあるドロップダウンをクリックし、**GitHub Actions** を選びます。

{% include feature/image.html img="github-actions.gif" alt="GitHub で Source ドロップダウンをクリックし、GitHub Actions を選ぶ操作画面" border=true width="80%" %}

{:.alert .alert-red}
**警告：** アカウントによっては、初期状態で GitHub Actions が無効になっている場合があります。リポジトリのナビゲーション（**Discussions**（ディスカッション）と **Projects**（プロジェクト）の間）に **Actions**（アクション）タブが見当たらない場合は、先に有効化する必要があります。リポジトリの **Settings** を開き、左側のナビゲーションメニューから **Actions** をクリックして、**Allow all actions**（すべてのアクションを許可）を選び、**Save**（保存）をクリックしてください。

- **Source** ドロップダウンの下に、**Use a suggested workflow**（おすすめのワークフローを使用）として **Jekyll** の枠が表示されます。**Configure**（設定）ボタンをクリックします。

{% include feature/image.html img="configure-button.gif" alt="GitHub で Source ドロップダウンの下にある Configure ボタンをクリックする操作画面" border=true width="80%" %}

- するとエディタ画面が開き、GitHub の標準の Jekyll ワークフローが入った **".github/workflows/jekyll.yml"** という新しいファイルが作成されます。 

- ファイルの内容や右側に表示されるその他の設定は気にせず、緑色の **Commit changes...**（変更をコミット...）ボタンをそのままクリックします。

- コミットメッセージ（例：Deploy site）を入力し、緑色の **Commit changes**（変更をコミット）ボタンをクリックします。

{% include feature/image.html img="deploy.gif" alt="GitHub で Commit changes ボタンをクリックしてサイトを公開（デプロイ）する操作画面" border=true width="80%" %}

- このアクションファイルをリポジトリにコミットすると、ビルド処理が始まります。完了まで数分かかることがあります。 

{:.alert .alert-yellow}
**トラブルシューティング：** コミットの横に赤い「X」印が表示された場合、ビルドに失敗しており、更新は公開（デプロイ）されていません（最後に正常に動作していた版のサイトが引き続き公開されています）。**Actions** タブを開くと、問題の修正に役立つ詳しいエラー情報を確認できます。手元のパソコンで問題なくビルドできていた場合、これが起きることはめったにありません。

- アクションが正常に完了すると、サイトが公開されます。URL を確認するには、**Settings** から **Pages** を開きます。 

{% include feature/image.html img="find-live-url.gif" alt="GitHub で Settings から Pages を開いて公開 URL を確認する操作画面" border=true width="80%" %}

- リンクをクリックして、公開されたサイトを確認してください。 

- これ以降は、リポジトリにプッシュまたは直接コミットするたびに、**GitHub Actions** が公開中のサイトを自動で再ビルドします。

## 19. 次のステップを探る

これでコレクションのサイトは完成です！さらにカスタマイズを進めたい場合は、次のようなステップに挑戦できます。

- [テーマの設定をカスタマイズする](/ja/docs/theme/)

- [ページを設定する](/ja/docs/customization/)

- [ページを追加する](/ja/docs/pages/add_page/)

さらに応用的な設定を試してみたい場合は、こちらもご覧ください。

- [TimelineJS の機能を取り入れる](/ja/docs/add-more/timelinejs/)

- [新しいクラウドページを作成する](/ja/docs/add-more/cloudpage/)

- [その他の高度なカスタマイズ設定を見る](/ja/docs/add-more/)
