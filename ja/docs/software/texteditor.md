---
title: テキストエディタを用意する
parent: ソフトウェアの準備
nav_order: 2
---

# テキストエディタを用意する

CollectionBuilder のような静的なウェブのプロジェクトは、ただのプレーンテキストファイルが入ったフォルダにすぎません。
それらを編集するには、使いやすいテキストエディタが必要です。
コードエディタを使えば、フォルダ全体のファイルをまとめて扱うこと（つまり Jekyll プロジェクトのリポジトリ全体を扱うこと）ができ、構文の色分け（シンタックスハイライト）、バージョン管理、ターミナル、検索、さらにはスペルチェックなどの補助機能も組み込まれています。

すでにお気に入りのエディタがない場合は、とても人気がありオープンソースの Visual Studio Code（VS Code、インストール方法は下記を参照）をおすすめします。

CB-Docs の中では「VS Code」と呼びますが、*どのテキストエディタでも問題なく使えます！*
優れた代替ツールも数多くあります。Microsoft 抜きで VS Code と同じ使い勝手のものを探している場合は、[VS Codium](https://vscodium.com/) や [Theia IDE](https://theia-ide.org/#theiaide) を試してみてください。
また、[vscode.dev](https://vscode.dev/) を開けば、何もインストールせずにブラウザ上で軽量版の VS Code を使うこともできます。

## VS Code をインストールする

[Visual Studio Code](https://code.visualstudio.com/) をダウンロードし、[公式の手順](https://code.visualstudio.com/docs/getstarted/overview)に従って既定のオプションのままお使いのコンピュータにインストールします。
エディタに慣れていない場合でも、動画やリファレンスを含む充実した [VS Code のドキュメント](https://code.visualstudio.com/docs)がありますが、CB のプロジェクトを進めながら自然と多くのことを学べます。

*Mac ユーザーへの注意：* 正しくインストールされるよう、必ず VS Code アプリを Downloads（ダウンロード）フォルダから Applications（アプリケーション）フォルダへドラッグしてください。

次に、CB のプロジェクトで作業しやすくなるよう、以下のセクションに記載した設定オプションと拡張機能を調整します。

## Visual Studio Code の設定

VS Code は、設定を通じて非常に細かくカスタマイズできます。
エディタを設定するには、VS Code ウィンドウの左下隅にある*歯車アイコン*をクリックし、*Settings*（設定）を選びます。
検索可能な *Settings* ペインには、すべての設定オプションについての情報が載っています。

VS Code を最初にインストールしたとき、既定の設定は気が散ったり圧倒されたりすることがあるので、**遠慮なく機能をオフにしてください。**

**設定について 2 つの重要な調整**をおすすめします。

- "persistent sessions"（セッションの永続化）機能は、原因を突き止めにくい不思議な不具合を起こすことがあるとわかっているため、オフにすることをおすすめします。Settings で "persistent" と検索し、"Terminal > Integrated: Enable Persistent Sessions" のチェックを*外して*ください。
- *Windows をお使いの場合*は、PowerShell ではなく Git Bash を使うように[内蔵ターミナルを設定する](https://code.visualstudio.com/docs/terminal/profiles)必要があります。内蔵ターミナルのウィンドウを開くには、Ctrl + バッククォート（キーボードの「1」キーの隣にある小さな記号）を押すか、メインメニューの "Terminal"（ターミナル）> "New Terminal"（新しいターミナル）を選びます。Terminal ペインの右上にあるプラス「+」アイコンをクリックし、"Select Default Profile"（既定のプロファイルを選択）を選びます。次に "Git Bash" を選びます。*注意：* PowerShell や CMD では、Jekyll や CB の rake タスクを実行できません。

## Visual Studio Code の拡張機能

VS Code には、機能を拡張するために追加できる膨大な数の[拡張機能](https://marketplace.visualstudio.com/VSCode)があります。
CollectionBuilder のプロジェクトで作業する際は、次の 2 つの拡張機能をおすすめします。

- [Code Spell Checker](https://marketplace.visualstudio.com/items?itemName=streetsidesoftware.code-spell-checker)：スペルをチェックしてくれるため、文章を書くときに便利です。
- [Rainbow CSV](https://marketplace.visualstudio.com/items?itemName=mechatroner.rainbow-csv)：CSV を色分けして表示し、エディタ上で直接読みやすくしてくれます。

## VS Code を更新する

ウェブブラウザと同じように、VS Code とそのプラグインには定期的に自動で更新が届きます。
更新は通常自動でダウンロードされますが、適用するにはアプリケーションを再起動する必要があります。
常に最新の状態に保つようにしてください。

*ご注意ください：* Visual Studio Code は Visual Studio IDE とは別物です（紛らわしい命名ですね、Microsoft！）。
VS Code は軽量なコードエディタであり、Visual Studio は従来型の本格的な大型 IDE システムです。
必要なのは Visual Studio ではありません。
{:.alert .alert-yellow}
