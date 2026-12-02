---
title: 複合オブジェクト
parent: メタデータ
nav_order: 8
---
# 複合オブジェクト

「複合オブジェクト」とは、コレクションのサイト上で 1 つのまとまった資料として扱い、1 つの資料のページに表示することを意図した、一連のデジタルファイルから構成される資料のことです。

実際に動作している複合オブジェクトの例は、[CollectionBuilder-CSV のデモサイト](https://compound-1lqv.onrender.com/)や[CollectionBuilder-GH のデモサイト](https://collectionbuilder.github.io/collectionbuilder-gh/)をご覧ください。また、メタデータのスプレッドシートで複合オブジェクトがどのように表されているかの例として、[CollectionBuilder-CSV](https://docs.google.com/spreadsheets/d/1UNwl02r3fB-ybiKqb3SY4K30Tf4_rY_NOv5_o5WtVoY/edit?usp=sharing) と [CollectionBuilder-GH](https://docs.google.com/spreadsheets/d/1C1ZV3VrawKRLYUtemUdi8hLbhJw2yhn6kv-xv6_HaNk/copy?usp=sharing) のデモ用複合オブジェクトメタデータシートもご覧ください。

CollectionBuilder には、"compound_object" と "multiple" という 2 種類の複合オブジェクト表示が標準で用意されています。

複合オブジェクトと multiple は CollectionBuilder-CSV と CollectionBuilder-GH の両方で使えますが、実装の手順は 2 つのテンプレートで少し異なります。
CollectionBuilder-CSV では、これらの値（`compound_object`、`multiple` など）を複合オブジェクトのレコードの "display_template" 項目に入力します。
CollectionBuilder-GH では、複合オブジェクトのレコードの "format" 項目に入力します。

## "parentid" を使った複合オブジェクトのメタデータ設計

複合オブジェクトを取り入れるには、メタデータのスプレッドシートにいくつか追加の決まりごとが必要になります。

複合オブジェクトではないコレクションの資料では、各オブジェクト（資料のファイル）はメタデータのスプレッドシートの 1 行で表されます。
複合オブジェクトはこれと異なり、メタデータ上で複数行、すなわち 1 つの親行と 1 つ以上の子行で表されます。
親行は複合オブジェクトの資料全体を記述し、各子行はその複合オブジェクトに含まれる個々の子オブジェクトを記述します。
子行は "parentid" 項目を通じて親行と結び付けられます。この項目には、親の "objectid" の値と一致する値を入れます。

最終的に、関連するすべての子行が 1 つの資料のページにまとめて表示されます。

この方法を使うと、メタデータの任意の項目を使って、各子オブジェクトを個別に詳しく記述することも（記述しないことも）できます。
また、CONTENTdm のようなプラットフォームから「ページ単位」のメタデータを含む既存のメタデータを書き出す場合にも便利です。
この一般的なルールは柔軟性が高く、他のカスタム資料タイプを構造化するときにも役立ちます。

### parentid のメタデータ規約

複合オブジェクトを含めるには、メタデータのスプレッドシートで次の規約を使います。

- メタデータのスプレッドシートに "parentid" 項目を追加します。
- 複合オブジェクトではない資料や親資料では、"parentid" 項目は空欄のままにします。
- 各複合オブジェクトにつき、親のメタデータレコードを 1 つ作成します。
    - 親の "parentid" は空欄にします。
    - 親には、複合オブジェクト用の "display_template" の値（`compound_object`、`multiple`、`image_comparison`、または他のカスタムタイプ）を使います。*注:* CB-GH では、この値は "display_template" ではなく "format" 項目に入れます。
    - 親の image_thumb と image_small に指定した画像が、すべての可視化でその資料を代表する画像として使われます（CB-GH ではアイコンのみになります）。
    - 親行から、サイト内に資料のページが生成されます。
- 関連する各子資料を表すため、子のメタデータレコードを作成します。
    - 子には（すべての資料と同じく）固有の "objectid" が必要です。
    - 子には、親の "objectid" と一致する "parentid" の値が必要です。例えば、親の "objectid" が `example002` の場合、関連するすべての子は "parentid" 項目に `example002` を入れます。
    - 子レコードの "display_template"（CB-GH の場合は "format"）には、その資料の種類に応じた値（通常の資料と同じもの）を入れます。CB-CSV については [display_template の選択肢]({{ '/ja/docs/metadata/csv_metadata/#display_template' | relative_url }})、CB-GH については [format の選択肢]({{ '/ja/docs/metadata/gh_metadata/#format' | relative_url }}) を参照してください。
    - 子行からはサイト内に単独の資料のページは生成されず、親の資料のページにのみ読み込まれます。

## 表示テンプレート

CollectionBuilder には、複合オブジェクト形式のメタデータ構造を活用する標準の display_template の値がいくつか用意されています。
これらの display_template の値は、親資料にのみ適用されます。
子資料には、通常それぞれのメディアタイプ（画像、PDF、動画など）に基づいた独自の display_template を使います。

### compound_object

"compound_object" の資料には、CollectionBuilder が扱う任意のメディアタイプ（image、pdf、video、audio、panorama（CB-CSV のみ）、record）のオブジェクトを含めることができます。

- display_template (CB-CSV) または format (CB-GH) の値が `compound_object` である親資料は、各子オブジェクトのサムネイルを表すカードのグリッドを備えた資料のページを生成します。子のサムネイルをクリックすると、子オブジェクトのページがモーダルとして開きます。子のモーダルには個別の資料のページと似た機能がありますが、複合オブジェクトの親の文脈は保たれます。
- "compound_object" の活用例:
    - **スクラップブック**: デジタル化したスクラップブックを表す場合、1 つの複合オブジェクトに 25 ページ分のページや写真を含めることができます。親の複合オブジェクトのメタデータレコードにはスクラップブック全体の詳しい情報を記載し、子オブジェクトのメタデータレコードには各ページや写真に固有の情報だけを記載します。
    - **オーラル・ヒストリー**: オーラル・ヒストリーの複合オブジェクトには、音声、動画、文字起こし、ポートレート写真など、1 つのインタビューから派生したさまざまなファイルを含めることができます。
    - **ギャラリー**: ギャラリーの複合オブジェクトには、1 つのイベントで撮影された一連の画像を、それぞれ独立したメタデータで個別に記述して含めることができます。

### multiple

"multiple" の資料は、1 つの資料のページにまとめて表示する一連の画像です。

- display_template (CB-CSV) または format (CB-GH) の値が `multiple` である親資料は、子オブジェクトを大きな画像として縦に並べ、ページを下にスクロールして閲覧できる資料のページを生成します。子オブジェクトには個別のページやモーダルは*ありません*。代わりに、子の画像をクリックすると、画像のスポットライトギャラリーが開きます。各子オブジェクトの個別メタデータは表示*されません*。
- "multiple" の活用例:
    - **絵はがき**: "title" の値以外に個別のメタデータ記述がない、絵はがきの表面と裏面の画像。
    - **3D の考古資料**: "title" の値以外に個別のメタデータ記述がない、考古資料の標準的な視点からの画像（例えば、器の「上面」「底面」「側面」など）。
    - **ギャラリー**: "title" の値以外に個別のメタデータ記述がない、1 つのイベントの写真。

{:.alert .alert-blue }
"multiple" の display_template (CB-CSV) または format (CB-GH) は、子ファイルに独自のメタデータが*不要*な場合に適しています。既定では、子ファイルの "title" だけが資料のページに表示され、子ファイルのその他のメタデータはすべて無視されます。

### image_comparison

"image_comparison" の資料は、2 枚の画像を重ねて表示し、スライダーを動かして一方または他方を見せられるようにしたものです。
このレイアウトは、TAMU Library のために markpbaggett が作成した 2 枚の画像を比較するための軽量なウェブコンポーネントライブラリである [Before-After Image Comparison Slider](https://github.com/markpbaggett/before-after)（Knight Labs の JuxtaposeJS に着想を得たもの）を使用しています。
この機能は 2 枚の画像資料でのみ動作するため、合計 3 行（親 1 行と子 2 行）になります。

- 親資料の "display_template" には `image_comparison` を指定します。
    - 比較内容の説明をメタデータの項目に入力します。
    - "object_location" 列は空欄にします。
- 2 つの子レコードの "display_template" には `image` を指定します。
    - 通常の画像資料と同様にメタデータの項目を入力します。
    - 子のメタデータは折りたたみ表示になります。

すべての "image_comparison" 資料のレイアウトを設定するフロントマターのオプションについては、"_layouts/item/image_comparison.html" の先頭にあるコメントを確認してください。
主なオプションは 2 つあり、"slider"（画像比較が資料のページのメイン表示になる）と "side-by-side"（2 枚のサムネイル画像と、画像比較を全画面モーダルで開くボタンが表示される）です。

## 可視化の設定オプション

"theme.yml" の "Compound Objects" オプションを設定することで、地図ページ、年表ページ、データページ、カルーセル、一覧ページ、検索ページに複合オブジェクトの子資料を表示するかどうかを切り替えられます。

Compound Objects のオプションを `true` に設定すると、各子資料が該当するページに個別に表示されます。
`false` に設定すると、親レコード（とそのメタデータ）だけが該当するページに表示されます。
その場合でも、子オブジェクトには親の資料のページからアクセスできます。
