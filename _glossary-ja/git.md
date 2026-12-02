---
title: Git
link: https://git-scm.com/
---

[Git](https://git-scm.com/) は、もともとは大規模なソフトウェア開発プロジェクトをまとめるために開発された、人気の高い無料の[分散型バージョン管理](https://en.wikipedia.org/wiki/Distributed_version_control)システムです。
しかし、個人のメモから研究室のコードまで、あらゆる規模のプロジェクトに使えるほど高速で柔軟であり、「変更履歴の記録」以上の多くの利点があります。
Git は自分のパソコンでも、オンラインサービスでも使うことができ、プロジェクトの進み具合を記録できます。

Git は、Git「リポジトリ（repository）」または「repo」と呼ばれるファイルの入ったフォルダの中で、変更の履歴を記録します。
「コミット」するたびに、Git はプロジェクトのスナップショットを記録します。
そして、この一連のスナップショットをプロジェクトの履歴としてずっと保存します。
変更内容は、文書そのものとは別のものだと考えてみてください。
フォルダの中で見えている現在のファイルは、それらの変更の特定の組み合わせからできており、プロジェクトの全履歴は隠しの「.git」ディレクトリに安全に保存されています。

各 `commit` には、作成者、メールアドレス、メッセージ、変更内容が記録されるため、プロジェクトの透明性や貢献の記録が保たれるほか、気づかないうちに情報が失われたり壊れたりしないようにチェックサムも記録されます。
「変更履歴の記録」とは異なり、この履歴はリポジトリとともにずっと残ります。

Git は分散型であり、リポジトリのすべてのコピーに全履歴が含まれています。
これは共同作業や高速な動作、オフラインでの利用にとても向いています。
Git は異なる変更のまとまりを効率よくブランチに分けたり、差分を比べたり、自動で統合（マージ）したりできるため、複数人で並行して作業し、ファイルを同期できます。

参考資料:

- コマンド: `git --help`（手元ですぐに参照できる組み込みのヘルプがたくさんあります！）
- [Git Book](https://git-scm.com/book/en/v2)
- [GitHub Guides](https://guides.github.com/)：GitHub の基本的な機能を学ぶには Hello World を、より詳しいチュートリアルは [GitHub Learning Lab](https://lab.github.com/) をご覧ください
- Software Carpentry の [Unix Shell](http://swcarpentry.github.io/shell-novice/01-intro/) および [Version Control with Git](http://swcarpentry.github.io/git-novice/) のレッスン
- Git の[コマンド早見表]({{ '/cheatsheet.html' | absolute_url }})
