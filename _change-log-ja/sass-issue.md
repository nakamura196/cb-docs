---
title: CSS ファイル名の変更
release: 2022-12-23
---

Jekyll が使っている gem "jekyll-sass-converter" の互換性を損なう更新により、CollectionBuilder テンプレートのメイン CSS ファイルが "assets/css/custom.scss" から "assets/css/cb.scss" に変更されました。
新しいプロジェクトには影響ありません。

ただし、2022-12-23 より前にコピーした CB テンプレートを最新の Jekyll パッケージで使っている場合、"custom.scss" の処理でビルドエラーが発生することがあります。
既存のテンプレートでこの問題を直すには、"custom.scss" のファイル名を変更するのが最もよい方法です。

1. "assets/css/" フォルダ内の "custom.scss" ファイルを探し、ファイル名を "cb.scss" に変更します
2. include の "_includes/head/head.html" を編集し、`<link rel="stylesheet" href="{{ '/assets/css/custom.css' | relative_url }}" type="text/css">` の行を `<link rel="stylesheet" href="{{ '/assets/css/cb.css' | relative_url }}" type="text/css">` に変更します

別の方法として、古い既存のプロジェクトでは、原因となっている jekyll-sass-converter の gem を Jekyll が更新しないようにすることもできます。
そのためには、プロジェクトの "Gemfile" を編集し、新しい行に `gem "jekyll-sass-converter", "< 3.0"` を追加します。
古い "Gemfile.lock" を削除し、あとは通常どおり進めてください（例：`bundle exec jekyll s`）。
古いバージョンの jekyll-sass-converter がそのまま動作します。
