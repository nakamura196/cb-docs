---
title: CSV におけるオブジェクトの置き場所のレシピ
# Constructing Object Paths
parent: メタデータ
nav_order: 9
---

# CollectionBuilder-CSV のオブジェクトの置き場所項目を生成するレシピ

CollectionBuilder-CSV プロジェクトのメタデータ CSV には、資料のダウンロードリンクを追加したり画像を表示したりするために使われる 3 つの[オブジェクトの置き場所項目]({{ '/ja/docs/metadata/csv_metadata/#object-location-fields' | relative_url }})（"object_location"、"image_small"、"image_thumb"）が含まれています。
これらの項目は、メタデータのスプレッドシートを作業する際に、外部 API や内部の命名パターンを活用して数式で入力できる場合が多くあります。

このセクションでは、よくある資料の種類や置き場所について、各項目の値を求めるレシピの例を紹介します。

- [自分でホストするオブジェクト（資料のファイル）](#example-paths-for-self-hosted-objects)
- [YouTube オブジェクト](#path-for-youtube-objects)
- [Vimeo オブジェクト](#path-for-vimeo-objects)
- [IIIF 画像](#path-for-iiif-images)
- [Internet Archive オブジェクト](#path-for-internet-archive-objects)
- [CONTENTdm オブジェクト](#path-for-contentdm-objects)

------

## 自分でホストするオブジェクトのパス例
{: id="example-paths-for-self-hosted-objects" }

画像や PDF のオブジェクトを入れたフォルダを準備し、Rake タスクを使って派生画像を生成する詳しい手順については、[オブジェクトの派生画像]({{ '/ja/docs/objects/derivatives/' | relative_url }})のセクションをご覧ください。
そこで説明されている決まりに従えば、オブジェクトと派生画像をどこに置くべきか把握できます。

オブジェクトをプロジェクトのリポジトリ内（つまり "objects" フォルダ内）でホストしている場合は、相対パスを使えます。
オブジェクトを外部のフォルダ（つまり別のサーバ上の場所）でホストしている場合は、その場所への完全な URL を使います。
たとえば、次のようになります。

- "object_location"
    - プロジェクト内のオブジェクトの場合: `/objects/demo_002.pdf`
    - 外部でホストしているオブジェクトの場合: `https://example-host.org/collection/demo_002.pdf`
    - レシピ: `https://example-host.org/collection/` + "filename"
- "image_small"
    - プロジェクト内のオブジェクトの場合: `/objects/small/demo_002_sm.jpg`
    - 外部でホストしているオブジェクトの場合: `https://example-host.org/collection/small/demo_002_sm.jpg`
    - レシピ: `https://example-host.org/collection/small/` + "拡張子を除いたファイル名" + `_sm.jpg`
- "image_thumb"
    - プロジェクト内のオブジェクトの場合: `/objects/thumbs/demo_002_th.jpg`
    - 外部でホストしているオブジェクトの場合: `https://example-host.org/collection/thumbs/demo_002_th.jpg`
    - レシピ: `https://example-host.org/collection/thumbs/` + "拡張子を除いたファイル名" + `_th.jpg`

------

## YouTube オブジェクトのパス
{: id="path-for-youtube-objects" }

YouTube の動画資料は、メタデータの項目 [display_template]({{ '/ja/docs/metadata/csv_metadata/#display_template' | relative_url }}) に `video` を指定することで、資料のページで表示できます。
メタデータの項目 "object_location" には、YouTube 動画の完全なリンクを入力してください。
必要に応じて、以下の API レシピを使って "image_small" と "image_thumb" の項目を入力してください。

"image_small" と "image_thumb" の項目は、YouTube の画像 API を使って入力できます。
この API は Google による公式ドキュメントが十分に整備されていませんが、多くのサイトや JS ライブラリで使われています。詳細は以下をご確認ください。

ほとんどの CB コレクションでは、レシピは次のようになります。

- "object_location"
    - YouTube 動画の完全なリンク
    - レシピ: `https://youtu.be/` + "youtubeid"
    - 例: `https://youtu.be/CVXQ3X6Q8oU`
- "image_small"
    - 最高画質の YouTube 画像 API
    - レシピ: `https://img.youtube.com/vi/` + "youtubeid" + `/maxresdefault.jpg`
    - 例: `https://img.youtube.com/vi/CVXQ3X6Q8oU/maxresdefault.jpg`
- "image_thumb" = 高画質の YouTube 画像 API
    - レシピ: `https://img.youtube.com/vi/` + "youtubeid" + `/hqdefault.jpg`
    - 例: `https://img.youtube.com/vi/CVXQ3X6Q8oU/hqdefault.jpg`

### YouTube 画像 API

上記のレシピ案がコレクションでうまく動かない場合に備えて、YouTube 画像 API についての詳しい情報を以下に示します。
YouTube で自動生成される画像がニーズに合わない場合は、動画のスクリーンショットや書き出しを使って、自分で手動で派生画像を作成することもできます。

基本的には、既定のサムネイルを 4 種類のサイズで取得できるほか、動画内の異なる時点から切り出された小さめのサムネイルを 4 枚取得できます。
ドメインには "img.youtube.com" または "i3.ytimg.com" を使用できます。
以下のレシピでは、`[youtubeid]` をご自身の動画の ID に置き換えてください。

既定の画像:

- サムネイル 120x90、`https://img.youtube.com/vi/[youtubeid]/default.jpg`
- 中画質 320x180、`https://img.youtube.com/vi/[youtubeid]/mqdefault.jpg`
- 高画質 480x360、`https://img.youtube.com/vi/[youtubeid]/hqdefault.jpg`
- SD 640x480（すべての動画で利用できるわけではありません）、`https://img.youtube.com/vi/[youtubeid]/sddefault.jpg`
- 最高画質 1280×720（または 1920x1080？ すべての動画で利用できるわけではありません）、`https://img.youtube.com/vi/[youtubeid]/maxresdefault.jpg`

自動生成サムネイル:

- 既定のサムネイル、480x360、`https://img.youtube.com/vi/[youtubeid]/0.jpg`
- 候補 120x90、`https://img.youtube.com/vi/[youtubeid]/1.jpg`
- 候補 120x90、`https://img.youtube.com/vi/[youtubeid]/2.jpg`
- 候補 120x90、`https://img.youtube.com/vi/[youtubeid]/3.jpg`

より細かく制御したい場合は [YouTube Data API](https://developers.google.com/youtube/v3/) を使用できますが、アクセスするには API キーが必要です。

------

## Vimeo オブジェクトのパス
{: id="path-for-vimeo-objects" }

Vimeo の動画資料は、メタデータの項目 [display_template]({{ '/ja/docs/metadata/csv_metadata/#display_template' | relative_url }}) に `video` を指定することで、資料のページで表示できます。
メタデータの項目 "object_location" には、Vimeo 動画の完全なリンクを入力してください。

Vimeo には公式ドキュメント化されたサムネイル API がありません。
1 つの方法として、スクリーンショットを作成して派生画像として使うことができます。image_thumb を空欄のままにすると、その資料は動画アイコンで表示されます。

------

## IIIF 画像のパス
{: id="path-for-iiif-images" }

多くのリポジトリや画像サーバは [IIIF Image API](https://iiif.io/api/image/3.0/) に対応しており、URL を使ってさまざまなサイズの画像を取得するための標準化された方法を提供しています。
IIIF のレシピを使えば、コレクションの資料の "object_location"、"image_small"、"image_thumb" を入力できます。

IIIF API を使うには、サーバのベース URL と各資料の画像識別子（identifier）を知る必要があります。
ベース URL には通常、ドメインに加えてサービスポイントを示すプレフィックスが含まれることがあります。
たとえば、Internet Archive の IIIF ベース URL は `https://iiif.archive.org/image/iiif/3/` です。
画像識別子はシステム内部の一意な ID であり、利用しているシステムから確認する必要があります。

IIIF の画像リクエストは次のパターンに従います。
`https://{server}{/prefix}/{identifier}/{region}/{size}/{rotation}/{quality}.{format}`

CB で使う場合、ほとんどは region = `full`、rotation = `0`、quality = `default`、format = `.jpg` となります。
"object_location"、"image_small"、"image_thumb" で変わるのは size の指定だけです。

- "object_location"
    - フルサイズ画像
    - レシピ: baseurl + identifier + `/full/max/0/default.jpg`
    - 例: `https://iiif.archive.org/image/iiif/3/mma_wheat_field_with_cypresses_436535%2f436535.jpg/full/max/0/default.jpg`
- "image_small"
    - 幅 800px
    - レシピ: baseurl + identifier + `/full/800,/0/default.jpg`
    - 例: `https://iiif.archive.org/image/iiif/3/mma_wheat_field_with_cypresses_436535%2f436535.jpg/full/800,/0/default.jpg`
- "image_thumb"
    - 幅 450px
    - レシピ: baseurl + identifier + `/full/450,/0/default.jpg`
    - 例: `https://iiif.archive.org/image/iiif/3/mma_wheat_field_with_cypresses_436535%2f436535.jpg/full/450,/0/default.jpg`

元のフルサイズ画像が、リクエストしたサイズよりも小さい場合は問題が起きることがあります。
画像の幅が 450 ピクセル未満の場合は、すべての画像サイズ指定に `max` を使うのがよいでしょう。
あるいは、ほとんどのサーバは `/^450,/` のようにサイズに `^` を付けて画像を拡大する指定に対応していますが、画像がぼやける可能性が高い点にご注意ください。

標準規格ではあるものの、多くの IIIF サーバには特有の癖があります。
細部が少しずつ異なる代表的な 2 つのサービス、Internet Archive と CONTENTdm について以下で説明します。

### IIIF ビューア

場合によっては、既定の "image" display_template ではなく、IIIF ビューアで画像を表示したいこともあるでしょう。

ビューアを使うには、資料の "manifest.json" ファイルへの完全な URL が必要になり、これを "object_location" の項目に入力します。
レシピは通常、次のパターンに従います。

- "object_location"
    - IIIF の manifest.json への URL
    - レシピ: base url + identifier + `/manifest.json`
    - 例: `https://iiif.archive.org/iiif/3/aladoren00newbuoft/manifest.json`

この場合も、上記の IIIF レシピや手動で作成した画像を使って、"image_small" と "image_thumb" に適切な派生画像を用意する必要があります。

"object_location" に manifest.json の URL を入力したら、IIIF ビューアを使って資料を表示する新しい display_template を作成します（または既定の "image" display_template を変更します）。
CB には、このような用途に使える [Universal Viewer](https://github.com/UniversalViewer/universalviewer) を組み込んだ include である "_includes/item/iiif-manifest-universal-viewer.html" が用意されています。

カスタムの display_template を設定するには、"_layouts/item/image.html" をコピーして "_layouts/item/iiif_image.html" のような新しいファイルを作成します（すべての "image" 資料で manifest.json を使う場合は、"_layouts/item/image.html" を直接編集します）。
ファイル内の次の行を、

`{% raw %}{% include item/image-gallery.html %}{% endraw %}`

代わりに iiif-manifest-universal-viewer の include を使うように変更します。

`{% raw %}{% include item/iiif-manifest-universal-viewer.html %}{% endraw %}`

注: Universal Viewer は、IA や広範なアクセスを許可する設定になっている他のソースから読み込んだ manifest.json で動作します。
しかし、他の多くのサーバでは、リモートのマニフェストを読み込もうとすると CORS の問題が発生し、何も読み込まれません。
考えられる回避策として、マニフェストをダウンロードしてファイル名を変更し、プロジェクト内に直接配置することで CORS を回避する方法があります。
その場合、"object_location" には `/objects/example.json` のように、ローカルに置いたマニフェストのコピーを参照させます。

------

## Internet Archive オブジェクトのパス
{: id="path-for-internet-archive-objects" }

[Internet Archive](https://archive.org/) の画像資料には、標準の IIIF API 経由でアクセスできます。
詳しくは [IA IIIF ドキュメント](https://iiif.archive.org/iiif/documentation)をご確認ください。
この方法を使えば、プロジェクト内にオブジェクトを一切保存することなく、画像や書籍の資料を CB コレクションに追加できます。
ご自身の資料を IA にアップロードすることも、既存の IA 資料を選んで展示サイト用にキュレーションすることもできます。
IA のインターフェースは閲覧しやすくはなく、資料のページをカスタマイズすることもできないため、キュレーションしたコレクションに文脈を添える手段として CB を使うのは優れた選択肢です。

### 単一画像の資料

標準的な CB の構成に従う単一画像の資料では、IIIF レシピを使って "object_location"、"image_small"、"image_thumb" の各項目の画像 URL を作成します。
レシピを使うには画像識別子が必要になりますが、IIIF 用の識別子を作るには資料の ID に加えて個別のファイル名が必要になるため、少し手間がかかります。

- **ID:**
    - IA の資料 ID は、資料ページの URL の末尾の部分です。
    - 例: URL が "https://archive.org/details/mma_wheat_field_with_cypresses_436535" の場合、ID は `mma_wheat_field_with_cypresses_436535` です。
- **ファイル名:**
    - ファイル名は、資料のページにある "Download Options"（ダウンロードオプション）ボックスで確認できます。"Show all"（すべて表示）をクリックすると、さまざまなファイルが一覧表示されます。メインの JPG ファイルを探してください（見慣れないファイル名になっていることもあります）。ダウンロード一覧に表示されているファイル名を確認するか、ダウンロードリンクをコピーしてファイル名を取得できます。
    - 例: [サンプル資料のダウンロードページ](https://archive.org/download/mma_wheat_field_with_cypresses_436535)を開くと、ファイル名が `436535.jpg` であることがわかります。
    - この方法は、書籍や複数画像からなる資料から個別の画像を参照するときにも使えます。ダウンロードファイル一覧を見ると、画像は zip フォルダの中に入っています（通常は JP2 版を探します）。ダウンロード一覧に表示されるフォルダの各階層を、エスケープしたスラッシュ `%2f` で区切ってつなげます。
    - 例: この[書籍資料](https://archive.org/details/aladoren00newbuoft)の表紙を取得する場合、ファイル名は `%2faladoren00newbuoft_jp2.zip%2faladoren00newbuoft_jp2%2faladoren00newbuoft_0001.jp2`（zip ファイル、フォルダ、ファイル名の順）となります。一般的には、この情報は manifest.json から取得するほうが簡単です。
    - *別の方法として、*`https://iiif.archive.org/iiif/` + 資料 ID + `/info.json` のパターンで資料の "info.json" を確認して IIIF 識別子を見つけることもできます。この JSON には "@id" という項目があり、"https://iiif.archive.org/image/iiif/2/" に続く部分が完全な識別子になっています。なお、"info.json" は単一画像の資料でのみ利用できます。
    - 例: `https://iiif.archive.org/iiif/mma_wheat_field_with_cypresses_436535/info.json`
- **識別子（Identifier）:**
    - IIIF 用の識別子は、ID とファイル名をエスケープしたスラッシュ `%2f` でつないだものです。この値を IIIF レシピで使います。
    - 例: `mma_wheat_field_with_cypresses_436535%2f436535.jpg`

識別子がわかったら、標準の IIIF レシピを使って適切なサイズの画像を取得する URL を作成できます。

- "object_location"
    - フルサイズ画像
    - レシピ: `https://iiif.archive.org/image/iiif/3/` + identifier + `/full/max/0/default.jpg`
    - 例: `https://iiif.archive.org/image/iiif/3/mma_wheat_field_with_cypresses_436535%2f436535.jpg/full/max/0/default.jpg`
- "image_small"
    - 幅 800px
    - レシピ: `https://iiif.archive.org/image/iiif/3/` + identifier + `/full/800,/0/default.jpg`
    - 例: `https://iiif.archive.org/image/iiif/3/mma_wheat_field_with_cypresses_436535%2f436535.jpg/full/800,/0/default.jpg`
- "image_thumb"
    - 幅 450px
    - レシピ: `https://iiif.archive.org/image/iiif/3/` + identifier + `/full/450,/0/default.jpg`
    - 例: `https://iiif.archive.org/image/iiif/3/mma_wheat_field_with_cypresses_436535%2f436535.jpg/full/450,/0/default.jpg`

### 書籍と画像向けの IA 埋め込みまたは IIIF ビューア

IA の資料に対して CB 既定の "image" display_template を使う代わりに、IA の埋め込み表示や IIIF ビューアで資料を表示することもできます。

Internet Archive の書籍、PDF、動画、音声の資料では、埋め込みオプションを使うのが最も簡単です。
これは ["_includes/item/ia-embed.html"](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/_includes/item/ia-embed.html) で利用できます。
"object_location" には IA の資料ページの URL を指定し、ia-embed の include を使ってカスタムの display_template を作成します。

あるいは、単一画像、複数画像、書籍の資料では、IIIF の "manifest.json" を使って IIIF ビューアで資料を表示することもできます。
"object_location" には "manifest.json" ファイルへの完全な URL を指定し、iiif-manifest-universal-viewer の include を使ってカスタムの display_template を作成します（上記の IIIF のセクションを参照してください）。
レシピはすべての資料タイプで同じパターンになります。

- "object_location"
    - IIIF の manifest.json への URL
    - レシピ: `https://iiif.archive.org/iiif/3/` + 資料 ID + `/manifest.json`
    - 例: "https://archive.org/details/aladoren00newbuoft" にある書籍資料のページの場合、IIIF マニフェストは `https://iiif.archive.org/iiif/3/aladoren00newbuoft/manifest.json` になります。

この場合も、上記の IIIF レシピや手動で作成した画像を使って、"image_small" と "image_thumb" に適切な派生画像を用意する必要があります。

------

## CONTENTdm オブジェクトのパス
{: id="path-for-contentdm-objects" }

CONTENTdm API を使えば、任意の CONTENTdm リポジトリから表示用画像やダウンロード用ファイルを取得できます。
API を使うには、各オブジェクトの "Collection Alias" と "CONTENTdm number" を知る必要があります。

- **Collection Alias**
    - CONTENTdm によって割り当てられるパスで、CONTENTdm Admin の "Collections > Profile"（コレクション > プロフィール）ページで確認するか、ウェブ上のコレクションの URL を見て確認できます。
    - 例: "https://cdm17254.contentdm.oclc.org/digital/collection/ui_ep/search" の場合、Collection Alias は "/collection/" の後ろにある `ui_ep` になります。
- **CONTENTdm number**
    - コレクション内の各資料に割り当てられる個別の識別子です。*CONTENTdm number* の値は、CONTENTdm からコレクションのメタデータをエクスポートすると既定でメタデータに含まれます。
    - 例: `1`

メタデータに "Collection Alias" と "CONTENTdm number" の列が揃えば、Google Sheets や OpenRefine の数式を使い、CDM の各 API に基づいて資料の種類ごとに "object_location"、"image_small"、"image_thumb" の列を入力できます。
一般的には、画像オブジェクトには IIIF を使い、画像以外の資料には CDM の "utils" API を使うのが最適です。

- [CONTENTdm API リファレンス](https://help.oclc.org/Metadata_Services/CONTENTdm/Advanced_website_customization/API_Reference/CONTENTdm_API)
- [CONTENTdm IIIF API リファレンス](https://help.oclc.org/Metadata_Services/CONTENTdm/Advanced_website_customization/API_Reference/IIIF_API_reference)
- [IIIF Image API 2.1.1](https://iiif.io/api/image/2.1/)

### CDM utils

この API は CONTENTdm 独自のもので、リポジトリから画像やダウンロード用ファイルを取得するために使われます。
CollectionBuilder では次の呼び出しを使用します。

- [GetThumbnail](https://www.oclc.org/support/services/contentdm/help/customizing-website-help/other-customizations/contentdm-api-reference/getthumbnail.en.html#par_text_4c0f) - リポジトリ内の任意のオブジェクトのサムネイルを提供します。`/utils/getthumbnail/collection/alias/id/pointer`
- [GetFile](https://www.oclc.org/support/services/contentdm/help/customizing-website-help/other-customizations/contentdm-api-reference/getfile.en.html#par_text_6545) - PDF オブジェクトのダウンロードリンクを提供します。`/utils/getfile/collection/alias/id/pointer/filename/name`
- [GetStream](https://www.oclc.org/support/services/contentdm/help/customizing-website-help/other-customizations/contentdm-api-reference/getstream.en.html#par_text_2d39) - 動画・音声オブジェクトのダウンロードおよび再生可能なリンクを提供します。`/utils/getstream/collection/alias/id/pointer`

### CDM IIIF

CONTENTdm は画像に対してのみ IIIF API に対応しています（つまり、PDF ファイルや動画などのオブジェクトでは動作しません）。

IIIF の標準形式は次のとおりです。
`{scheme}://{server}{/prefix}/{identifier}/{region}/{size}/{rotation}/{quality}.{format}`

CDM では次のようになります。
`https://cdm17254.contentdm.oclc.org/digital/iiif/psychiana/548/full/pct:50/0/default.jpg`

最大サイズを取得する例:
`https://cdm17254.contentdm.oclc.org/digital/iiif/psychiana/548/full/max/0/default.jpg`

画像情報を取得する例: `https://cdm17254.contentdm.oclc.org/digital/iiif/psychiana/548/info.json`

### CDM IIIF の注意点

CONTENTdm の IIIF 実装にはいくつか制限があります。

- Size パラメータに `!w,h` を指定しても動作せず、代わりに `max` が返されます。
- Size パラメータの `pct:` に 10% 未満の値を指定しても動作せず、エラーメッセージが返されます。
- Size パラメータの `w,h` で指定したピクセル数のいずれかが元のフル画像の実際の寸法より大きい場合、エラーメッセージが返されます。

こうした制限があるため、最も失敗しにくい方法として、ほとんどの API 呼び出しで `pct:` を使用しています。
ただし、CDM 上の元画像が極端に大きい、または小さい場合は、theme.yml で指定するパーセント値を調整する必要があります。
スキャン品質が混在しているコレクションでは、可視化画面で画像サイズがばらつくことがあり、解決するには API を試しながら調整が必要になる場合があります。
