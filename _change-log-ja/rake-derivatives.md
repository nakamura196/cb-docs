---
title: Rake タスクの更新
release: 2023-05-02
---

コントリビューターの [Mortiz Mähr](https://github.com/maehr) さんが、CollectionBuilder-CSV の "Rakefile" の内部コードを整理しました。
更新された "Rakefile" では、MiniMagick gem を使って ImageMagick の各バージョンへの対応を簡単にし、ImageOptim gem を使って `rake generate_derivatives` タスクに画像の最適化を追加しています。
ほとんどのユーザーにとって、タスクに変化は感じられないはずです。
古いバージョンの ImageMagick を使っている Linux ユーザーは、IM の実行ファイルに関するオプションを調整する必要がなくなります！

詳細やオプションについては、CB-CSV の ["docs/rake_tasks.md"](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/docs/rake_tasks.md) をご確認ください。
