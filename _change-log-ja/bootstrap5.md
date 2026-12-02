---
title: Bootstrap 5 への更新と jQuery の削除
release: 2022-05-07
---

CollectionBuilder は、Bootstrap 4 から現行バージョンの [Bootstrap 5](https://getbootstrap.com/docs/5.1/getting-started/introduction/) へ更新しました。
[Bootstrap 4 と 5 の間には互換性を壊す大きな変更](https://getbootstrap.com/docs/5.1/migration/)があるため、CollectionBuilder のテンプレートでもコードやライブラリに大きな変更を加えました。

この移行はほとんどのプロジェクトに影響しないはずで、**古いプロジェクトは更新する必要がなく**、新しいプロジェクトにはすでにこの更新が組み込まれています。

ただし、以前の CB プロジェクトを新しいテンプレートへ移行・更新しようとしている場合は、起こりうる問題に注意する必要があります。
メタデータと設定は完全に互換性があるはずです。
プロジェクト内で Bootstrap や jQuery を使ったカスタマイズを行っている場合は、更新が必要になります。

主な変更点は次のとおりです。

- Bootstrap のクラス名や修飾子のいくつかが変更されました（例: `l` / `r` の修飾子が `s` / `e` に変わり、`ml-3` が `ms-3` のようになりました）。
- HTML で機能を起動するために使う Bootstrap のデータ属性が変更されました（例: `data-` から `data-bs-` へ）。
- "_sass/theme-colors" にある色のテーマ設定の仕組みを更新しました（旧バージョンでは非推奨になりつつある関数を使っていました）。
- CB テンプレートには jQuery が含まれなくなりました（`$` で始まる独自の JavaScript がある場合は jQuery なので、書き換える必要があります）。
- CB テンプレートでは FontAwesome の代わりに [Bootstrap Icons](https://icons.getbootstrap.com/) を使うようになりました。
- CB テンプレートでは Lightgallery の代わりに [spotlight gallery](https://github.com/nextapps-de/spotlight) を使うようになりました。
