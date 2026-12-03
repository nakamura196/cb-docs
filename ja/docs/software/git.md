---
title: Git のセットアップ
parent: ソフトウェアの準備
nav_order: 1
---

# Git のセットアップ

手元のパソコンでプロジェクトのコピーを編集するには、Git（GitHub の仕組みを支えるバージョン管理ソフトウェア）と、*任意で* GitHub Desktop（Git を画面上で手軽に使えるツール）をパソコンにインストールする必要があります。

## Git をインストールする

[Git]({{ '/ja/docs/glossary/#git' | relative_url }}) のバージョン管理システムは、パソコンにインストールして使うソフトウェアです。
GitHub 上のプロジェクトと同期したり、作業の履歴を記録したりするために必要です。

この無料でオープンソースのソフトウェアをインストールする手順は、とてもシンプルです。

**Windows:**

- [Git for Windows](https://git-scm.com/downloads) を既定の設定のままインストールします。*ただし*、セットアップ中に Git で使う既定のエディタを選ぶ画面が出たら、"Use the Nano editor by default"（既定で Nano エディタを使う）を選んでください。これにより、Git、Git Bash、Git GUI がインストールされます。Git Bash は、Windows 上で UNIX 形式のコマンドやツールを使えるターミナルで、Jekyll を使って作業するときの既定のターミナルになります。

**Mac:**

- Mac では、Git が含まれている「Xcode Command Line Tools」のインストールが必要です。ターミナルを開き（Spotlight で "terminal" と検索すると見つかります）、`xcode-select --install` というコマンドを入力して、画面の案内に従ってください。インストールが終わったら、`git --version` と入力して確認してみてください。（*任意で*、より新しいバージョンの Git を使いたい場合は、[Mac 向けの別のインストール方法](https://git-scm.com/download/mac)を確認してください。）

**Linux:**

- ターミナルを開き、`git --version` と入力してみてください。Git がまだ入っていない場合は、お使いのディストリビューションのソフトウェアセンターやパッケージマネージャからインストールする（Ubuntu の場合は `sudo apt install git`）か、[Linux 向けの別のインストール方法](https://git-scm.com/download/linux)を確認してください。

## Git を設定する

Git をインストールしたら、GitHub アカウントと連携できるように自分の情報を設定する必要があります。この設定は最初の 1 回だけで済みます。
Git はコマンドラインで動かすアプリケーションなので、コマンドを入力するためにターミナルを開く必要があります。

- Windows の場合は、"Git Bash" を検索します。
- Mac や Linux の場合は、"terminal" を検索します。

ターミナルが開いたら、2 つのコマンドを入力します。

まず、GitHub のユーザー名と一致するようにユーザー名を設定します。

```
git config --global user.name "User Name"
```

次に、GitHub アカウントのメールアドレスと一致するようにメールアドレスを設定します。

```
git config --global user.email "myemail@gmail.com"
```

GitHub アカウントで [メールアドレスを非公開にする設定](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address#setting-your-commit-email-address-on-github)にしている場合は、GitHub が提供する `noreply` メールアドレスを必ず使ってください。

3 つ目に、今後マージ操作を行う際に混乱が起きないよう、pull.rebase の設定をしておきます。
以前は `pull.rebase false` が既定の設定だったので、ここではそれを使います。


```
git config --global pull.rebase false
```

*任意で*、Git で使うコマンドライン用の既定のテキストエディタを設定します（Windows ユーザーは Git のインストーラで既に設定済みのはずです）。
このエディタは、メッセージの入力が必要な一部のコマンドライン上の Git 操作を行うときに、ターミナルの画面内に表示されることがあります（VS Code のような普段使うコードエディタとは別のものです）。
既定では Vim に設定されていますが、慣れていないと[操作にとても戸惑うことがあります](https://stackoverflow.blog/2017/05/23/stack-overflow-helping-one-million-developers-exit-vim/)。
使いやすさの点から、基本的にはコマンドライン用エディタの Nano を使うことをおすすめします。

```
git config --global core.editor "nano -w"
```

## Git と GUI ツールの使い方
{: id="using-git-and-guis" }

Git 自体はコマンドラインで動かすアプリケーションです（上の設定手順でお気づきかもしれません）。
ターミナルにコマンドを入力して操作できます。
ただし、画面上で視覚的に操作できるよう助けてくれるツールもたくさんあります。

テキストエディタの VS Code（ソフトウェアの準備の次の手順でインストールします）には、Git を画面上で操作するためのツールが組み込まれています。CollectionBuilder では、通常この方法で Git を使い、手順もこれに沿って説明しています。

Git 専用の独立した操作画面を使いたい場合は、[Git GUI クライアント](https://git-scm.com/downloads/guis)の一覧から好きなものをインストールできます。
もっともよく使われているのは [GitHub Desktop](https://desktop.github.com/) です。

こうした GUI ツールを使うと、直感的に分かりにくい Git の操作も視覚的に把握して進めやすくなります。
一方で、管理すべきソフトウェアがもう 1 つ増えることで気が散ってしまうこともあります。そのため、私たちは VS Code に組み込まれたツールを使う方法をおすすめしています。
