---
title: Google 機能の削除
release: 2024-03-04
---

Google Analytics や Custom Search 用の組み込みヘルパーは、CB テンプレートから削除されました。
これらの機能はあまり使われておらず、Google 側の変更に合わせて更新し続ける必要がありました。
特定の Google 製品をサポートするのではなく、特定のプラットフォームに依存しないシンプルなカスタマイズに注力していきます。

サイトにアクセス解析（Google でもその他のプラットフォームでも！）を追加するには、"_config.yml" のオプション `google-analytics-id` を使うのではなく、ご利用のプラットフォームから提供されるスニペットを "_includes/head/analytics.html" ファイルに貼り付けてください。

Google Programmable Search (Custom Search / CSE) を追加したい場合は、CB-Docs にある [別の検索ページを追加する](/ja/docs/add-more/google-search/) ためのガイドをご確認ください。
