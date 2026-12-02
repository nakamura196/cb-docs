---
title: Jekyll のインストール
parent: ソフトウェアの準備
nav_order: 7
---

# Jekyll のインストール

いよいよ [Jekyll](https://jekyllrb.com/) の番です！
Jekyll は、テンプレートやデータ、部品を組み合わせてサイトを生成する静的サイトジェネレーターです。
小規模なものから大規模なものまで、さまざまなサイト制作プロジェクトで使われている、とても人気のあるオープンソースのツールです。

Jekyll は Gem と呼ばれるソフトウェアパッケージで、Ruby の管理システムである RubyGems（Python の Pip に似た仕組み）を使ってインストールします。
Gem はコマンドラインで動くアプリケーションなので、ここでもターミナルを開いてコマンドを入力します。
ターミナルを開いたら、次のコマンドを入力してください。

```
gem install bundler jekyll
```

これにより、「Jekyll」と [Bundler](https://bundler.io/) の 2 つの Gem がインストールされます。
Bundler は、プロジェクトごとに依存パッケージを管理するための Ruby のツールです。
Jekyll は多くの依存パッケージを持つ複雑な Gem なので、すべてが正しく動く状態を保つために Bundler を使うことが推奨されています。

Gem がすべての依存パッケージをインストールし、拡張機能をビルドするため、この処理にはしばらく時間がかかります。
Windows ではターミナルに進捗バーが表示されないため、とても長い間何も起きていないように見えることがありますが、気長に待ってください！
{:.alert .alert-yellow}

これで開発環境の準備は完了です！よく頑張りました！

**デバッグ時の注意：**
**Ruby バージョン 3.0 以上**と **Jekyll バージョン 4.2.0 以下**を使っている場合、Jekyll の実行時にターミナルで「cannot load such file -- webrick (LoadError)」を含むエラーが出ることがあります。
まず、CB テンプレートの「Gemfile」には `webrick` が含まれているので、`bundle exec jekyll s` を使っているか確認してください。
それでも解決しない場合や古いテンプレートを使っている場合は、`gem install webrick` で webrick を全体にインストールするか、*または*プロジェクトのディレクトリで `bundle add webrick` を実行してプロジェクトの Gemfile に追加してみてください。
{:.alert .alert-red}
