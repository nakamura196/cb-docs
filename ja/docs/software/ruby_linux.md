---
title: Linux - Ruby のインストール
parent: ソフトウェアの準備
nav_order: 6
---

# Linux での Ruby

多くのディストリビューションにはシステムの Ruby があらかじめインストールされているか、リポジトリ版が用意されていますが、[rbenv](https://github.com/rbenv/rbenv) や [RVM](http://rvm.io/) のようなバージョン管理ツールを使うことをおすすめします。
これにより、最新の Ruby バージョンと、システムの Ruby から分離されたきれいな環境を保つことができます。

以下に、Ubuntu で rbenv を使ってインストールする手順を紹介します（私たちが普段使っている環境のためです）。

## rbenv を使って Ruby をインストールする

rbenv のインストールは手動で行いますが、とても最小限で済むので、かえって扱いやすいです！

### 1. ビルドに必要な依存パッケージをインストールする

Gem をビルドするには、次のパッケージが必要です。

```
sudo apt install autoconf bison build-essential libssl-dev libyaml-dev libreadline-dev zlib1g-dev libncurses5-dev libffi-dev libgdbm-dev
```

インストールしたら、ターミナルを閉じてください。

（これは ruby-build の [推奨ビルド環境](https://github.com/rbenv/ruby-build/wiki#suggested-build-environment) をもとに、わかりやすく少し更新・調整したものです）

### 2. rbenv をインストールする

rbenv をインストールするには、[Basic Git Checkout](https://github.com/rbenv/rbenv?tab=readme-ov-file#basic-git-checkout) の方法が最も簡単で、最新の状態を保てます。

ターミナルを開き、ホームディレクトリに rbenv をクローンします。

```
git clone https://github.com/rbenv/rbenv.git ~/.rbenv
```

次に、init 機能を実行して初期設定を行います。

```
~/.rbenv/bin/rbenv init
```

ターミナルを閉じて、新しく開き直してください。

### 3. ruby-build を追加する

ruby-build を rbenv のプラグインディレクトリにクローンします。

```
git clone https://github.com/rbenv/ruby-build.git "$(rbenv root)"/plugins/ruby-build
```

### 4. Ruby をインストールする
{: id="4-install-ruby" }

[Ruby のダウンロードページ](https://www.ruby-lang.org/en/downloads/) で最新の安定版を確認するか、プロジェクトの要件を確認して、使いたい Ruby のバージョン番号を調べてください。

ターミナルを開き、`rbenv install` に続けてバージョン番号を指定します。例えば次のようにします。

```
rbenv install 4.0.10
```

ruby-build がソースコードをダウンロードしてビルドするため、しばらく時間がかかることがあります。

完了したら、使用するバージョンを設定します。

```
rbenv global 4.0.10
```

これで、`ruby -v` を実行すると、今設定したバージョンが表示されるはずです。

起こりうるトラブルを避けるため、このタイミングで Ruby Gem を更新しておくことをおすすめします。
Gem は、システムに Ruby Gems のパッケージをインストールするためのツールです。
Ruby に同梱されていますが、インストーラーに入っているものは古い場合があります。
更新するには、`gem update --system` というコマンドを入力してください。

## Linux で Ruby を更新する

Linux で Ruby のバージョンを更新するには、まず rbenv と ruby-build を更新します。
インストール可能な Ruby バージョンの一覧（`rbenv install -l`）は**自動では更新されない**ため、この手順が重要です。

これらのツールは Git でインストールしているので、rbenv と ruby-build を更新するには master ブランチの最新コードを `git pull` するだけです。

```
cd ~/.rbenv && git pull
cd "$(rbenv root)"/plugins/ruby-build && git pull
```

次に、上の [Ruby をインストールする](#4-install-ruby) の手順に沿って新しいバージョンをインストールし、global に設定します。

その後、`gem update --system` で Gem を更新します。

既存のプロジェクトがある場合は、"Gemfile.lock" ファイルを削除し（古いバージョンに基づいているため）、新しく `bundle install` を実行して更新された依存関係を取得してください。

最後に、古いバージョンの Ruby を整理したい場合は、`rbenv versions` でインストール済みのすべてのバージョンを一覧表示し、`rbenv uninstall 4.0.5` のように `rbenv uninstall` を使って古いバージョンを削除できます。

{:.alert .alert-yellow}
*注意:* 技術的には Ubuntu のパッケージも用意されており、`sudo apt install rbenv ruby-build` を使うこともできます。
しかし残念ながら、その `ruby-build` は*非常に*古いため、インストール候補として表示される Ruby もとても古いバージョンばかりになってしまいます。
これはおすすめできないインストール方法です！
