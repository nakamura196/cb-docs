---
title: YAML
link: http://www.yaml.org/
---

[YAML](http://www.yaml.org/) は、「人間が読みやすい」プレーンテキストのデータ形式です。
Jekyll では、[設定](https://jekyllrb.com/docs/configuration/)、[サイトのデータ](https://jekyllrb.com/docs/datafiles/)、[フロントマター](https://jekyllrb.com/docs/frontmatter/) に使われています。

CollectionBuilder では、YAML は "_config.yml" と "_data/theme.yml" での設定に使われます。
すべての設定項目は、基本的なキーと値のペアになっています。
各ペアは 1 行に 1 つずつ、*キー* + コロン + スペース + *値* の形式で書きます。
*値* にコロンや改行が含まれていない限り、*値* を引用符で囲むかどうかは任意です。

コメントは、ハッシュ記号 `#` を使って追加します。
1 行の中で `#` より後ろにある内容は処理時に無視されるため、人間向けのメモとして使えます。

例：

```yaml
# an example comment line
example_key: An Example Value
another_key: "A value with a colon: so it must be quoted" 
```
