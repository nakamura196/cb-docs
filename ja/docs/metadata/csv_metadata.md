---
title: CSV メタデータ
parent: メタデータ
nav_order: 2
---

# CollectionBuilder-CSV のメタデータ

CollectionBuilder-CSV は、他の CollectionBuilder テンプレートと同じ基本的なメタデータのテンプレートから始まりますが、テンプレートの柔軟性を高めるためにいくつかの技術的な項目が追加されています。

はじめるには、以下の Google Sheets のメタデータテンプレートをコピーします（Google Drive にログインしていることを確認してからテンプレートを開き、"File"（ファイル）メニューをクリックして "Make a Copy"（コピーを作成）を選びます）。

[CollectionBuilder-CSV メタデータテンプレート](https://docs.google.com/spreadsheets/d/1nN_k4JQB4LJraIzns7WcM3OXK-xxGMQhW1shMssflNM/copy?usp=sharing){:.btn .btn-purple target="_blank" rel="noopener"}

このテンプレートは出発点にすぎません。ご自身のコンテンツに関係のある部分だけを入力し、必要に応じて列を自由に追加してください。
既存のメタデータを変換する場合は、CollectionBuilder のテンプレートと**完全に一致させる必要はありません**。
以下の決まりに沿って、必須の項目だけを用意してください。

---------------

## CollectionBuilder-CSV で必須の項目

### objectid:

- CollectionBuilder が各オブジェクト（資料のファイル）を識別するために使う項目です。資料の URL の一部になるため、重複のない文字列にし、すべて**小文字**でスペースや特殊文字を含めないでください。アンダースコア（`_`）とハイフン（`-`）は使えますが、**スラッシュ（`/`）はこの項目で使わないでください**。
- objectid がないオブジェクトはコレクションに表示されません。objectid が重複しているオブジェクトは上書きされます。
- 値の例: `coll002`

### title:

- title 項目は資料の名称を示すために使います。資料を特定できる、短くわかりやすい言葉にしてください。1 つの資料に設定できる title は 1 つだけです。
- *title は技術的には必須ではありませんが、空欄にするとテンプレート上に空白の部分ができます。*
- 値の例: `Haystack Rock`

-----

## 入力を強くおすすめする項目
{: id="strongly-suggested-fields" }

この節で説明する項目は*必須*ではありませんが、入力を強くおすすめします。

### 表示テンプレート（Display Template）

`display_template` 項目は、資料のページの種類と、他のページでの適切な資料の表示方法を選ぶために使います。
テンプレートを設定すると柔軟性が大きく高まり、コレクションのカスタマイズも簡単になります。次に挙げるオブジェクトの置き場所の項目とあわせて、GH など他の CollectionBuilder バージョンとの最大の違いになっています。

### display_template:

- 資料のページに使うテンプレートの種類を指定する*と同時に*、他のページでの表示方法を選ぶ処理にも使われます。
- 空欄の場合、そのオブジェクトは既定の汎用的な資料のページになります。
- `display_template` で使える値は、"_layouts/item/" にあるファイルと対応しています。このフォルダにレイアウトファイルを追加すれば、独自のカスタムテンプレートを作ることもできます。
- 既定で対応している選択肢: `image`, `pdf`, `video`, `audio`, `record`, `item`, `panorama`, `compound_object`, `multiple`。
    - `image`: image_small があればそれを表示し、なければ object_location にフォールバックします。object_location（なければ image_small）を使って画像を全画面で開くギャラリー表示も追加されます。
    - `pdf`: image_small があればそれを表示し、なければ image_thumb、それもなければ PDF アイコンにフォールバックします。
    - `video`: ページ内に動画を埋め込んで表示します。既定では動画ファイル（object_location を src にした `<video>` 要素）、YouTube（object_location のリンクから）、または Vimeo 動画（object_location のリンクから）に対応しています。
    - `audio`: object_location を src にした `<audio>` 要素を使って音声ファイルを埋め込みます。
    - `panorama`: 360 度画像です。資料のページでは JavaScript ベースのパノラマビューア [Panellum](https://pannellum.org/) を使って、画像を 360 度ビューで表示します。
    - `record`: メタデータのみのレコードです。
    - `item`: 汎用的なフォールバック用の資料のページで、"image_thumb" に応じて画像またはアイコンを表示します。
    - `compound_object`: メタデータ上で個別に記述・管理された複数のファイルを含む資料のレコードです。資料のページには、まとめられた資料（CollectionBuilder で対応している任意の種類）がグリッド表示され、それぞれの完全なメタデータとメディアをモーダル画面で順に閲覧できます。親資料と子資料を記述するには、CollectionBuilder の[複合オブジェクトの決まり](#compound-object-display-templates)を使います。
    - `multiple`: メタデータ上で個別に挙げられた複数の画像（絵葉書など）を含む資料のレコードです。資料のページには大きな画像が縦に並んでスクロール表示され、ポップアップのギャラリー機能も付きます。各画像には "title" のみが表示され、完全なメタデータは親レコードについてのみ表示されます。親資料と子資料を記述するには、CollectionBuilder の[複合オブジェクトの決まり](#compound-object-display-templates)を使います。
    - `image_comparison`: 2 枚の画像を比較するためのレコードです。2 枚を重ねて表示し、スライダーを動かしてどちらか一方を見せることができます。親資料と子資料を記述するには、CollectionBuilder の[複合オブジェクトの決まり](#compound-object-display-templates)を使います。
- 詳しくは、ご自身の CollectionBuilder-CSV プロジェクトのリポジトリにある ["docs/item-pages.md"](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/docs/item_pages.md) をご覧ください。

<div class="alert alert-blue" markdown="1">

#### 複合オブジェクトの表示テンプレート
{: id="compound-object-display-templates" }

CollectionBuilder-CSV は複合オブジェクトに対応しています。
「複合オブジェクト」とは、コレクションサイト上で 1 つのまとまった資料として扱い、1 つの資料のページに表示するためのデジタルファイルの集まりで構成された資料のことです。

複合オブジェクトを取り入れるには、メタデータのスプレッドシートでいくつか追加の決まりを守る必要があります。
"compound_object"、"multiple"、"image_comparison" の各表示テンプレートの詳しい使い方は、ドキュメントの[複合オブジェクトの節]({{ '/ja/docs/metadata/compound-objects/' | relative_url }})をご覧ください。

</div>

### オブジェクトの置き場所の項目
{: id="object-location-fields" }

オブジェクトの置き場所の項目は、資料のページや他の可視化ページでファイルのダウンロードや画像表示を行うために使います。

<div class="alert alert-green" markdown="1">

以下の項目は、オブジェクトをどこに置いているかに応じて、[数式とレシピ]({{ '/ja/docs/metadata/object-paths/' | relative_url }})を使ってメタデータのスプレッドシート上で入力できます。
この方法なら、テンプレートのコードを書き換えずに複数の公開元や API からオブジェクトを取り込めるため、サイトのカスタマイズではなくメタデータの作業に集中できます。

オブジェクトには正しいファイルパスまたは URL を指定する必要があります。重要なポイントは以下のとおりです。

- オブジェクトをプロジェクトのリポジトリ内に置いている場合は、フォルダのルートから `/` で始まる相対パスを使います。たとえば、リポジトリの "objects" フォルダに画像がある場合は `/objects/example_object.jpg` と書きます。相対パスはビルド時に完全な URL へ変換されます。"_config.yml" に設定した `baseurl` の値はテンプレートが自動で補うため、含めないでください。
- **外部メディアへの URL は、必ず安全な HTTPS リンクにしてください。** HTTP リンクのメディアは、ブラウザの既定のセキュリティ設定により[混在コンテンツ（mixed content）](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content)としてブロックされる可能性が高く、HTTP の "image_small" や "image_thumb" の画像がサイトのページに表示されなくなります。たとえば、`https://www.lib.uidaho.edu/collectionbuilder/demo-objects/mg101_b6_photographs_01.jpg` は表示されますが、`http://www.lib.uidaho.edu/collectionbuilder/demo-objects/mg101_b6_photographs_01.jpg` はブロックされます。
- 手元の資料を処理するために [Rake generate_derivatives]({{ '/ja/docs/objects/derivatives/#generate-derivatives-rake-task' | relative_url }}) タスクを使うと、処理したすべてのファイルの object_location、image_small、image_thumb の値が入った "object_list.csv" が自動で出力されます。

</div>

### object_location:

- 元の品質のデジタルオブジェクトをダウンロードするための完全な URL、*または*プロジェクト内に資料が含まれている場合は相対パスを指定します。
- ほとんどのオブジェクトには、デジタルファイルをダウンロードしたり別のプラットフォームで開いたりするためのリンクとして `object_location` の値を入れます。
- 資料によっては（`record` 表示テンプレートを使う場合など）、別のサイトへのリンク（*必ずしもファイルのダウンロード用ではない*）を入れることもあります。
- この項目が空欄の場合、その資料はメタデータのみのレコードになります。
- 外部オブジェクトの値の例: `https://digital.lib.uidaho.edu/digital/iiif/expforsav/390/full/max/0/default.jpg`
- プロジェクト内のオブジェクトの値の例: `/objects/demo_002.pdf`
- YouTube オブジェクトの値の例: `https://youtu.be/CVXQ3X6Q8oU`

### image_small:

- オブジェクトを小さめの画像で表したファイルの完全な URL、*または*プロジェクト内にファイルが含まれている場合は相対パスを指定します。
- 小さめの画像は、資料のページや、サムネイルより大きな画像が役立つ可視化ページでオブジェクトを表すために使います。
- 画像以外の資料でも、小さめの画像があると利用者に視覚的な目印（音声のジャケット画像など）を示せて便利です。
- この項目が空欄の場合、その資料は `display_template` または `format` 項目に基づいたアイコンで表されます。
- 一般的な目安として、小さめの画像は幅 800px 程度の JPG 形式にしてください。
- 外部オブジェクトの値の例: `https://digital.lib.uidaho.edu/digital/iiif/expforsav/390/full/pct:40/0/default.jpg`
- プロジェクト内のオブジェクトの値の例: `/objects/small/demo_002_sm.jpg`
- YouTube オブジェクトの値の例: `https://img.youtube.com/vi/CVXQ3X6Q8oU/hqdefault.jpg`

### image_thumb:

- オブジェクトをサムネイルサイズの画像で表したファイルの完全な URL、*または*プロジェクト内にファイルが含まれている場合は相対パスを指定します。
- サムネイル画像は、可視化ページ（トップページ、一覧ページ、地図ページ、年表ページ）で、読み込みが速く扱いやすいファイルサイズでオブジェクトを表すために使います。
- この項目が空欄の場合、テンプレートは `display_template` または `format` 項目に基づいたアイコンでオブジェクトを表します。
- 一般的な目安として、サムネイル画像は幅 450px 程度の JPG 形式にしてください。
- 外部オブジェクトの値の例: `https://digital.lib.uidaho.edu/digital/iiif/expforsav/390/full/pct:20/0/default.jpg`
- プロジェクト内のオブジェクトの値の例: `/objects/thumbs/demo_002_th.jpg`
- YouTube オブジェクトの値の例: `https://img.youtube.com/vi/CVXQ3X6Q8oU/mqdefault.jpg`

### image_alt_text

- 資料の image_small 画像に対する適切なテキスト説明です。代替テキストは `image_small` に対応します（必ずしも `object_location` のファイルそのものではありません）。
- この値は画像要素の "alt" 属性として使われ、アクセシビリティのために重要（かつ必須）です。`image_alt_text` が指定されていない場合、テンプレートは代わりに資料の `description` または `title` の値を使います（多くの場合、利用者にとって理想的ではありません）。
- `image_alt_text` 項目を使うと、資料の内容・種類・目的に応じて丁寧に整えた代替テキストを用意できます。画像の視覚的な内容を簡潔に説明してください（通常は "description" 項目とは異なります）。詳しくは [WAI Images Tutorial](https://www.w3.org/WAI/tutorials/images/) をご覧ください。
- 値の例: `Man standing with pump machinery next to a river with trees and mountains in the distance`

### object_transcript

- 資料の内容を文字起こししたテキストです。動画や音声の資料でよく使われますが、どの種類の資料でも使えます。
- 文字起こしの内容は 2 通りの方法で追加できます。
    1. 項目に全文を値として直接入力します。メタデータの中に文字起こしデータをそのまま置いておける簡単な方法です。ただし、スプレッドシートソフトには通常 1 セルあたりの文字数上限があるため、長い文字起こしには向きません。値を `/` で始めては*いけません*ので注意してください。
    2. プロジェクトのリポジトリ内（通常は "objects" フォルダ）に文字起こしのテキストファイル（.txt または .md）を置き、`object_transcript` の値に相対パスとファイル名を入れます。たとえば `/objects/transcript1.txt` や `/text/demo_01.md` のように書きます。相対パスは*必ず* `/` で始めてください。文字起こしファイルの準備方法は以下をご覧ください。
- 項目の中身または文字起こしファイルの内容は、資料のページ上で Markdown として表示されます。
- セルに直接入れる値の例: `Temperatures 85 to 90 in valleys, 70 to 75 ridges. Minimum humidity 15 to 25 percent valleys and 22 to 32 percent ridges. 20 foot winds at lower elevations Northwest, 5 to 15 miles per hour. Ridge top, Northwest, 5 to 15 miles per hour.`
- 文字起こしテキストファイルを使う値の例: `/objects/demo_003.md`

文字起こしの準備:

- 音声や動画の資料に文字起こしを用意することは、すべての利用者がメディア内の情報にアクセスできるようにするうえで欠かせないアクセシビリティおよび使いやすさの機能です。動画の資料には、動画内の字幕（YouTube や Vimeo で自動生成できます）も*あわせて*用意することを強くおすすめします。
- 文字起こしを作るときは、利用者にどのような情報を伝えるかを考えてください。基本的な文字起こしは音声情報だけを記録します。解説付きの文字起こしでは、話者の言葉以外の視覚情報も記録します。基本的な文字起こしは、自動文字起こしサービスや YouTube からダウンロードした字幕をもとに始め、そこから整えて編集することがよくあります。詳しくは [WAI transcripts tips](https://www.w3.org/WAI/media/av/transcripts/) をご覧ください。
- 文字起こしテキストファイルを準備する手順:
    - 一般的な[ファイル名の命名規則]({{ '/ja/docs/objects/csv-objects/#object-guidelines-for-collectionbuilder-csv' | relative_url }})に従って ".txt" または ".md" ファイルを作成します。元の資料の objectid を使うなど、文字起こしと元の資料が結びつく命名規則にしておくと便利です。
    - プロジェクトのリポジトリ内のフォルダ（"objects" フォルダなど）にファイルを追加します。必要であれば "/objects/transcripts/" のようなサブフォルダにまとめることもできます。
    - Jekyll に処理させるため、ファイルの先頭に YAML フロントマターがあることを確認します（フロントマターの中身は空でもかまいません。つまり `---` 改行 `---` だけで大丈夫です）。
    - `object_transcript` 項目に相対パス（例: `/objects/`）とファイル名を入力します（例: `/objects/demo_003.md`）。
    - サイトのビルド時に、ファイルから文字起こしテキストが読み込まれ、Markdown として表示されます。

### format:

- オブジェクトのメディアタイプを示す項目です。
- 資料に `display_template` や `image_thumb` が設定されていない場合、表示方法を決めるためのフォールバックとして format が使われます。
- この項目の値は [MIME タイプ](https://www.iana.org/assignments/media-types/media-types.xhtml) の規格に沿って、タイプとサブタイプをスラッシュ（`/`）でつないだ形式で入力します。
- よく使われる値:
    - 画像: `image/jpeg`
    - 文書: `application/pdf`
    - 音声: `audio/mp3`
    - 動画: `video/mp4`

------

## 可視化に必要な項目

既定では、CollectionBuilder は以下の項目を使って、地図、年表、そしてコレクション内の主題や場所の出現頻度を反映したワードクラウドといった文脈的な可視化を生成します。

別の項目を使うようにテンプレートをカスタマイズすることもできますが、これらの [Dublin Core](https://www.dublincore.org/resources/userguide/creating_metadata/) に基づく項目をそのまま使うのがたいてい一番簡単です。

**ページ** | **必須の項目** |
地図 | `latitude` と `longitude` |
年表 | `date`（最低限 yyyy） |
主題 | `subject` |
場所 | `location` |

### latitude:

- 資料の南北方向の位置を示す地理座標（緯度）です。詳しくは[地図]({{ '/ja/docs/theme/map/' | relative_url }})の節をご覧ください。
- 値の例: `46.731643`

### longitude:

- 資料の東西方向の位置を示す地理座標（経度）です。詳しくは[地図]({{ '/ja/docs/theme/map/' | relative_url }})の節をご覧ください。
- 値の例: `-117.165625`

- **ヒント:** 資料の緯度・経度は、オンラインの地図サービスで調べることができます。
    - [Google Maps](https://www.google.com/maps/) では、地点を右クリックしてメニューの一番上に表示される緯度・経度を選びます。すると緯度・経度の値がクリップボードにコピーされ、メタデータのスプレッドシートに貼り付けられます。あるいは地図上を左クリックすると、下部のボックスに緯度・経度が表示されます。地点をダブルクリックするとその場所が地図の中央に表示され、URL にも緯度・経度が追加されるので、アドレスバーからコピーできます。
    - [Open Street Map](https://www.openstreetmap.org/) では、地点を右クリックしてメニューから "Show address"（住所を表示）を選びます。左側のパネルに緯度・経度が表示されるので、コピーしてメタデータに貼り付けられます。
    - [iTouch Maps](https://itouchmap.com/?r=latlong) では、おおよその場所を検索するか地図を動かして表示し、Shift キーを押しながらその地点をクリックします。下に緯度・経度が表示されます。

{:.alert .alert-green}
**メタデータに地図の座標がない場合**でも、CollectionBuilder の地図による可視化を試してみたい方のために、練習用としてデータに追加できる[緯度・経度のデモ一覧](https://docs.google.com/spreadsheets/d/1eSj7zfthuc7-ntdnZLqNYETxVa5Z55YK8BPPao53-6w/copy?usp=sharing)を用意しています。

### date:

- 資料に関連する時点を示す項目です。この `date` 項目は並べ替えや年表への表示に使われるため、アーカイブ記述規則に厳密に従った表記ではなく、推定・概算の日付になることがよくあります。日付のより複雑な記述（期間や不確かさなど）は、"date_created" のような別の項目に入れることをおすすめします。
- 日付は `yyyy-mm-dd` の形式で表記してください。これにより、さまざまな年表の可視化が使えるようになります。詳しくは[年表]({{ '/ja/docs/theme/timeline/' | relative_url }})の節をご覧ください。
- そこまではっきりしない日付の場合は、`yyyy-mm` や `yyyy` も使えます。
- 値の例: `1997-07-16`、`1997-07`、`1997`
- （`mm/dd/yyyy` 形式の日付も動作します）

### subject:

- subject 項目には、資料に関連するトピックを入れます。
- この項目では、1 つのレコードに複数の主題を入力できます。各値はセミコロン（`;`）で区切ってください。
- 詳しくは[主題]({{ '/ja/docs/theme/subjects/' | relative_url }})の節をご覧ください。
- 値の例: `Dogs; Cats; Zebras`

{:.alert .alert-red}
*注意:* CollectionBuilder の多くの既定機能が正しく動くように、この項目名は ***'subject'（'subjects' ではありません）*** にする必要があります。この項目のデータから、コレクション内で使われている主題の頻度を可視化するワードクラウドが作られます。

### location:

- 資料と結びついた地理的な場所を示す項目です。subject 項目と同じように、この項目からコレクション内でよく使われている場所のタグクラウドが作られます。詳しくは[場所]({{ '/ja/docs/theme/locations/' | relative_url }})の節をご覧ください。1 つのレコードに複数の場所を入れる場合は、必ずセミコロン（`;`）で区切ってください。
- 値の例: `Pullman, Washington; Moscow, Idaho`

-------

## 任意の項目

CollectionBuilder のメタデータテンプレートにある残りの項目は、CollectionBuilder 本体や可視化機能を動かすために必須ではありませんが、情報豊かなコレクションにするために入力をおすすめします。
残りの項目について、それぞれの定義と例を以下に示します。

{:.alert .alert-green}
サイトをカスタマイズすれば、CollectionBuilder ではメタデータに含めた任意の項目を扱えます。たとえば、資料のページや一覧ページにどの項目でも表示できます。詳しくは[ページの設定]({{ '/ja/docs/customization/' | relative_url }})の節をご覧ください。

### creator:

- creator 項目は、その資料の作成に主として責任を負う主体を示します。複数の作成者を入力する場合は、セミコロン（`;`）で区切ってください。
- 値の例: `Smith, John` または `Smith, John; Doe, Jane`

### description:

- description にはオブジェクトの簡潔な説明を入れます。1 つのオブジェクトにつき説明は 1 つだけにしてください。
- 値の例: `Postcard of the Memorial Gymnasium on the University of Idaho campus in Moscow, Idaho.`

### source:

- source 項目は、そのオブジェクトの元となったコレクションや資料群を示します。デジタル化されたアーカイブコレクションでは特に重要な項目です。その場合、物理的なアーカイブコレクションの名称をこの項目に入力します。入力形式は、コレクション名のあとにコンマを置き、続けて所蔵図書館名を記します。
- 値の例: `PG 5, University of Idaho Library Special Collections and Archives`

### identifier:

- identifier 項目は、オブジェクトの元の（通常は物理的な）コレクションによって割り当てられた固有の識別子を保持するために使います。
- 値の例: `ARG-02-16-1993`

### type:

- オブジェクトの type は、画像・音声・テキストなどの種類を 1 つまたは 2 つの値で区別します。少なくとも 1 つは [DCMI Type Vocabulary](https://www.dublincore.org/specifications/dublin-core/dcmi-type-vocabulary/2003-02-12/) から選んだ値を入れてください。2 つ目の値を使う場合、それは統制語彙である必要はありませんが、オブジェクトの種類をさらに詳しく示すものにしてください。2 つの値の組はセミコロン（`;`）で区切ります。以下の例を参照してください。
- 値の例: `Image;StillImage`、`Image;MovingImage`、`Text`、`Sound`

### language:

- オブジェクトに関連する言語を示す項目です。[ISO 639-2 Codes for the Representation of Names and Languages](http://www.loc.gov/standards/iso639-2/php/code_list.php) のような統制語彙を使って言語タグを指定するのが推奨されます。
- 値の例: `eng`、`fra`、`deu`

### rights:

- rights 項目には、そのオブジェクトに関する権利の情報を説明する自由記述の権利表示を入れます。
- 値の例: `Educational use includes non-commercial use of text and images in materials for teaching and research purposes. Digital reproduction rights granted by the University of Idaho Library. For other uses beyond free use, please contact University of Idaho Library Special Collections and Archives Department.`

### rightsstatement:

- URI の形式で指定する、標準化された権利表示の項目です。[creativecommons.org](https://creativecommons.org/) の URI または [rightsstatements.org](https://rightsstatements.org/en/) の URI で記載してください。
- 値の例: `http://rightsstatements.org/vocab/NoC-US/1.0/`
