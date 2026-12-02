---
title: プラグインの更新
release: 2026-03-19
---

用途を広げ、ドキュメントを改善するため、CB のカスタム Jekyll プラグインにさまざまな調整を行いました。

- "Array Count Uniq" ("array_count_uniq.rb") - 「クラウド」機能の扱いを簡単にする 3 つの新しい Liquid フィルタ `field_count_uniq`、`remove_stopwords`、`strip_each` を追加しました。
- "sort_numeric.rb" - 配列内の数値を正しく並べ替える Liquid フィルタ `sort_numeric` を追加しました。Liquid の既定の `sort` フィルタでは数値を正しく並べ替えられない、年表のカスタムレイアウトで利用できます。

各ファイルの先頭と "docs/plugins.md" にあるドキュメントを確認してください。
