---
title: アクセシビリティ
#has_children: true
nav_order: 13
---

# アクセシビリティ

私たちは、すべての人にとってのアクセシビリティは不可欠であり、情報へのアクセスを提供するという図書館の中核的な使命に根ざしているという考え方を大切にしています。
**アクセシビリティのガイドラインに従うことで、すべての人にとっての使いやすさが向上します。**

CollectionBuilder は、すべての利用者がどの端末からでも利用しやすく、将来の利用者のための保存も可能にするため、構造、マークアップ、デザイン、ドキュメントの評価と継続的な改善に取り組んでいます。

そのために、通常のデザインと開発のプロセスの一環としてアクセシビリティの点検を行い、[Lighthouse](https://developer.chrome.com/docs/lighthouse/accessibility/scoring/) をはじめとするアクセシビリティやパフォーマンスの点検サービスを使ってテンプレートを継続的に評価しています。
CollectionBuilder の静的なウェブのアプローチと意味のあるマークアップは比較的シンプルであるため、HTML に備わっているアクセシビリティ機能を活かしやすく、問題が見つかっても素早く改善できます。

何か問題を見つけた場合は、どうぞお気軽に[お問い合わせ]({{ '/#how-to-get-in-touch' | relative_url }})ください。

*このセクションは作成中です。*
私たちは他の皆さまから学びたいと考えており、メールからプルリクエストまで、あらゆる形での貢献を歓迎します。
{:.alert .alert-blue}

## アクセシブルなコレクションを作る

CollectionBuilder のテンプレートに追加するコンテンツ、オブジェクト（資料のファイル）、メタデータ、設定は、できあがるサイトのアクセシビリティに影響します。
テンプレートには、コレクションのメタデータを柔軟に調整して使いやすさを最大限に高めるための、["image_alt_text" と "object_transcript"]({{ '/ja/docs/metadata/csv_metadata/#image_alt_text' | relative_url }}) といった独自のオプションが用意されています。
CollectionBuilder ドキュメントでは、作成者が十分な情報にもとづいて判断できるよう、関連する各セクションでヒントを提供することを目指しています。

私たちはこのドキュメントの継続的な改善に取り組んでおり、ご自身のサイトを点検するためのチュートリアルやさらなるリソースの作成も目指しています。

## ソフトウェアとプラットフォーム

CollectionBuilder のプロジェクトを作成する一般的な手順には、さまざまなプラットフォームやツールが関わります。
関連するプラットフォームのアクセシビリティも利用者に影響します。
主なプラットフォームのリソースは以下のとおりです。

- [GitHub のアクセシビリティ関連リソース](https://accessibility.github.com/)
- [Google Docs のアクセシビリティ関連リソース](https://support.google.com/docs/answer/6282736)
- [Visual Studio Code のアクセシビリティ](https://code.visualstudio.com/docs/editor/accessibility)

なお、これらのプラットフォームはいずれも CollectionBuilder を使うための必須条件ではありません。
テンプレートやプロジェクト自体はプレーンテキストファイルであり、ご自身のニーズやワークフローに合ったさまざまなツールで編集できます。
ヒントや提案があれば、ぜひコミュニティで共有してください。

## サードパーティのライブラリ

CollectionBuilder のテンプレートは、機能やスタイルを追加するためにいくつかのライブラリ（"assets/lib" フォルダ内にあります）を使用しています。
これらのプロジェクトにおける問題や制限は、CollectionBuilder のサイトにも影響する可能性があります。
私たちは、これらのライブラリを使う際にベストプラクティスとガイドラインに従うよう努めています。
これらのコンポーネントに関連するリソースは以下のとおりです。

- [Bootstrap のアクセシビリティ](https://getbootstrap.com/docs/5.3/getting-started/accessibility/)
- [Bootstrap Icons のアクセシビリティ](https://icons.getbootstrap.com/#accessibility)
- [Leaflet のアクセシブルな地図](https://leafletjs.com/examples/accessibility/)

## 参考リソース

以下は、図書館のサイトに関連するアクセシビリティのリソースで、私たちが開発の指針としているものです。

- [DLF Accessibility Working Group](https://wiki.diglib.org/Digital_Accessibility_Group)、[Accessibility Auditing Shortlist](https://wiki.diglib.org/Accessibility_Auditing_Shortlist)
- [Accessibility Fundamentals, W3C Web Accessibility Initiative](https://www.w3.org/WAI/fundamentals/)
- Digital.gov の ["An Introduction to Accessibility"](https://digital.gov/resources/introduction-accessibility/) と [Accessibility for Teams](https://accessibility.digital.gov/)
- [Accessibility Developer Guide](https://www.accessibility-developer-guide.com/)
- [MDN Webdocs Docs: Handling common accessibility problems](https://developer.mozilla.org/en-US/docs/Learn/Tools_and_testing/Cross_browser_testing/Accessibility)
- [ARL Web Accessibility Toolkit: Standards & Best Practices](https://web.archive.org/web/20210421201928/https://accessibility.arl.org/standards-best-practices/)
- [Useability.gov](https://www.usability.gov/what-and-why/accessibility.html)
