---
title: 用語集
nav_order: 14
---

# 用語集

以下は、このドキュメントの中や CollectionBuilder を使った作業の中で出てくる、重要な概念、ソフトウェア、規格などをまとめたものです。

{% assign terms = site.glossary-ja | sort: "title" %}
{% for t in terms %}- [{{ t.title }}](#{{ t.slug }})
{% endfor %}

{% for t in terms %}
--------

## {{ t.title }}
{: id="{{ t.slug }}" }

{% if t.link %}<{{ t.link }}>{% endif %}

{{ t.content }}

{% endfor %}
