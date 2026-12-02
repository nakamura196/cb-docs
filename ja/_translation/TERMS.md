# Translation rules and term table (cb-docs → Japanese)

This file is given to every translator (agy, Gemini) so that the Japanese is consistent.
It is excluded from the site build.

## Output rules

1. Output the whole translated file only. No explanation before or after, no code fence around the whole file.
2. Keep the YAML front matter keys and structure. Translate only the values of `title`, `parent`, `grand_parent`, `description`, `summary`.
   `title` / `parent` / `grand_parent` for section pages MUST use the "Section titles" table below exactly.
   Keep `nav_order`, `has_children`, `layout`, `permalink` etc. as they are. Do not add or remove keys.
3. Do not translate: code blocks, inline `code`, file names and paths ("_config.yml", "_data/theme.yml"), field names in metadata (`objectid`, `display_template`, `format`, `object_location` …), Liquid tags `{% ... %}` and `{{ ... }}`, HTML tags and attributes, URLs, product names (CollectionBuilder, CB-CSV, CB-GH, CB-Sheets, GitHub, GitHub Pages, Jekyll, Ruby, Bundler, Git, Liquid, Bootstrap, Sass, YAML, Markdown, Google Sheets, Visual Studio Code, ImageMagick, Ghostscript, TimelineJS, Leaflet, Lunr, Netlify, GitLab, Codespaces).
   Image alt text and link text MAY be translated.
4. Keep every Markdown element in place: headings (same level), lists, tables, block attributes such as `{:.alert .alert-yellow}`, blank lines. Keep one sentence per line, as in the source.
5. Style: です・ます調. Plain, clear Japanese for librarians and archivists who are new to web development. No 「ございます」. Avoid overly stiff kango.
   Put a half-width space between Japanese and Latin words / numbers (例: 「GitHub の リポジトリ」ではなく「GitHub のリポジトリ」— space only at the boundary between Latin and Japanese).
   Use full-width punctuation 「、」「。」 and half-width parentheses around Latin text only when the source has them.
6. UI labels of GitHub / software that the reader clicks (e.g. "Use this template", "Settings", "Commit changes") stay in English, followed by a Japanese gloss in parentheses on first use: 「"Use this template"（このテンプレートを使う）」.
7. Do not add content. Do not drop content. If a sentence is unclear, translate literally.

## Section titles (front matter `title` / `parent` / `grand_parent`)

| English | Japanese |
|---|---|
| CollectionBuilder Docs | CollectionBuilder ドキュメント |
| Walkthroughs | ウォークスルー |
| Software | ソフトウェアの準備 |
| Repository | リポジトリ |
| Metadata | メタデータ |
| Objects | オブジェクト（資料のファイル） |
| Site Config | サイトの設定 |
| Page Config | ページの設定 |
| Theme Options | テーマの設定 |
| Edit Pages | ページの編集 |
| Customize | カスタマイズ |
| Deploy | 公開 |
| Advanced | 応用 |
| Accessibility | アクセシビリティ |
| Extras | その他 |
| Glossary | 用語集 |
| Change Log | 変更履歴 |
| Templates | テンプレート |
| Too Quick Start | とても手短なはじめ方 |

## Terms

| English | Japanese | note |
|---|---|---|
| collection | コレクション | |
| item | 資料 | a record in the metadata; "item page" = 資料のページ |
| object (digital object) | オブジェクト | the digital file of an item. First use in a page: オブジェクト（資料のファイル） |
| compound object | 複合オブジェクト | |
| metadata | メタデータ | |
| field (metadata column) | 項目 | "metadata field" = メタデータの項目 |
| spreadsheet | スプレッドシート | |
| template (CB template) | テンプレート | |
| repository | リポジトリ | |
| commit / push / clone / fork / branch | コミット / プッシュ / クローン / フォーク / ブランチ | |
| pull request | プルリクエスト | |
| issue (GitHub) | Issue | |
| site / website | サイト | |
| page | ページ | |
| home page | トップページ | |
| browse page | 一覧ページ | |
| search page | 検索ページ | |
| subjects page | 主題ページ | |
| locations page | 場所ページ | |
| map page | 地図ページ | |
| timeline page | 年表ページ | |
| data page | データページ | |
| about page | 「このサイトについて」のページ | |
| navigation / nav bar | ナビゲーション / ナビゲーションバー | |
| feature includes | 機能部品（feature includes） | first use only shows the English |
| layout | レイアウト | |
| include (Jekyll) | include | keep the English word |
| front matter | フロントマター | |
| theme (CB theme.yml) | テーマ | |
| derivatives (thumbnails, small images) | 派生画像 | thumbnail = サムネイル |
| object location | オブジェクトの置き場所 | |
| build / generate (site) | ビルドする / 生成する | |
| deploy | 公開する（デプロイ） | first use: 公開（デプロイ） |
| local development | 手元での開発 | |
| terminal / command line | ターミナル / コマンドライン | |
| text editor | テキストエディタ | |
| install | インストールする | |
| walkthrough | ウォークスルー | |
| demo collection / demo repository | デモのコレクション / デモのリポジトリ | |
| digital collection | デジタルコレクション | |
| exhibit (website) | 展示サイト | |
| interpretive pages | 解説ページ | |
| static web / static site | 静的なウェブ / 静的サイト | |
| alt text | 代替テキスト | |
| change log | 変更履歴 | |
| glossary | 用語集 | |
