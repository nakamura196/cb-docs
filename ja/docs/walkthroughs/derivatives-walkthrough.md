---
title: オブジェクトの派生画像を作成する
parent: ウォークスルー
nav_order: 4
lazyload: true
---

# オブジェクトの派生画像を作成する

このウォークスルーは、[CollectionBuilder-CSV ウォークスルー](/ja/docs/walkthroughs/csv-walkthrough/)の内容をもとに、リポジトリにオブジェクト（資料のファイル）を直接追加し、CollectionBuilder-CSV に組み込まれている rake タスクを使って thumb と small の派生画像を生成し、それらの派生画像をメタデータのスプレッドシートに追加する手順を説明します。

{:.alert .alert-yellow}
**重要：** このウォークスルーを進めるには、お使いのパソコンに [ImageMagick と Ghostscript](/ja/docs/software/optional/#imagemagick-and-ghostscript) をインストールする必要があります。これらをインストールすると、手順 3 で rake generate_derivatives コマンドを使えるようになります。

## 1. [CSV ウォークスルー](/ja/docs/walkthroughs/csv-walkthrough/)の手順 1 から 5 までを完了します。

## 2. .gitignore ファイルを編集する

- CB-CSV テンプレートでは、Git でバイナリファイルを管理することによる欠点や GitHub の容量制限を避けるため、初期設定で **"objects"** フォルダが gitignore（Git の管理対象外）に設定されています。

- "objects" フォルダをコミットして、CB-GH のように GitHub 上で直接公開することも可能です。ただし、GitHub リポジトリの合計容量には約 1 GB というおおよその上限があるため、"objects" フォルダは 500 MB 未満に抑えるのが目安です。初期設定では CB-CSV の "objects" フォルダは gitignore に含まれています。オブジェクトファイルをコミットするには、このフォルダを除外対象から外す必要があります（下記参照）。

{:.alert .alert-green}
**オブジェクトの配置とガイドライン：** CB-CSV コレクションのオブジェクトファイルは、通常プロジェクトのリポジトリに直接コミットせず、外部サーバで管理・保存します。詳しくは、[CSV 向けオブジェクトのドキュメント](/ja/docs/objects/csv-objects/)をご覧ください。

- オブジェクトファイルを GitHub リポジトリに直接コミットするには、プロジェクトの **".gitignore"** ファイルを編集する必要があります。

- プロジェクトのリポジトリ内で、Visual Studio Code (VS Code) を使って **".gitignore"** を開きます。

- 最終行にある **objects/** を探します。この行を削除します（または行頭に # を付けてコメントアウトします）。

{% include feature/image.html img="gitignore.gif" alt="Visual Studio Code のユーザーが gitignore ファイル内の objects/ 行の先頭に # 記号を入力している様子" border=true width="80%" %}

- Ctrl + S を押すか、File → Save（ファイル → 保存）をクリックして変更を保存します。

{:.alert .alert-yellow}
**注意：** これで、**"objects"** フォルダに加えた変更が VS Code の Source Control（ソース管理）パネルに表示されるようになり、変更のコミットや同期ができるようになります。

## 3. VS Code を使って変更をコミットする
{: id="3-commit-your-changes-using-vs-code" }

- VS Code で、左側にある **Source Control** アイコン（ネットワークのアイコン）をクリックするか、Ctrl + Shift + G を押します。

- 変更されたファイルは **Changes**（変更）の下に一覧表示されます。ファイル名にカーソルを合わせてプラスアイコンをクリックすると個別にファイルを追加でき、**Changes** の横にカーソルを合わせてプラスアイコンをクリックするとすべてのファイルを追加できます。追加されたファイルは **Staged Changes**（ステージされている変更）という新しい一覧に移動し、コミットできる状態になります。

- 上部にある **Message**（メッセージ）と書かれたテキストボックスをクリックします。そのボックスに**コミットメッセージ**（例: Edit gitignore file）を入力します。

- メッセージボックスの下にある青い **Commit**（コミット）ボタンをクリックして、変更をコミットします。

## 4. "objects/" フォルダにオブジェクトファイルを追加する

- [demo-objects.zip](https://www.lib.uidaho.edu/collectionbuilder/demo-objects.zip) ファイルをダウンロードします（画像ファイル、PDF、MP3 が含まれています）。このファイルをダブルクリックして解凍します。

- VS Code で、左側にある **"objects"** フォルダをクリックします。ここにすべてのオブジェクトを配置します。

- 解凍した demo-objects フォルダ（通常は Downloads フォルダまたはデスクトップにあります）を見つけて開きます。

{:.alert .alert-red}
**警告：** demo-objects.zip ファイルや demo-objects フォルダそのものを追加するのではなく、必ず demo-objects フォルダの中にあるすべてのオブジェクトファイルを選択してください。

- ファイルの一覧の上でマウスを下にドラッグし、リポジトリに追加するすべてのオブジェクトを選択します。次に、選択したオブジェクトを **"thumbs"** というフォルダのすぐ下にある **objects** フォルダにドラッグします。

{% include feature/image.html img="objects-upload-csv.gif" alt="ユーザーが demo-objects フォルダからすべてのファイルを選択し、Visual Studio Code の objects フォルダにドラッグしている様子" border=true width="80%" %}

- [（手順 3 の）](/ja/docs/walkthroughs/derivatives-walkthrough/#3-commit-your-changes-using-vs-code)同じ手順で VS Code から変更をコミットします。コミットメッセージは「Add objects.」のようにするとよいでしょう。

## 5. **rake derivatives** タスクを実行する

- CB-CSV の **"generate_derivatives"** rake タスクは、プロジェクトのリポジトリ内にある **"objects/"** ディレクトリに含まれるすべての画像と PDF から、small 画像とサムネイル画像を自動で作成します。生成された派生画像は、**"objects/small/"** と **"objects/thumbs/"** フォルダに自動で出力されます。

{:.alert .alert-blue}
**generate derivatives rake タスクについてもっと詳しく知りたいですか？** [サムネイルと small の派生画像の生成](/ja/docs/objects/derivatives/#generate-derivatives-rake-task)に関するドキュメントをご覧ください。

- generate derivatives rake タスクを実行するには、VS Code でプロジェクトのリポジトリを開き、上部メニューバーの **Terminal**（ターミナル）をクリックしてから **"New Terminal"**（新しいターミナル）をクリックしてターミナルを開きます。

{% include feature/image.html img="newterminal.gif" alt="Visual Studio Code のユーザーが Terminal から New Terminal をクリックして新しいターミナルを開いている様子" border=true width="80%" %}

- コマンド **"rake generate_derivatives"** を入力します。

{% include feature/image.html img="rake-task.gif" alt="Visual Studio Code のユーザーがコマンド rake generate_derivatives を入力している様子" border=true width="80%" %}

- 規模の大きなコレクションを扱っている場合、派生画像の生成にはしばらく時間がかかることがあります。

- ターミナルに表示されるタスクからのメッセージを確認してください。エラーやスキップされたファイル（重複がある場合など）があれば通知されます。タスクが完了すると、ターミナルのコマンドプロンプトが再び表示されます。

{% include feature/image.html img="derivatives-created.gif" alt="ターミナル上で rake generate_derivatives タスクが完了と表示されている様子" border=true width="80%" %}

- リポジトリ内の **"objects/small/"** と **"objects/thumbs/"** フォルダに、新しく生成された派生画像が入っているのを確認できます。

- [（手順 3 の）](/ja/docs/walkthroughs/derivatives-walkthrough/#3-commit-your-changes-using-vs-code)同じ手順で VS Code から変更をコミットします。コミットメッセージは「Add object derivatives.」のようにするとよいでしょう。

## 6. VS Code を使って変更を GitHub にプッシュする

- 手元でコミットした変更をすべて GitHub にプッシュするには、左側にある **Source Control** アイコン（ネットワークのアイコン）をクリックするか、Ctrl + Shift + G を押します。

- 次に、青い **Sync Changes**（変更の同期）ボタンをクリックします。これにより、手元の変更が GitHub リポジトリと同期されます。

## 7. Google Sheets で image_small のメタデータを追加する

- あらかじめ用意されたデモのメタデータが入った Google Sheets をコピーします：[Object Derivatives Example Metadata](https://docs.google.com/spreadsheets/d/11M4SWG5ipL1Axm2-rJICTU_hFys1KU67TXHCSz5uqqY/copy)

{:.alert .alert-green}
**Google Sheets のヒント：** アンパサンド演算子は、1 つのセル内で 2 つの文字列をつなぐ **CONCATENATE()** 関数と同じ働きをします。これを使って、image_small と image_thumb の項目を入力します。

- **image_small** 列の 6 行目をクリックします。このセルに `="/objects/small/"&` と入力し、次に identifier 列の 6 行目のセルをクリックします。セルの内容は `="/objects/small/"&R6` になります。

{% include feature/image.html img="formula-part1.gif" alt='Google Sheets のユーザーが image_small 列の 6 行目をクリックし、"=/objects/small/"& と入力してから identifier 列の 6 行目をクリックしている様子' border=true width="80%" %}

- 続いて `&"_sm.jpg"` と入力し、Enter キーを押します。セルの内容は `"/objects/small/mg101_b6_frank_robinson_negatives_009_sm.jpg"` になります。

{% include feature/image.html img="formula2.gif" alt='Google Sheets のユーザーがセルに &"=sm.jpg" と入力している様子' border=true width="80%" %}

- 次に、セルの右下にある青い点にカーソルを合わせると、カーソルが十字に変わります。青い点をクリックしたまま、68 行目まで列を下にドラッグします。これで列全体に数式がコピーされます。

{% include feature/image.html img="drag-formula.gif" alt="Google Sheets のユーザーが青い点をクリックして下にドラッグし、数式をコピーしている様子" border=true width="80%" %}

- ただし、この時点ではセルの中身はまだ数式のままです。数式を取り除くため、まず 6 行目から 68 行目までクリックして下にドラッグし、Ctrl + C を押して内容をコピーします。または、選択したセルの上で右クリックして Copy（コピー）をクリックします。

{% include feature/image.html img="copy-cells.gif" alt="Google Sheets のユーザーが列を下にドラッグして選択し、セルをコピーしている様子" border=true width="80%" %}

- 次に、選択したセルの上で右クリックし、**Paste special**（特殊貼り付け）から **Values only**（値のみ貼り付け）をクリックします。これにより、数式ではなく値だけが貼り付けられます。

{% include feature/image.html img="paste-values-only.gif" alt="Google Sheets のユーザーが選択したセルを右クリックし、Paste special から Values only をクリックしている様子" border=true width="80%" %}

## 8. Google Sheets で image_thumb のメタデータを追加する

- image_thumb 列の 6 行目をクリックします。このセルに `="/objects/thumbs/"&` と入力し、次に identifier 列の 6 行目のセルをクリックします。セルの内容は `="/objects/thumbs/"&R6` になります。

- 続いて `&"_th.jpg"` と入力し、Enter キーを押します。セルに `"/objects/thumbs/mg101_b6_frank_robinson_negatives_009_th.jpg"` と表示されます。

- image_small のメタデータを追加したときと同じ手順を行います（青い点にカーソルを合わせて数式を列の下までドラッグし、セルの内容をコピーしてから、値のみ貼り付けます）。

{:.alert .alert-green}
**便利なコツ：** 手間を省くために、**image_small** と **image_thumb** の両方のセルに数式を入れてから、2 つ同時に選択して下にドラッグすることもできます。また、両方の列を同時に選択して内容をコピーし、値のみ貼り付けることもできます。

## 9. 必要に応じて API レシピを使って YouTube 動画オブジェクトの派生画像を作成する

- コレクションに YouTube 動画が含まれている場合、**"image_small"** と **"image_thumb"** の項目は YouTube の画像 API を使って入力できます。

{:.alert .alert-yellow}
**注意：** コピーしたメタデータのシートには、サンプルコレクションに含まれる唯一の YouTube 動画オブジェクトについてすでにこれらの値が入力されているため、自分で入力する必要はありません。

- **"image_small"** の項目を入力するには、480x360 画像用の次のレシピを使います：
https://img.youtube.com/vi/**[youtubeid]**/hqdefault.jpg

    - **例：** https://img.youtube.com/vi/**x6eu5wj8b04**/hqdefault.jpg

- **"image_thumb"** の項目を入力するには、320x180 画像用の次のレシピを使います：
https://img.youtube.com/vi/**[youtubeid]**/mqdefault.jpg

    - **例：** https://img.youtube.com/vi/**x6eu5wj8b04**/mqdefault.jpg

{:.alert .alert-blue}
**MP3 や MP4 の場合は？** MP3 や MP4 ファイルでは、image_small と image_thumb のセルには何も入力しません。CollectionBuilder がファイル形式に応じたアイコンを自動で生成します。

## 10. アップロード用にメタデータを準備する

- **File**（ファイル）→ **Download**（ダウンロード）→ **Comma Separated Values (.csv)**（カンマ区切り値 (.csv)）をクリックし、メタデータのスプレッドシートを .csv ファイルとしてダウンロードします。

- パソコンの **Downloads**（ダウンロード）フォルダで、ダウンロードしたファイルを見つけます。

{:.alert .alert-red}
**警告：** Microsoft Excel が UTF-8 の文字コードを壊してしまう問題を防ぐため、この CSV ファイルは開かないでください。Excel では CollectionBuilder で使える CSV を正しく書き出せません。とても厄介ですが、ご注意ください。

- ファイルを開かずに、すべて小文字で、スペースや記号を含まない名前に変更します。例：**"demo-repository.csv"**

<div class="alert alert-blue" markdown="1">

**オブジェクトの派生画像のファイル名を生成するその他の方法**

- [Object Utilities のドキュメント](/ja/docs/extras/utilities/)にある**ファイル一覧出力オプションを使う**ことで、ファイル名の一覧を生成できます。

- プロジェクトの objects フォルダにある **object-list.csv を使う**方法もあります。手元の資料を処理するために Rake の generate_derivatives タスクを実行すると、処理されたすべてのファイルの object_location、image_small、image_thumb の値が記載された "object_list.csv" が objects フォルダに自動で出力されます。

- **Google Sheets の "=split()" 関数を使う**ことで、ピリオドで内容を分割してファイル拡張子を取り除き、ファイル名だけを取得できます。

    - **例：** `="/small/"&index(SPLIT(Z15,"."), 1)&"_sm.jpg"` という数式を使うと、object_location 項目から正しい small オブジェクトのファイル名が生成されます。

</div>

## 11. [CSV ウォークスルー](/ja/docs/walkthroughs/csv-walkthrough/)の手順 8 から 18 までを完了します。

- 作成した独自のメタデータを使ってコレクションサイトの構築を最後まで進めたい場合は、[CSV ウォークスルー](/ja/docs/walkthroughs/csv-walkthrough/)に戻り、手順 8 から 18 までを完了してください。
