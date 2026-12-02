---
title: Liquid
link: https://shopify.github.io/liquid/
---

[Liquid](http://shopify.github.io/liquid/) は、柔軟なテンプレート言語です。
[Jekyll では](https://jekyllrb.com/docs/templates/)、"_includes"、"_layouts"、"_data" の各ディレクトリを使って、モジュール化された部品とデータからページをレイアウトできます。
Liquid には、元のコンテンツを加工するための演算子、ループ、フィルタなどの機能が含まれています。
Liquid の命令文は {% raw %}`{%  %}`{% endraw %} で、変数は {% raw %}`{{  }}`{% endraw %} で囲みます。

参考資料:

- [Jekyll の Liquid ドキュメント](https://jekyllrb.com/docs/liquid/)（注: Jekyll では、標準仕様にはない独自の拡張機能が Liquid に追加されています）
- [Liquid ドキュメント](https://shopify.github.io/liquid/)（注: このドキュメントは最も基本的なバージョンを対象としています。拡張機能の一部は [Shopify Liquid Reference](https://shopify.dev/docs/themes/liquid/reference) に記載されていますが、Shopify プラットフォーム向けの内容であるため、Jekyll の実装には当てはまらない場合があります）
