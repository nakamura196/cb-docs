---
title: メタデータの更新
parent: ウォークスルー
nav_order: 5
lazyload: true
---

# メタデータの更新

この 2 部構成のウォークスルーでは、**GitHub のウェブ画面**と **Visual Studio Code** (VS Code) を使って、CollectionBuilder サイトのメタデータを更新する手順を説明します。メタデータを変更して公開中のサイトに反映させたいときは、いつでもこの手順をくり返せます。

**このウォークスルーは、すでに CollectionBuilder のサイトを作成済みで、メタデータファイルを更新する必要がある方を対象としています。** CollectionBuilder サイトの作成手順を知りたい場合は、使いたい [CollectionBuilder のテンプレート](/ja/docs/templates/)に応じて、[CollectionBuilder-GH ウォークスルー](/ja/docs/walkthroughs/gh-walkthrough/)、[CollectionBuilder-SHEETS ウォークスルー](/ja/docs/walkthroughs/sheets-walkthrough/)、[CollectionBuilder-CSV ウォークスルー](/ja/docs/walkthroughs/csv-walkthrough/)をご覧ください。

{:.alert .alert-blue}
**VS Code をお使いですか？** CollectionBuilder のプロジェクトで VS Code を使っている場合は、このウォークスルーの[パート 2](#part-2-updating-metadata-using-visual-studio-code) へ進んでください。

{:.alert .alert-red}
**自動変換による問題：** このウォークスルーで紹介する、Google Sheets で CSV ファイルを開く方法は手軽ですが、Google Sheets が一部の値の種類を自動で変換してしまうため、メタデータのスプレッドシートによっては問題が起きることがあります。
"true" / "false" が入っていると "TRUE" / "FALSE" に変換され、一部の数値は丸められることがあります。
時間はかかりますがより確実な方法については、メインドキュメントの [Google Sheets にメタデータの CSV をインポートする方法](/ja/docs/metadata/uploading/#update-metadata)をご確認ください。

## パート 1：GitHub のウェブ画面を使ってメタデータを更新する

このパートは、サイトの編集に GitHub のウェブ画面を使っている場合におすすめです。**CollectionBuilder-GH** や **CollectionBuilder-SHEETS** のテンプレートで特によく使われます。

### 1. GitHub からメタデータの CSV ファイルをダウンロードする _（任意）_

- Google Drive のどこにメタデータのスプレッドシートがあるか分からない場合や、確実に最新版のサイト用メタデータを編集したい場合は、GitHub のウェブ画面からメタデータの CSV ファイルを直接ダウンロードし、Google Sheets に移して編集するのがよい方法です。

{:.alert .alert-yellow}
**メモ：** すでに Google Sheets 上に編集可能なメタデータのスプレッドシートがある場合は、[ステップ 3](#3-update-your-metadata-spreadsheet) へ進んでください。

- **"_data"** フォルダを開き、メタデータの CSV ファイルをクリックします。

{% include feature/image.html img="click-csv.gif" alt="_data フォルダをクリックし、続けてメタデータの CSV ファイルをクリックする操作" border=true width="80%" %}

- 右側にある "Download raw file"（生ファイルをダウンロード）ボタンをクリックします。

{% include feature/image.html img="raw-file.gif" alt="Download raw file ボタンをクリックする操作" border=true width="80%" %}

- Finder または File Explorer で CSV ファイルの場所を確認します。

### 2. ダウンロードした CSV ファイルを Google Drive に移し、Google Sheets で開く

- CSV ファイルを Google Drive にドラッグします。

{% include feature/image.html img="drag-to-drive.gif" alt="Downloads フォルダ内の CSV ファイルをクリックして Google Drive にドラッグする操作" border=true width="80%" %}

- ファイルのアップロードが終わったら、右下のフォルダアイコンをクリックして "Show file location"（ファイルの場所を表示）を開きます。

{% include feature/image.html img="show-file-location.gif" alt="Google Drive でフォルダボタンをクリックしてファイルの場所を表示する操作" border=true width="80%" %}

- ファイルを右クリックし、**Open with**（アプリで開く）→ **Google Sheets** をクリックします。

{% include feature/image.html img="open-sheets.gif" alt="Google Drive でファイルを右クリックし、Open with から Google Sheets をクリックする操作" border=true width="80%" %}

### 3. メタデータのスプレッドシートを更新する
{: id="3-update-your-metadata-spreadsheet" }

- **Google Sheets** でメタデータファイルを編集します（新しい資料の追加、資料の削除、メタデータの項目の更新など）。

{:.alert .alert-green}
**メモ：** メタデータを更新するときは、リポジトリ内の CSV ファイルを直接編集するより、Google Sheets で編集するほうが簡単です。

### 4. 更新したメタデータのスプレッドシートを CSV ファイルとしてダウンロードする

- **File**（ファイル）→ **Download**（ダウンロード）→ **Comma Separated Values (.csv)**（カンマ区切り形式 (.csv)）の順にクリックし、更新したメタデータのスプレッドシートを .csv ファイルとしてダウンロードします。

{% include feature/image.html img="download-metadata.gif" alt="Google Sheets を CSV ファイルとしてダウンロードする操作" border=true width="80%" %}

### 5. CSV ファイルの名前を、リポジトリにすでにある CSV ファイルと**まったく同じファイル名**に変更する

- コンピュータの **Downloads**（ダウンロード）フォルダにある、先ほどダウンロードした新しい CSV ファイルを見つけます。

{:.alert .alert-red}
**警告：Microsoft Excel で CSV ファイルを開かないでください** Excel で開くと、UTF-8 の文字コードやデータが壊れることがよくあります（日付がおかしくなっている場合は、Excel が原因かもしれません）。Excel は CollectionBuilder で使える CSV を正しく書き出せないため、Google Sheets または Office Libre の使用をおすすめします。

- **CSV ファイルを開かずに**、リポジトリにすでにある CSV ファイルとまったく同じファイル名に変更します。

- 以前付けたファイル名を忘れた場合は、`_config.yml` ファイルの **COLLECTION SETTINGS** セクションで確認できます。

- CollectionBuilder-SHEETS の場合、メタデータのファイル名は `metadata-csv:` の後ろに記載されています。CollectionBuilder-GH の場合は、.csv の拡張子を除いたファイル名が `metadata:` の後ろに記載されています。

たとえば、CollectionBuilder-SHEETS の場合は次のようになります。

```yaml
metadata-csv: /assets/watkins.csv
```

CollectionBuilder-GH の場合は次のようになります。

```yaml
metadata: psychiana-demo
```

### 6. 新しいメタデータファイルをアップロードし直す

- [github.com](https://github.com/) でリポジトリのトップページを開きます。

- CollectionBuilder-GH を使っている場合は **"_data"** フォルダをクリックします。（CollectionBuilder-SHEETS を使っている場合は **"assets"** フォルダをクリックします）。

- フォルダのページで **"Add file"**（ファイルを追加）ボタンをクリックし、**"Upload files"**（ファイルをアップロード）を選びます。

- **"Choose your files"**（ファイルを選択）をクリックし、名前を変更したメタデータの CSV ファイルがある場所（通常は "Downloads" フォルダ）を開きます。

{% include feature/image.html img="upload-metadata.gif" alt="Add file ボタンをクリックし、続けて Upload files をクリックする操作" border=true width="80%" %}

- ファイル名が以前のバージョンのメタデータ CSV と _まったく同じ_ であることを確認し、ファイルを選びます。

### 7. 変更をコミットする

- **"Commit changes"**（変更をコミット）の欄まで下にスクロールし、何をしたかを説明する短いコミットメッセージ（例：**"Update metadata"**）を入力して、緑色の "Commit changes" ボタンをクリックします。

- これにより、古いメタデータファイルが新しいメタデータファイルに置き換わります。GitHub Pages のサイトは自動的に再ビルドされ、変更内容が反映されます。

<hr>

## パート 2：Visual Studio Code を使ってメタデータを更新する
{: id="part-2-updating-metadata-using-visual-studio-code" }

このパートは、サイトの編集に VS Code を使っている場合におすすめです。**CollectionBuilder-CSV** のテンプレートで特によく使われます。

### 1. コンピュータから Google Sheets へメタデータの CSV ファイルを移す _（必要な場合）_

- Google Drive のどこにメタデータのスプレッドシートがあるか分からない場合や、確実に最新版のサイト用メタデータを編集したい場合は、コンピュータから Google Sheets へメタデータの CSV ファイルを移して編集するのがよい方法です。

{:.alert .alert-yellow}
**メモ：** すでに Google Sheets 上に編集可能なメタデータのスプレッドシートがある場合は、[ステップ 4](#4-update-your-metadata-spreadsheet) へ進んでください。

### 2. コンピュータ上でメタデータの CSV ファイルを見つける

- コンピュータの "Documents"（ドキュメント）フォルダを開きます。

- **"GitHub"** フォルダを開き、次に自分のリポジトリ名と同じフォルダを開きます。

{% include feature/image.html img="open-project-folder.gif" alt="GitHub フォルダをクリックし、続けて demo-repository フォルダをクリックする操作" border=true width="80%" %}

- **"_data"** フォルダを開き、メタデータの CSV ファイルを見つけます。

{% include feature/image.html img="locate-csv-file.gif" alt="_data フォルダをクリックし、メタデータの CSV ファイルを見つける操作" border=true width="80%" %}

### 3. CSV ファイルを Google Drive に移し、Google Sheets で開く

- CSV ファイルを Google Drive にドラッグします。

{% include feature/image.html img="drag-csv-drive.gif" alt="_data フォルダ内の CSV ファイルをクリックして Google Drive にドラッグする操作" border=true width="80%" %}

- ファイルのアップロードが終わったら、右下のフォルダアイコンをクリックして "Show file location" を開きます。

{% include feature/image.html img="show-csv-location.gif" alt="Google Drive でフォルダボタンをクリックしてファイルの場所を表示する操作" border=true width="80%" %}

- ファイルを右クリックし、**Open with** → **Google Sheets** をクリックします。

{% include feature/image.html img="open-csv-sheets.gif" alt="Google Drive でファイルを右クリックし、Open with から Google Sheets をクリックする操作" border=true width="80%" %}

### 4. メタデータのスプレッドシートを更新する
{: id="4-update-your-metadata-spreadsheet" }

- Google Sheets でメタデータファイルを編集します（新しい資料の追加、資料の削除、メタデータの項目の編集など）。

### 5. 更新したメタデータのスプレッドシートをダウンロードする

- **File** → **Download** → **Comma Separated Values (.csv)** の順にクリックし、更新したメタデータのスプレッドシートを .csv ファイルとしてダウンロードします。

{% include feature/image.html img="download-csv-metadata.gif" alt="Google Sheets で File、Download、Comma Separated Values を順にクリックし、メタデータを CSV ファイルとしてダウンロードする操作" border=true width="80%" %}

### 6. CSV ファイルの名前を、リポジトリにすでにある CSV ファイルと**まったく同じファイル名**に変更する

- コンピュータの **Downloads** フォルダにある、先ほどダウンロードした新しい CSV ファイルを見つけます。

{:.alert .alert-red}
**警告：Microsoft Excel で CSV ファイルを開かないでください** Excel で開くと、UTF-8 の文字コードやデータが壊れることがよくあります（日付がおかしくなっている場合は、Excel が原因かもしれません）。Excel は CollectionBuilder で使える CSV を正しく書き出せないため、Google Sheets または Office Libre の使用をおすすめします。

- **CSV ファイルを開かずに**、リポジトリにすでにある CSV ファイルとまったく同じファイル名に変更します。

- 以前付けたファイル名を忘れた場合は、`_config.yml` ファイルの **COLLECTION SETTINGS** セクションで確認できます。

- CollectionBuilder-CSV の場合、.csv の拡張子を除いたメタデータのファイル名が `metadata:` の後ろに記載されています。

たとえば、CollectionBuilder-CSV の場合は次のようになります。

```yaml
metadata: psychiana_cbdemo
```

### 7. GitHub Desktop を使って VS Code でリポジトリを開く

- GitHub Desktop の左上を見て、正しいリポジトリが開かれているか確認します。リポジトリを切り替えるには、**Current Repository**（現在のリポジトリ）のドロップダウンから開きたいリポジトリを選びます。

- **Open the repository in your external editor**（外部エディタでリポジトリを開く）と書かれた欄にある **Open in Visual Studio Code**（Visual Studio Code で開く）ボタンをクリックします。

{% include feature/image.html img="open-vs-code.gif" alt="GitHub Desktop で Open in Visual Studio Code ボタンをクリックして VS Code を開く操作" border=true width="80%" %}

### 8. Downloads フォルダから VS Code の "_data" フォルダへ CSV をドラッグする

- VS Code の左側のペインで **"_data"** フォルダをクリックして展開します。

- ファイル名が以前のバージョンのメタデータ CSV と _まったく同じ_ であることを確認し、ファイルを選びます。

- 名前を変更した CSV ファイルを **Downloads** フォルダから **"_data"** フォルダへドラッグします。

{% include feature/image.html img="drag-csv-vs-code.gif" alt="Downloads フォルダから VS Code の _data フォルダへ CSV ファイルをドラッグする操作" border=true width="80%" %}

- 確認画面が出たら、青い "Replace"（置き換え）ボタンをクリックして、古いメタデータ CSV ファイルを新しいメタデータ CSV ファイルに置き換えます。

{% include feature/image.html img="replace-csv-vs-code.gif" alt="VS Code で Replace ボタンをクリックする操作" border=true width="80%" %}

### 9. 変更をコミットしてプッシュする

- VS Code で左側にある **"Source Control"**（ソース管理）アイコン（ネットワークのような形のアイコン）をクリックします。

- 変更されたファイルは **"Changes"**（変更）の下に表示されます。CSV ファイル名にカーソルを合わせ、プラスアイコンをクリックして変更をステージします。追加されると、ファイルは **"Staged Changes"**（ステージされている変更）という新しい一覧に移り、コミットできる状態になります。

- 上部にある **"Message"**（メッセージ）というテキストボックスをクリックします。そこに「コミットメッセージ」（この場合は **"Update metadata"** など）を入力します。

- メッセージ欄の下にある青い **"Commit"**（コミット）ボタンをクリックして、変更をコミットします。

{% include feature/image.html img="commit-push-vs-code.gif" alt="Visual Studio Code で変更ファイルをステージされている変更の一覧に追加し、コミットしてから青い Sync Changes ボタンをクリックする操作" border=true width="80%" %}

- 手元の変更を GitHub にプッシュするには、青い **"Sync Changes"**（変更の同期）ボタンをクリックします。これにより、手元の変更が GitHub のリポジトリと同期されます。

<hr>

## 便利なコツ：Visual Studio Code でメタデータをコピー＆ペーストする

### 1. 更新したメタデータのスプレッドシートをダウンロードする

- **File** → **Download** → **Comma Separated Values (.csv)** の順にクリックし、更新したメタデータのスプレッドシートを .csv ファイルとしてダウンロードします。

{% include feature/image.html img="download-csv-metadata.gif" alt="Google Sheets で File、Download、Comma Separated Values を順にクリックし、メタデータを CSV ファイルとしてダウンロードする操作" border=true width="80%" %}

### 2. 更新した CSV ファイルを Visual Studio Code で開く

- コンピュータの Downloads フォルダにある CSV ファイルを見つけます。

{:.alert .alert-red}
**警告：Microsoft Excel で CSV ファイルを開かないでください** Excel で開くと、UTF-8 の文字コードやデータが壊れることがよくあります（日付がおかしくなっている場合は、Excel が原因かもしれません）。Excel は CollectionBuilder で使える CSV を正しく書き出せないため、Google Sheets または Office Libre の使用をおすすめします。

- ファイルを右クリックし、**Open With...**（このアプリケーションで開く...）→ **Visual Studio Code** をクリックします。

{% include feature/image.html img="open-vs-code-csv-metadata.gif" alt="CSV ファイルを右クリックして Visual Studio Code で開く操作" border=true width="80%" %}

{:.alert .alert-yellow}
**メモ：** 推奨アプリケーションの一覧に Visual Studio Code が表示されない場合は、**"Other..."**（その他...）をクリックし、Finder または File Explorer で **"Visual Studio Code"** を検索してください。

### 3. 更新した CSV ファイルのテキストをすべて選択してコピーする

- Visual Studio Code で CSV ファイルを開いたら、**Command+A**（Mac の場合）／**Ctrl+A**（Windows の場合）を押してテキストをすべて選択します。

- 次に、**Command+C**（Mac の場合）／**Ctrl+C**（Windows の場合）を押してテキストをすべてコピーします。または、テキストを右クリックして **"Copy"**（コピー）をクリックします。

{% include feature/image.html img="copy-metadata-vs-code.gif" alt="VS Code で CSV ファイル内のテキストをすべて選択してコピーする操作" border=true width="80%" %}

### 4. コピーしたテキストを古いメタデータ CSV ファイルに上書きペーストして保存する

- **"_data"** フォルダにある古いバージョンのメタデータファイルをクリックして開きます。

{% include feature/image.html img="open-current-metadata-file.gif" alt="Visual Studio Code で _data フォルダを展開し、現在のメタデータファイルをクリックして開く操作" border=true width="80%" %}

- **Command+A**（Mac の場合）／**Ctrl+A**（Windows の場合）を押してテキストをすべて選択します。

- 次に、**Command+V**（Mac の場合）／**Ctrl+V**（Windows の場合）を押すか、テキストを右クリックして **"Paste"**（貼り付け）をクリックし、更新したメタデータファイルのテキストで上書きします。

{% include feature/image.html img="paste-metadata-vs-code.gif" alt="VS Code で CSV ファイル内のテキストをすべて選択し、上からペーストする操作" border=true width="80%" %}

- 最後に、**Command+S**（Mac の場合）／**Ctrl+S**（Windows の場合）を押してファイルを保存します。これで、古いメタデータファイルが新しいメタデータファイルの変更内容で更新されます。

### 5. 変更をコミットしてプッシュする

- VS Code で左側にある **"Source Control"** アイコン（ネットワークのような形のアイコン）をクリックします。

- 変更されたファイルは **"Changes"** の下に表示されます。CSV ファイル名にカーソルを合わせ、プラスアイコンをクリックして変更をステージします。追加されると、ファイルは **"Staged Changes"** という新しい一覧に移り、コミットできる状態になります。

- 上部にある **"Message"** というテキストボックスをクリックします。そこに「コミットメッセージ」（この場合は **"Update metadata"** など）を入力します。

- メッセージ欄の下にある青い **"Commit"** ボタンをクリックして、変更をコミットします。

{% include feature/image.html img="commit-push-vs-code.gif" alt="Visual Studio Code で変更ファイルをステージされている変更の一覧に追加し、コミットしてから青い Sync Changes ボタンをクリックする操作" border=true width="80%" %}

- 手元の変更を GitHub にプッシュするには、青い **"Sync Changes"** ボタンをクリックします。これにより、手元の変更が GitHub のリポジトリと同期されます。

{:.alert .alert-green}
**メタデータのヒント：** メタデータの編集でお困りですか？[メタデータの書式設定ガイド](/ja/docs/metadata/formatting/)のほか、[CB-CSV のメタデータ](/ja/docs/metadata/csv_metadata/)や [CB-GH と CB-SHEETS のメタデータ](/ja/docs/metadata/gh_metadata/)のドキュメントもご覧ください。
