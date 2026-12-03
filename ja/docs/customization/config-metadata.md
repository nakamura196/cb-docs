---
title: メタデータ
parent: ページの設定
nav_order: 2
---

# メタデータ / 資料のページの設定 (config-metadata.csv)

作成されるページ数で見れば最も重要な CSV ファイルである "_data/config-metadata.csv" は、資料のメタデータがウェブページ上でどのように表示されるかを制御します。
また、裏側のコードに含まれる機械可読なメタマークアップの設定も行います。

各列の説明は以下のとおりです。参考として[例](#example)も載せています。

### field: 

- この変数は、コレクションのメタデータに記載されている項目に対応します。たとえば、"original-collection" というメタデータの項目がある場合、ここには `original-collection` と入力します。

### display_name: 

- この変数は、資料のページ上でその項目をどのように表示したいかを指定します。上の例でいえば、"original-collection" という項目を資料のページ上で "Original Archival Collection" と表示したい場合、2 列目に `Original Archival Collection` と入力します。

### browse_link: 

- *選択肢*: `true` または空欄のまま。
- このオプションは、その要素を資料のページから一覧ページへ戻るリンクとして表示するかどうかを制御します。"subject" のように複数の値（セミコロン区切り）を含むことが多い項目に最も役立ちます。たとえば、"subject" 項目の各主題を個別のリンクに分けたい場合は、"_data/config-metadata.csv" の 3 列目に `true` と入力します。

### external_link: 

- *選択肢*: `true` または空欄のまま。
- このオプションは、その要素を資料のページから外部の別ページ（またはコレクション内の別ページ）への外部リンクとして表示するかどうかを制御します。"rightsstatement" のようにリンクのみが入る項目に最も役立ちます。メタデータの値はリンクだけにする必要があります。余計なテキストや空白が入っていると、ページ上のリンクが壊れてしまいます。


------

以下の 2 つのオプションは **CSV 版のみ**で使用されます。コレクション自体を動かすために必須ではなく、表示にも影響しません。
ただし、これらのオプションを設定すると、各資料のページに充実した機械可読なマークアップが追加され、検索エンジンからオブジェクト（資料のファイル）が見つかりやすくなります。

### dc_map: 

- *選択肢:* 接頭辞 `DCTERMS` に続けて、[DC Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) 名前空間のプロパティ名を `DCTERMS.term_from_terms_namespace` のように記述します。
- このオプションを使うと、メタデータの項目を Dublin Core のプロパティに対応づけ、機械可読なメタマークアップとして追加できます。先ほどの例を続けると、"original-collection" 項目を [Dublin Core Source](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/#http://purl.org/dc/terms/source) として読み取られるように対応づけたい場合、3 列目に `DCTERMS.source` と入力します。
- 対応づけが推奨される項目には、次のようなものがあります。
    - `DCTERMS.title`
    - `DCTERMS.creator`
    - `DCTERMS.date`
    - `DCTERMS.description`
    - `DCTERMS.subject`
    - `DCTERMS.type`
    - `DCTERMS.rights`

### schema_map:

- *選択肢:* Schema の [CreativeWork](https://schema.org/CreativeWork) 型の任意のプロパティ名。この値はそのまま Schema の JSON-LD マークアップに変換されるため、プロパティ名を正確にコピーしてください。
- [Schema](https://schema.org/) は、検索エンジンがウェブページの内容をよりよく理解できるように、構造化されたセマンティックマークアップを提供するための標準規格です。このオプションを使うと、オブジェクトのメタデータをもとにした JSON-LD 形式の Schema マークアップを資料のページに追加できます。
- 対応づけが推奨される項目には、次のようなものがあります。
    - `headline`（タイトルに相当）
    - `creator`
    - `dateCreated`
    - `description`
    - `keywords`
    - `contentLocation`
    - `encodingFormat`（CollectionBuilder の資料における [format]({{ '/ja/docs/metadata/gh_metadata/#format' | relative_url }}) 項目に対応します）
    - `license`（標準化された権利表記の URL に対してのみ使用してください）

------

## 例
{: id="example" }

```
field,display_name,browse_link,external_link,dc_map,schema_map
title,Title,,,DCTERMS.title,headline
creator,Creator,,,DCTERMS.creator,creator
date,Date Created,,,DCTERMS.date,dateCreated
description,Description,,,DCTERMS.description,description
subject,Subjects,true,,DCTERMS.subject,keywords
location,Location,,,,contentLocation
latitude,Latitude,,,,
longitude,Longitude,,,,
source,Source,,,,
identifier,Source Identifier,,,,
type,Type,,,DCTERMS.type,
format,Format,,,,encodingFormat
language,Language,,,DCTERMS.language,
rightsstatement,,,,DCTERMS.rights,license
```

### 一覧ページへのリンク

この例では、location と subject の項目だけに "browse-link" の値（`true`）が設定されているため、これらの項目に含まれる各主題・場所の語（項目内でセミコロンで区切られたもの）が、それぞれリンク (例: browse.html#dogs) に変換され、同じ語を持つ資料だけを一覧表示する一覧ページのビューに戻ります。

<div class="alert alert-green" markdown="1">

**SEO と機械可読性のための Dublin Core および Schema マークアップについて**

上の例では、title、creator、date、description、subject、type の各項目に `dc_map` の値が設定されているため、それぞれ資料のページの `<head>` 内の meta セクションに Dublin Core スキーマに沿った形で記述され、機械可読性とインデックス登録の精度が高まります。

同様に、title、creator、date、description、subject、location、format、rightsstatement の各項目には `schema_map` の指定があるため、それぞれ資料のページの `<head>` 内の meta セクションに [schema.org](https://schema.org/) の推奨に沿った形で記述され、機械可読性とインデックス登録の精度が高まります。

</div>
