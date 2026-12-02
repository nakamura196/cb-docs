---
title: サイト設定
parent: サイトの設定
nav_order: 2
---

# サイト設定

"_config.yml" のこのセクションでは、サイトの基本的な情報を定義します。
ここで設定した値はコレクション全体のページに取り込まれ、バナー、フッター、メタ情報のマークアップ、自動生成される引用表示、データ出力などの箇所に反映されます。

### title: 

- デジタルコレクションのタイトルです。
- トップページのタイトルとして表示されるほか、他のすべてのページのヘッダーとフッターにも表示されます。
```yaml
title: Donald R. Theophilus Boxing Photograph Collection
```

### tagline: 

- デジタルコレクションの説明的なサブタイトルです（*任意*）。
- トップページのタイトルの下に表示されるほか、他のすべてのページのヘッダーにも表示されます。
```yaml
tagline: Photographs of University of Idaho Boxers and Boxing Teams, 1934 - 1953
```

### description:

- コレクションについて説明する 1〜2 文のテキストです。
- トップページの注目画像の下と、メタ情報のマークアップに表示されます。この説明文は検索結果の一覧に表示されることがあるため、最大でも 160 文字程度に収めてください。
```yaml
description: "A digital collection composed of 52 photographs of boxers and boxing teams from the University of Idaho"
```

### author: 

- あなた自身、つまりデジタルコレクションの作成者です。
- GitHub のユーザー名またはご自身の名前を入力してください。これはサイトのメタタグにのみ表示されます。
```yaml
author: evanwill
```

## 組織のブランディングのセクション

これらの値は**任意**ですが、基本的にはすべて入力するか、すべて省略するかのどちらかにするのが望ましいです。
これらの値を入力すると、バナー、フッター、ナビゲーションの要素に組織のロゴとリンクが追加されます。

### organization-name: 

- 組織の名前です。
- サイトの引用表示で組織名を示すために使われるほか、組織のロゴの代替テキストとしても使われます。
```yaml
organization-name: "Digital Initiatives, University of Idaho Library"
```

### organization-link: 

- 組織のホームページへのリンクです。
- 組織名に結び付けられる URL です。
```yaml
organization-link: https://www.lib.uidaho.edu/digital/
```

### organization-logo-banner: 

- トップページ*以外*のすべてのページで画面右上に表示される、組織のロゴ画像のソースです。
- このロゴは、上で入力した **organization-link** の URL にリンクされます。
```yaml
organization-logo-banner: https://www.lib.uidaho.edu/media/digital/justdi_logo_sm.png
```

### organization-logo-nav: 

- サイトのタイトルの上に表示される、組織のロゴ画像のソースです。
- この画像はコレクションのトップページで **title** の上に表示されます。このロゴは、上で入力した **organization-link** の URL にリンクされます。
```yaml
organization-logo-nav: https://www.lib.uidaho.edu/media/digital/bannerlogo_allwhite.png
```
