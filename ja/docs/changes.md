---
title: 変更履歴
nav_order: 15
---

# 変更履歴

このページでは、CollectionBuilder のテンプレートに加えられてきた主な変更をまとめています。
古いプロジェクトで作業している場合、これらの記録が不具合を調べる手がかりになることがあります。

{% assign changes = site.change-log-ja | sort: "release" | reverse %}
{% for c in changes %}- [{{ c.title }}](#{{ c.slug }}), {{ c.release }}
{% endfor %}

{% for c in changes %}
--------

## {{ c.title }}
{: id="{{ c.slug }}" }

**{{ c.release }}**

{{ c.content }}

{% endfor %}
