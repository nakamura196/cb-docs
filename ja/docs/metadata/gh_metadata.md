---
title: GH と SHEETS のメタデータ
parent: メタデータ
nav_order: 1
---

# CollectionBuilder-GH と SHEETS のメタデータ

{:.alert .alert-yellow}
**注**: CollectionBuilder-GH と CollectionBuilder-SHEETS は、同じメタデータテンプレートを使います。SHEETS では Google Sheets から直接コレクションを更新できるため、試作や共同作業をしながら変更をリアルタイムで確認したい場合に最適です。一方、GH ではメタデータのスプレッドシートをリポジトリにアップロードする必要があるため、GitHub や Git、その他のウェブ制作の流れを教えたり学んだりする場合に適しています。

## メタデータテンプレート

コレクションを一から作る場合、必須の項目を確実にそろえるいちばん簡単な方法は、CollectionBuilder-GH / CollectionBuilder-SHEETS のメタデータテンプレートを使ってメタデータを作成することです（このテンプレートは GH と SHEETS の*両方*で使えます）。
テンプレートは下のリンクから Google Sheets で開けます（Google Drive にログインした状態でテンプレートを開き、File メニューをクリックして "Make a Copy"（コピーを作成）を選ぶと使い始められます）。
また、CollectionBuilder-GH プロジェクトのリポジトリ内にも "_data/metadata-template.csv" として用意されています。
このテンプレートは出発点にすぎません。ご自身の資料に当てはまる項目だけを入力し、必要に応じて列を自由に追加してください。

既存のメタデータを変換する場合は、CollectionBuilder のテンプレートと完全に一致させる必要は**ありません**。
以下で説明するルールに従って、必須の項目だけを用意してください。

[CollectionBuilder-GH / CollectionBuilder-SHEETS メタデータテンプレート](https://docs.google.com/spreadsheets/d/1Uv9ytll0hysMOH1j-VL1lZx6PWvc1zf3L35sK_4IuzI/copy?usp=sharing){:.btn .btn-purple target="_blank" rel="noopener"}

以下のガイドラインでは、各項目について詳しく説明します。

-----

## CollectionBuilder-GH と SHEETS の必須項目

以下の項目に値が入っていないと、CollectionBuilder は正しく動作しません。

### objectid:

- CollectionBuilder が各オブジェクト（資料のファイル）を識別するために使う項目です。資料の URL を作るのに使われるため、重複しない文字列にし、すべて**小文字**で、スペースや特殊文字を含めないようにしてください。アンダースコア（`_`）とハイフン（`-`）は使えますが、**スラッシュ（`/`）はこの項目では使わないでください**。
- 入力例: `coll002`

### filename: 

- 通常の資料では、この項目にオブジェクトのファイル名（拡張子を含む）、*または*プロジェクトの外部に置かれたファイルへの完全な URL を入力します。入力する値は、"objects" ディレクトリ内にある実際のファイル名と、ファイル名・拡張子の大文字と小文字も含めて**完全に一致させる必要があります**。ほとんどのウェブサーバは大文字と小文字を区別するため、すべて一致しているか必ず確認してください。
    - プロジェクトの "objects" フォルダ内にある資料ファイルの入力例: `letter001.pdf`
    - 外部にある資料ファイルの入力例: `https://www.lib.uidaho.edu/collectionbuilder/demo-objects/mg101_b6_photographs_01.jpg`
    - **外部の資料に関する重要な注意**: 外部メディアへの URL は、必ず安全な HTTPS リンクにしてください。HTTP リンクのメディアは、ブラウザの標準のセキュリティ設定によって[混在コンテンツ](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content)としてブロックされる可能性が高く、ページに表示されません。
- YouTube または Vimeo の資料では、この項目を空欄にします。
- レコード資料（メタデータのみ）では、任意で外部リンクを入力でき、資料のページにクリックできるリンクとして表示されます。
    - "record" タイプの資料における外部リンクの入力例: `https://www.doi.org/10.1577/M02-113`
- *ヒント*: filename 項目を素早く入力する方法については、[ファイル名の一覧を取得する]({{ '/ja/docs/extras/utilities/#get-list-of-filenames' | relative_url }})をご覧ください。

{:.alert .alert-red}
**注**: SHEETS を使ってサイトの試作をしていますか？その場合、オブジェクトの filename には、プロジェクトの外部に置かれたファイルへの完全な URL を*必ず*入力してください。

### title: 

- 資料の名称を示す項目です。その資料を識別できる、短くて分かりやすい表現にしてください。1 つの資料に設定できる title は 1 つだけです。
- 入力例: `Haystack Rock`

### format: 

- 資料のメディアタイプを示す項目です。CollectionBuilder は `format` の値をもとにオブジェクトの表示方法を切り替えるため、インタラクティブな可視化や資料のページを正しく動かすうえで最も重要な項目です。誤りや不備があると、一部のページが動作しなくなります。
- 通常の資料では、資料のファイルに対応する標準の [MIME タイプ](https://www.iana.org/assignments/media-types/media-types.xhtml)を入力します。これはタイプとサブタイプをスラッシュ（`/`）でつないだ形式で、通常はファイルの拡張子（".jpg" や ".pdf" など）から判断できます。CB-GH が対応している主な MIME タイプの "format" 値は次のとおりです。
    - 画像: `image/jpeg`, `image/png`
    - 文書: `application/pdf`
    - 音声: `audio/mp3`
    - 動画: `video/mp4`
- CB-GH は、特別な "format" 値を使うことで、いくつかの非標準の資料タイプにも対応しています。選択肢は次のとおりです。
    - レコード: `record`（表示するファイルがないメタデータのみの資料。"filename" 項目を使って資料への外部リンクを任意で追加できます）
    - 複合オブジェクト: `compound_object`（下の「複合オブジェクトの形式」を参照）
    - マルチプル: `multiple`（下の「複合オブジェクトの形式」を参照）

<div class="alert alert-blue" markdown="1"> 

#### 複合オブジェクトの形式

CollectionBuilder-GH は複合オブジェクトに対応しています。
「複合オブジェクト」とは、複数のデジタルファイルのまとまりをコレクションサイト上で 1 つのつながった資料として扱い、1 つの資料のページにまとめて表示する資料のことです。

複合オブジェクトを取り入れるには、メタデータのスプレッドシートにいくつか追加のルールが必要です。
サイトに複合オブジェクトを追加する詳しい手順は、ドキュメントの[複合オブジェクトのセクション]({{ '/ja/docs/metadata/compound-objects/' | relative_url }})をご覧ください。

</div>


### youtubeid（YouTube 動画の資料のみ必須）:

- YouTube に動画をアップロードしたときに割り当てられる固有の文字列です。いちばん簡単な確認方法は、YouTube 動画の URL を見ることです。URL の末尾に付いている文字列が ID です。たとえば、"https://www.youtube.com/watch?v=sHhk1eAgopU" の場合、youtubeid は `sHhk1eAgopU` です。
- `youtubeid` は YouTube の資料に**のみ**入力し、それ以外の資料では空欄にしてください。コレクションに YouTube 動画が含まれない場合は、この列を削除してもかまいません。
- 入力例: `sHhk1eAgopU`

### vimeoid（Vimeo 動画の資料のみ必須）:

- *CollectionBuilder-GH のみ対応しています。*
- Vimeo に動画をアップロードしたときに割り当てられる固有の文字列です。いちばん簡単な確認方法は、Vimeo 動画の URL を見ることです。URL の末尾に付いている文字列が ID です。たとえば、"https://vimeo.com/464555587" の場合、vimeoid は `464555587` です。
- `vimeoid` は Vimeo の資料に**のみ**入力し、それ以外の資料では空欄にしてください。コレクションに Vimeo 動画が含まれない場合は、この列を削除してもかまいません。
- 入力例: `464555587`

-----

## 可視化に必要な項目

CollectionBuilder はこれらの項目を使って、地図、年表、およびコレクション内の主題や場所の出現頻度を反映したワードクラウドなどの可視化を生成します。

**ページ** | **必須項目** |
地図 | `latitude` と `longitude` |
年表 | `date`（最低限 yyyy） |
主題 | `subject` |
場所 | `location` |

### latitude:

- 資料の南北の位置を指定する緯度（地理座標）です。詳しくは[地図]({{ '/ja/docs/theme/map/' | relative_url }})のセクションをご覧ください。
- 入力例: `46.731643`

### longitude:

- 資料の東西の位置を指定する経度（地理座標）です。詳しくは[地図]({{ '/ja/docs/theme/map/' | relative_url }})のセクションをご覧ください。
- 入力例: `-117.165625`

- **便利なヒント**: 資料の緯度と経度は、オンラインの地図サービスを使って調べられます。
    - [Google Maps](https://www.google.com/maps/) では、地点を右クリックしてメニューの一番上に表示される緯度・経度を選びます。これにより緯度・経度の値がクリップボードにコピーされ、メタデータのスプレッドシートに貼り付けられます。あるいは、地図上を左クリックすると、画面下部の枠に緯度・経度が表示されます。地点をダブルクリックするとその場所が地図の中央になり、URL に緯度・経度が追加されるので、アドレスバーからコピーすることもできます。
    - [Open Street Map](https://www.openstreetmap.org/) では、地点を右クリックしてメニューから "Show address"（住所を表示）を選びます。左側のパネルに緯度・経度が表示されるので、コピーしてメタデータに貼り付けられます。
    - [iTouch Maps](https://itouchmap.com/?r=latlong) では、検索するか地図を動かしておおよその位置に移動し、Shift キーを押しながらその地点をクリックします。下に緯度・経度が表示されます。

{:.alert .alert-green}
**メタデータに地図の座標が含まれていない**ものの、CollectionBuilder の地図による可視化を試してみたい場合は、練習用にご自身のデータへ追加できる[緯度と経度のデモ一覧](https://docs.google.com/spreadsheets/d/1eSj7zfthuc7-ntdnZLqNYETxVa5Z55YK8BPPao53-6w/copy?usp=sharing)を用意しています。

### date: 

- 資料に関連する時点を示す項目です。この `date` 項目は並べ替えや年表での表示に使われるため、アーカイブズの記述標準に沿って厳密に表記した日付というよりも、推定日やおおよその日付になることがよくあります。より複雑な日付の記述（期間の指定や不確実な日付など）は、"date_created" のような別の項目に追加することをおすすめします。
- 日付は `yyyy-mm-dd` 形式で記述してください。これにより、各種の年表による可視化が使えるようになります。詳しくは[年表]({{ '/ja/docs/theme/timeline/' | relative_url }})のセクションをご覧ください。
- 厳密でない日付には、`yyyy-mm` や `yyyy` も使えます。
- 入力例: `1997-07-16`, `1997-07`, `1997`
- （`mm/dd/yyyy` 形式の日付も動作します）

### subject:

- 資料に関連する主題（トピック）を入れる項目です。
- 1 件のレコードに複数の主題を入力できます。各主題はセミコロン（`;`）で区切ってください。
- 詳しくは[主題]({{ '/ja/docs/theme/subjects/' | relative_url }})のセクションをご覧ください。
- 入力例: `Dogs; Cats; Zebras`

{:.alert .alert-red}
*注*: CollectionBuilder の多くの標準機能を動かすには、この項目名を ***'subject'（'subjects' ではなく）*** にする必要があります。この項目のデータから、コレクション内で使われている主題の頻度を可視化するワードクラウドが作成されます。

### location: 

- 資料が結びついている地理的な場所を指定する項目です。subject 項目と同じく、この項目からコレクション内でよく使われている場所のタグクラウドが作成されます。詳しくは[場所]({{ '/ja/docs/theme/locations/' | relative_url }})のセクションをご覧ください。1 件のレコードに複数の場所を入力する場合は、必ずセミコロン（`;`）で区切ってください。
- 入力例: `Pullman, Washington; Moscow, Idaho`

-----

## 任意の項目

CollectionBuilder のメタデータテンプレートにある残りの項目は、CollectionBuilder やその可視化を動かすうえで必須ではありませんが、情報豊かなコレクションにするために使用をおすすめします。
以下に、残りの項目とそれぞれの定義および入力例を示します。

{:.alert .alert-green}
サイトをカスタマイズすれば、メタデータに含めたどのような項目でも CollectionBuilder で扱えます。たとえば、任意の項目を資料のページや一覧ページに表示できます。詳しくは[ページの設定]({{ '/ja/docs/customization/' | relative_url }})のセクションをご覧ください。

### creator:

- リソースの作成に主たる責任を持つ主体を指定する項目です。セミコロン（`;`）で区切ることで、複数の作成者を入力できます。
- 入力例: `Smith, John` または `Smith, John; Doe, Jane`

### description:

- オブジェクトについての簡潔な説明を入力します。1 つのオブジェクトに設定できる description は 1 つだけです。
- 入力例: `Postcard of the Memorial Gymnasium on the University of Idaho campus in Moscow, Idaho.`

### source:

- オブジェクトの由来となる関連コレクションや情報源を指定する項目です。特にデジタル化されたアーカイブズ・コレクションで重要になります。その場合、元の実物アーカイブズ・コレクションの名称をこの項目に入力します。コレクション名、カンマ、所蔵図書館の順に記述してください。
- 入力例: `PG 5, University of Idaho Library Special Collections and Archives`

### identifier:

- オブジェクトの（通常は実物の）由来コレクションによって割り当てられた固有の識別子を保持するための項目です。
- 入力例: `ARG-02-16-1993`

### type:

- 画像、音声、テキストなどのオブジェクトの種別を、1 つまたは 2 つの値で区別します。最低限、[DCMI Type Vocabulary](https://www.dublincore.org/specifications/dublin-core/dcmi-type-vocabulary/2003-02-12/) から選んだ値を 1 つ含めてください。2 つ目の値を使う場合、統制語彙である必要はありませんが、オブジェクトの種別をさらに具体的に示すものにしてください。2 つの値の組はセミコロン（`;`）で区切ります。下の例を参照してください。
- 入力例: `Image;StillImage`, `Image;MovingImage`, `Text`, `Sound`

### language: 

- オブジェクトに関連する言語を示す項目です。言語タグの指定には、[ISO 639-2 Codes for the Representation of Names and Languages](http://www.loc.gov/standards/iso639-2/php/code_list.php) などの統制語彙を使うことが推奨されます。
- 入力例: `eng`, `fra`, `deu`

### rights:

- オブジェクトに関する権利情報を記述する、自由記述の権利表示を含める項目です。
- 入力例: `Educational use includes non-commercial use of text and images in materials for teaching and research purposes. Digital reproduction rights granted by the University of Idaho Library. For other uses beyond free use, please contact University of Idaho Library Special Collections and Archives Department.`

### rightsstatement:

- URI の形式で指定する、標準化された権利表示の項目です。[creativecommons.org](https://creativecommons.org/) の URI または [rightsstatements.org](https://rightsstatements.org/en/) の URI で記述してください。
- 入力例: `http://rightsstatements.org/vocab/NoC-US/1.0/`
