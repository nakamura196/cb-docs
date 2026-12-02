---
title: Gemfile の更新
release: 2025-03-04
---

新しいバージョンの Ruby (3.4.0+) では、標準ライブラリからさまざまなパッケージが削除されています。
Jekyll の依存関係はまだこれらの変更すべてに対応していないため、コンソールに不安になるような非推奨の警告が大量に出たり、新しくインストールした Ruby でエラーが起きたりするのを避けるため、デフォルトの CB の "Gemfile" にいくつかの新しい Gem が追加されました。

新しくインストールした Ruby で古いプロジェクトを使っている場合は、リポジトリ内の "Gemfile" と "Gemfile.lock" を削除し、新しい [collectionbuilder-csv の "Gemfile"](https://github.com/CollectionBuilder/collectionbuilder-csv/blob/main/Gemfile) のコピーを追加する必要があるかもしれません。
