---
title: GitLab
parent: 応用
nav_order: 3
---

# GitLab を使う

このドキュメントでは、リポジトリのホスティングサービスとして GitHub を使うことを前提としています。
しかし、CollectionBuilder を使うために GitHub は**必須ではありません**！

リポジトリのホスティングサービスは、バージョン管理、プロジェクト管理機能、そして公開（デプロイ）の選択肢を提供します。
代替となるサービスは増えています。
別のプラットフォームを使いたい場合は、[GitHub のソフトウェア準備の手順]({{ '/ja/docs/software/github/' | relative_url }})をご自身のサービスに置き換えて進めてください。

[GitLab](https://gitlab.com/) は、GitHub で利用できるのと同じ機能をすべて備えた、人気のある代替プラットフォームです。
大手 IT 企業（Microsoft が所有）と結びつきの強い GitHub に対するオープンソースの代替として、GitLab を選ぶ人は多くいます。

「DevOps プラットフォーム」を掲げているため、GitLab の画面は GitHub より技術寄りであり、初心者には最適ではないかもしれません。
また、GitHub Desktop は使えませんが、ほかの [GUI の Git ソフトウェアが利用できます](https://git-scm.com/downloads/guis)。

GitLab には強力な公開の選択肢と [GitLab Pages](https://docs.gitlab.com/ee/user/project/pages/) のホスティング機能が組み込まれているため、CollectionBuilder サイトをビルドするよう設定できます。
利点の 1 つは、無料アカウントでも非公開のリポジトリ*と*非公開のサイトを作成できる点です（[GitLab Pages のアクセス制御](https://docs.gitlab.com/ee/user/project/pages/pages_access_control.html#gitlab-pages-access-control)を参照してください）。

以下では、GitLab を使う手順の概要を説明します。

## GitLab をはじめる

GitLab はオープンソースのシステムであり、組織で独自に運用（セルフホスト）することもできます。
GitHub のようにホスティングされた版を使いたい場合は、[「GitLab SaaS」で無料アカウントを登録してください](https://gitlab.com/users/sign_up)。

- リポジトリは **"Projects"**（プロジェクト）と呼ばれます
- Organization（組織）は **"Groups"**（グループ）と呼ばれます
- プルリクエストは **"Merge Requests"**（マージリクエスト）と呼ばれます

--------------

## GitLab で CollectionBuilder のリポジトリを作成する

GitLab で新しい CollectionBuilder プロジェクトを立ち上げる方法は 2 つあります。

- GitHub のプロジェクトを取り込む（設定は手早いですが、CollectionBuilder テンプレートの開発履歴がすべて含まれるため、リポジトリが大きくなります）。
- 空のリポジトリにテンプレートのコードを手動で追加する（よりすっきりした方法です）。

これらのうち**どちらか 1 つ**を選んでください。

### GitHub からリポジトリを取り込む

- 上部のナビゲーションバーにある「+」アイコンから、"Create New project/repository"（新しいプロジェクト／リポジトリを作成）をクリックします。
- "Import project"（プロジェクトをインポート）をクリックします。
- "Repository by URL"（URL からリポジトリを指定）を選択します。
- "Git repository URL"（Git リポジトリ URL）の入力欄に、使いたい CollectionBuilder テンプレートのクローン用リンクを貼り付けます。たとえば CollectionBuilder-GH の場合は `https://github.com/CollectionBuilder/collectionbuilder-gh.git` です。
- プロジェクトに名前を付けます。
- "Project URL"（プロジェクト URL）の項目では、ご自身のユーザー名の下、または所属する "groups"（グループ）の下にプロジェクトを配置できます。通常はプロジェクト名がそのまま "project slug"（URL 末尾の識別名）の生成に使われます。
- GitLab では、公開プロジェクトも非公開プロジェクトも無料で作成できます。

取り込みが完了すると、CollectionBuilder リポジトリの完全なコピーができあがります。
GitHub の "Use this template"（このテンプレートを使う）方式とは異なり、これにはすべての履歴と開発用ブランチが含まれています。
そのため、最初に不要なものを整理しておきます。

- 左側のメニューの "Repository"（リポジトリ）の下にある "Branches"（ブランチ）をクリックします。
- 各ブランチ名の右にあるゴミ箱アイコンをクリックして、"main" 以外のブランチをすべて削除します。

### プロジェクトに CollectionBuilder テンプレートを手動で追加する

CollectionBuilder テンプレートをダウンロードします。

- 使いたい CollectionBuilder テンプレートのリポジトリを開きます。
- "Code"（コード）ボタンをクリックし、"Download ZIP"（ZIP をダウンロード）を選択します。
- ダウンロードした CollectionBuilder の ZIP ファイルを展開します。

新しいプロジェクトを作成します。

- GitLab で、上部のナビゲーションバーにある「+」アイコンから "Create New project/repository" をクリックします。
- "Create blank project"（空のプロジェクトを作成）を選択します。
- プロジェクトに名前を付けます。
- "Project URL" の項目では、ご自身のユーザー名の下、または所属する "groups" の下にプロジェクトを配置できます。通常はプロジェクト名がそのまま "project slug" の生成に使われます。
- "Project deployment target"（プロジェクトのデプロイ先）は既定のままにします。
- GitLab では、公開プロジェクトも非公開プロジェクトも無料で作成できます。
- "initialize repository with README"（README 付きでリポジトリを初期化する）にチェックが入っていることを確認します。

テンプレートのコードを追加します。

- GitLab のウェブ画面では、ファイルやフォルダをまとめてアップロードできません。そこでまず、[コマンドラインから Git を使ってプロジェクトのリポジトリを手元のパソコンにクローン]({{ '/cb-docs/docs/repository/clone/#clone-on-command-line' | relative_url }})します。
- 手元のパソコンで、プロジェクトのフォルダを開きます。
- ディレクトリ構造を保ったまま、CollectionBuilder テンプレートのファイルをすべてそのフォルダにコピーします。".gitignore" のような隠しファイルも忘れずに含めてください！
- ファイルをコミットします。
- 変更をプッシュします。

これで、きれいな状態の CollectionBuilder テンプレートプロジェクトがリポジトリに準備できました。

-------------

## URL 変数を編集する

GitLab でビルドするには、プロジェクトの "_config.yml" で URL 変数を設定する必要があります。

- テキストエディタまたはウェブエディタで "_config.yml" ファイルを開きます。
- "URL VARIABLES" セクションの下にある `url` と `baseurl` の行のコメントを解除します（つまり、行頭の `#` を削除します）。
    - `url` の値には、GitLab Pages で公開する場合 "https://username.gitlab.io" の形式で入力します（"username" の部分を、ご自身のユーザー名またはプロジェクトを所有するグループ名に、すべて小文字で置き換えます）。
    - `baseurl` の値には、プロジェクト名と同じ名前を（すべて小文字で）入力します。
    - `source-code` の値には、GitLab リポジトリのリンクを貼り付けます。
- 変更をコミットします。

編集後の URL VARIABLES セクションは次のようになります。

```
##########
# URL VARIABLES [optional if using GitHub Pages!]
#
# url is site domain, full URL to the production location of your collection
# on GitHub Pages follows the pattern username.github.io
url: https://examplename.gitlab.io 
# baseurl is path to location on the domain if necessary e.g. /digital/hjccc
# on GitHub Pages it is your github repository's name prefixed with a /
baseurl: /cb-gh-example
# location of code, the full url to your github repository
source-code: https://gitlab.com/examplename/cb-gh-example

```

## GitLab Pages のビルドを設定する

GitHub Pages とは異なり、GitLab には既定の Jekyll ビルド設定が自動で用意されていません。
GitLab Pages を使って CollectionBuilder サイトをビルドして公開するには、".gitlab-ci.yml" という名前の「CI/CD ファイル」を追加します。
この YAML ファイルには、環境の構築、サイトのビルド、そして公開の方法を GitLab に伝える指示が書かれています。

- プロジェクトリポジトリのルート（最上位のフォルダ）で「+」アイコンをクリックし、"This directory"（このディレクトリ）の下にある "New file"（新しいファイル）を選択します。これにより、空のウェブエディタのページが開きます。
- ファイル名の入力欄に `.gitlab-ci.yml` と入力します（先頭の `.` を忘れずに入れてください）。
- エディタの入力欄に、次の YAML を慎重に貼り付けます（[スニペットファイル](https://gitlab.com/-/snippets/2368507)からコピーすることもできます）。

```
# Build CollectionBuilder using Jekyll

# use Ruby image that matches the version you are using locally
image: ruby:3.1

# set to production environment build
variables:
  JEKYLL_ENV: production
  LC_ALL: C.UTF-8

# install bundler, then install from Gemfile
before_script:
  - gem install bundler
  - bundle install

# build and deploy site
pages:
  stage: deploy
  script:
    - bundle exec jekyll build -d public
  artifacts:
    paths:
      - public
  only:
    variables:
      - $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

```

- ファイルをコミットします。

コミットすると、新しいファイルがリポジトリに表示され、「パイプライン」がすぐに動き始めます。
進行状況は、左側のメニューの "CI/CD" の下にある "Jobs"（ジョブ）をクリックして確認できます。
ビルドが完了すると、GitLab Pages が自動的に有効になり、サイトは "https://username.gitlab.io/repositoryname/" の URL で公開されます。

既定では、非公開リポジトリは "Access Control"（アクセス制御）が有効になっており、プロジェクトに追加した共同作業者だけが *GitLab にログインした状態で*公開サイトを閲覧できます。
設定は左側のメニューの "Settings"（設定）> "Pages"（ページ）から確認できます。

注意点：

- プロジェクトには "Gemfile" が必要です（既定の CollectionBuilder テンプレートには含まれています）。
- 上記のファイルでは Ruby バージョン 3.1 を使っています。手元のパソコンで使っている Ruby のバージョンに合わせて変更するとよいでしょう。
