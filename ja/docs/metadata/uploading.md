---
title: メタデータを追加する
parent: メタデータ
nav_order: 7
---

# メタデータを追加する

メタデータの準備ができたら、CollectionBuilder で使えるようにプロジェクトのリポジトリへ追加します。
これには、GitHub のウェブ画面からアップロードする方法（多くの **GH** ユーザー向け）と、手元のリポジトリのフォルダに追加する方法（多くの **CSV** ユーザー向け）があります。
このセクションでは、その手順を説明します。

## メタデータファイルを準備する

Google Sheets などのソフトウェアでメタデータのスプレッドシートを作り終えたら、CSV 形式で保存し、わかりやすいファイル名を付ける必要があります。

{:.alert .alert-yellow}
CSV メタデータは **UTF-8 エンコーディング** である必要があります。
Excel を使ってメタデータを作成すること自体はできますが、**Excel は CollectionBuilder や Jekyll で使える正しい CSV を書き出すことができません**（"UTF-8 with BOM" というエンコーディングではエラーが発生します）。
Google Sheets、OpenRefine、LibreOffice Calc であれば正しい CSV を *作成できる* ため、これらのソフトウェアの使用をおすすめします。
Excel を使う場合は、スプレッドシートを ".xlsx" 形式で保存してから、Google Sheets や OpenRefine でそのファイルを開き、正しい形式の CSV として書き出してください。

Google Sheets からメタデータをダウンロードするには、次のように操作します。

- "File"（ファイル）をクリックし、"Download as Comma-separated values"（カンマ区切り値としてダウンロード）を選択します
- ダウンロードしたばかりのメタデータ CSV をパソコン上で探します（おそらく "Downloads"（ダウンロード）フォルダにあります）――ただし、**絶対に開かないでください！**
- ファイルを開かずに（Excel が UTF-8 エンコーディングを崩してしまうのを防ぐため）、すべて小文字で、スペースや特殊文字を含まない名前に変更します。例: "psychiana-demo.csv"、"idaho-waters.csv"、"hjccc-dev.csv"

## プロジェクトにメタデータを追加する

正しい形式とファイル名の CSV が手元に用意できたら、CollectionBuilder のプロジェクトにメタデータを追加する準備は完了です。
これには、GitHub のウェブ画面からアップロードする方法（多くの **GH** ユーザー向け）と、手元のリポジトリのフォルダに追加する方法（多くの **CSV** ユーザー向け）があります。

### GitHub のウェブ画面からアップロードする

1. GitHub.com にあるプロジェクトのリポジトリのトップページから、ページのコード一覧に表示されている "_data" フォルダをクリックします。
2. "_data" フォルダのページで、"Add file"（ファイルを追加）ボタンをクリックし、"Upload files"（ファイルをアップロード）を選択します（ページの右側に表示されます）。
3. "choose your files"（ファイルを選択）をクリックして、パソコン上の CSV の保存場所（おそらく "Downloads"）へ移動し、CSV ファイルを選択します。または、File Explorer / Finder から GitHub のページへファイルをドラッグします。ファイルのアップロードが完了すると、ウェブページ上に一覧表示されます。
4. "Commit changes"（変更をコミット）の欄まで下にスクロールし、フォームに短いコミットメッセージを入力してから、緑色の "Commit changes" ボタンをクリックしてリポジトリに追加します。

### Git を使って手元のリポジトリに追加する

1. File Explorer / Finder で、CSV ファイル（おそらく "Downloads" にあります）と、CollectionBuilder プロジェクトのリポジトリのフォルダ（おそらく "Documents"（ドキュメント） > "GitHub" フォルダにあります）を探します。
2. CollectionBuilder プロジェクトの "_data" フォルダに、CSV ファイルをコピー（またはドラッグ＆ドロップ）します。
3. CSV を追加すると、Git が変更を検知します。コマンドラインの Git、GitHub Desktop、またはエディタの Git 連携機能を使って、変更を add、コミット、プッシュし、リポジトリに反映します。

## メタデータを更新する
{: id="update-metadata" }

[リポジトリをパソコンにクローンしている]({{ '/ja/docs/repository/clone/' | relative_url }})場合は、Visual Studio Code で直接メタデータを少し編集することができます。

しかし、コレクションを作成していくうちに、メタデータを大きく編集したり、新しいレコードを追加したりする必要が出てくるでしょう。
こうした作業はテキストエディタで行うよりも、Google Sheets で編集してからリポジトリに再度追加するほうが簡単な場合が多いです（Microsoft Excel ではなく、Google Sheets を使うことを強くおすすめします。CollectionBuilder では CSV メタデータが UTF-8 エンコーディングである必要があり、Excel は UTF-8 エンコーディングの CSV を正しく書き出せないためです）。

以下の手順では、Google Sheets でメタデータを編集し、リポジトリに追加する方法を説明します。

1. コレクションの元のメタデータ CSV を Google Sheets に保存してあり、リポジトリ内のメタデータと最新の状態で一致している場合は、その Google Sheets ファイルを開いて編集するだけで構いません。ステップ 2 を飛ばして、下のステップ 3 に直接進んでください。
2. コレクションの元のメタデータ CSV が Google Sheets で見つからない場合や、リポジトリ内のメタデータに大きな変更を加えたものの Google Sheets のコピーには反映していない場合は、リポジトリのメタデータ CSV を Google Sheets にインポートして編集する必要があります。次の手順に従ってください。
    - ウェブブラウザで Google Drive を開きます。画面の左側にある "+ New"（＋ 新規）ボタンを探してクリックします。ドロップダウンメニューから Google Sheets を選択します。これで新しい Google Sheets のドキュメントが開きます。
    - 新しい Google Sheets で、File > Import（ファイル > インポート）をクリックします。4 つのタブがある白いウィンドウが表示されます。"Upload"（アップロード）と書かれたタブを選択します。すると、青い "Select a file from your device"（デバイスからファイルを選択）ボタンの上に "Drag a file here"（ここにファイルをドラッグ）と書かれた大きな枠が表示されます。
    - 青い "Select a file from your device" ボタンをクリックします。これで File Explorer（Windows）または Finder（Mac）が開きます。
    - File Explorer / Finder で、パソコン上にあるプロジェクトのリポジトリへ移動します（Git は既定で GitHub のリポジトリを "Documents/GitHub" に保存するため、おそらくその中にあります）。
    - コレクションのリポジトリのフォルダが見つかったら、_data サブフォルダを探します。_data サブフォルダの中から、メタデータ CSV（例: "demo_metadata.csv"）を探します。メタデータ CSV を選択し、"Open"（開く）をクリックします。
    - これで CSV が Google Sheets にアップロードされます。この時点で、Google Sheets の画面に "Import file"（ファイルをインポート）というタイトルの新しいウィンドウが表示されます。"File" の欄に正しいファイルが表示されていることを確認してください。"import location"（インポート場所）と "separator type"（区切り文字の種類）のドロップダウンはそのままにします。"Convert text to numbers, dates, and formulas"（テキストを数値、日付、数式に変換）のチェックボックスを外します。"Import data"（データをインポート）ボタンをクリックします。
    - これで、新しいスプレッドシートにデータが読み込まれます。必要な編集を行ってください。
3. Google Sheets からメタデータをダウンロードするには、次のように操作します。
    - "File" をクリックし、"Download as Comma-separated values" を選択します
    - ダウンロードしたばかりのメタデータ CSV をパソコン上で探します（おそらく "Downloads" フォルダにあります）――**ただし、絶対に開かないでください！**
4. *ファイルを開かずに*（Excel が UTF-8 エンコーディングを崩してしまうのを防ぐため）、***このファイルの名前を、現在のコレクションのメタデータ CSV とまったく同じファイル名に変更します***。
5. Visual Studio Code でコレクションのリポジトリを開きます。_data フォルダを探します。
6. ダウンロードして名前を変更したばかりの CSV を File Explorer / Finder からドラッグし、Visual Studio Code に表示されている _data フォルダへ直接ドロップします。以前のメタデータファイルと同じファイル名にしたため、Visual Studio Code に "A file or folder with the name 'demo_metadata.csv' already exists in the destination folder. Do you want to replace it?"（"demo_metadata.csv" という名前のファイルまたはフォルダが移動先フォルダに既に存在します。置き換えますか？）というメッセージが表示されます。"Replace"（置換）を選択します（Git は変更履歴を記録しているため、必要であればいつでもコミット履歴から以前の版のメタデータを確認し、元に戻すことができます）。
7. GitHub Desktop、コマンドライン、または Visual Studio Code のいずれかを使って、変更をコミットしてプッシュします。
