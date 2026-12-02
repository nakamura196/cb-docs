---
title: GitHub
parent: ソフトウェアの準備
nav_order: 0
---

# GitHub

CollectionBuilder プロジェクトのコードを管理し、共同で開発を進めるには、すべてを整理して保つためのバージョン管理プラットフォームが必要です。
ここでは、バージョン管理システム [Git]({{ '/ja/docs/glossary/#git' | relative_url }}) で動く [GitHub]({{ '/ja/docs/glossary/#github' | relative_url }}) を使います。

GitHub はオンラインでコードを開発・共有するための最もよく使われているプラットフォームで、大規模な企業向けソフトウェアから OER の学習教材、個人のポートフォリオまで、さまざまなプロジェクトをホストしています。
このプラットフォームに慣れておくと、そのコミュニティに参加したり、そこにあるリソースを活用したりできるようになります。

CollectionBuilder プロジェクトのコードは、GitHub 上の Git「リポジトリ」に保存されます。
そのため、まだ持っていない場合は、まず GitHub のアカウントを作成しましょう。

**注:** このドキュメントでは GitHub を使うことを前提としていますが、CollectionBuilder を使ううえで GitHub は**必須ではありません**。
[Codeberg](https://codeberg.org/)、[GitLab]({{ '/ja/docs/advanced/gitlab/' | relative_url }})、[Bitbucket](https://bitbucket.org/product) などの別のプラットフォームも利用できます。また、バージョン管理をまったく使わないことも可能です（おすすめはしません）。
{:.alert .alert-blue}

## GitHub アカウント

<https://github.com> にアクセスし、"Sign up"（登録）ボタンをクリックしてアカウントを作成してください。
CollectionBuilder プロジェクトの通常の利用は「無料」プランの範囲に収まります（**有料アカウントは必要ありません！**）。

登録が完了したら、すべての機能を有効にするために必ずメールアドレスの確認を行ってください。
入門向けの参考資料については、[用語集の GitHub の項目]({{ '/ja/docs/glossary/#github' | relative_url }}) を確認してください。

他の人と共同で作業する場合は、プロジェクトを管理するための GitHub Organization を作成するのもよいでしょう。
詳しくは [GitHub Orgs の項目]({{ '/ja/docs/glossary/#github-organizations' | relative_url }}) をご覧ください。

{:.alert .alert-blue}
メールアドレスとユーザー名は、すべてのコミットに記録されます。
これは履歴の完全性と真正性を保つための仕組みです。
多くの人はメールアドレスを公開したままにしています。
ただし、GitHub にはメールアドレスを非公開にできる `noreply` アドレスを設定する機能があります。GitHub の [メールアドレスのプライバシー設定](https://help.github.com/en/github/setting-up-and-managing-your-github-user-account/setting-your-commit-email-address#about-commit-email-addresses) の案内を確認するか、プロフィールのメール設定を見てみてください。
非公開のメールアドレスを設定した場合は、[お使いのパソコンで Git を設定する](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address#setting-your-commit-email-address-on-github) 際にも必ず同じアドレスを使うようにしてください。

## GitHub の使い方

GitHub には、ブラウザ上で直接プロジェクトのコードを管理・編集する機能があります。
リポジトリを用意すると（手順は少し後で説明します）、ウェブ画面上に中身が表示され、パソコンのフォルダを開いてファイルを見るのと同じように操作できます。

フォルダ名やファイル名をクリックすると中身を見ることができます。
テキストファイル (YAML、Markdown、CSV、HTML) を表示しているページでは、右上にある鉛筆アイコンをクリックすると組み込みのウェブエディタが開きます。

より高機能な環境で編集したい場合は、`.` キーを押すか、URL の「github.com」を「github.dev」に変えることで [github.dev ウェブエディタ](https://docs.github.com/en/codespaces/the-githubdev-web-based-editor) も使えます。何もインストールせずに、ブラウザ上で軽量版の Visual Studio Code テキストエディタが開きます。

CollectionBuilder-GH のプロジェクトを始める場合は、すべての作業を GitHub のウェブ画面だけで完結できます。ソフトウェアをインストールする必要はなく、すぐに始められるので、[プロジェクトのリポジトリ作成]({{ '/ja/docs/repository/' | relative_url }}) に進んでください。

他の種類のテンプレートを使う場合、GitHub はコードの同期やプロジェクト管理の中心になりますが、作業の大半は手元のパソコンで行います。そのため、このドキュメントの「ソフトウェアの準備」セクションを引き続き読む必要があります。
