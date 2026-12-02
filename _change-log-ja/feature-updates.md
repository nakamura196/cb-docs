---
title: 機能部品（feature includes）の更新
release: 2021-06-19
---

[機能部品]({{ '/ja/docs/pages/features/' | relative_url }})の設計を見直し、よりシンプルにしました。
この更新により、コレクションの資料や外部メディアをコンテンツページへ追加しやすくなります。
**すべて**の include オプションのデモについては、新しい [Feature Includes Bonanza ページ](https://collectionbuilder.github.io/collectionbuilder-gh/feature_options.html)をご覧ください！

既存のプロジェクトを新しいテンプレートに移行する場合、古い include が存在しないためにエラーが発生することがあります。
プロジェクト内を {% raw %}`{% include feature/`{% endraw %} で検索し、include を新しいバージョンに更新すべき箇所を見つけてください。
