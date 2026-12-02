---
title: GitHub Actions の応用
parent: 応用
nav_order: 8
---

# GitHub Actions の応用

CollectionBuilder のサイトをビルドして公開（デプロイ）するための基本的な GitHub Action を追加するには、手軽な [Pages 設定から使えるスターターワークフロー]({{ '/ja/docs/deploy/actions/' | relative_url }})を利用できます。
しかし、GitHub Actions では基本的なこと以上のこともできます！
GitHub Action を手動で追加したり編集したりしたくなる場合もあります。

このセクションでは、ワークフローをカスタマイズしたくなった場合に備えて、Action ファイルの仕組みを詳しく説明します。*スターターワークフローを使った場合は、ここを読む必要はありません。*

## Action の YAML を手動で追加する

GitHub Actions は、リポジトリの ".github/workflows/" ディレクトリに置かれた YAML ファイルとして追加するワークフロースクリプトです。
この YAML ファイルには、プロジェクトをビルドして公開する手順が書かれています。

"Settings"（設定）> "Pages"（ページ）からスターターワークフローを追加する代わりに、手動でファイルを作成することもできます。
以前はこれが既定の方法でしたが、GitHub がスターターワークフローを使いやすくしたことで、残念ながらこの方法は少し難しくなりました！
Action を何らかの形でカスタマイズしたい場合は、この手順を使うとよいでしょう。

GitHub Action を設定するには、プロジェクトのリポジトリに ".github/workflows/jekyll.yml" という名前のファイルを作成します。
この Action を追加するには、リポジトリの完全な「owner」管理者権限（「workflow」レベルのトークンを作成する権限）が必要です。
手元の環境での GitHub 認証には完全な権限が設定されていないことがあるため、権限の問題を避けるには、GitHub のウェブ画面から直接この手順を行うのが確実です。

リポジトリのトップページで、"Add file"（ファイルを追加）> "Create new file"（新しいファイルを作成）をクリックします。
ファイル名の入力欄に `.github/workflows/jekyll.yml` と入力します。
これにより、先頭にピリオドの付いた ".github" フォルダが作成され、その中に "workflows" フォルダ、さらにその中に "jekyll.yml" ファイルが作成されます。

下のエディタ欄に、次の Action を貼り付けます。

```{% raw %}
name: build site with jekyll and deploy on github pages

# runs when you push or merge PR to main
on:
  push: 
    branches: 
      - main
  pull_request:
    branches: 
      - main
  # Allows you to run this workflow manually from the Actions tab
  workflow_dispatch:

# Sets permissions of the GITHUB_TOKEN to allow deployment to GitHub Pages
permissions:
  contents: write
  pages: write
  id-token: write

jobs:
  jekyll:
    runs-on: ubuntu-20.04 
    steps:
      # checkout code
      - uses: actions/checkout@v3

      # Use ruby/setup-ruby to shorten build times
      # https://github.com/ruby/setup-ruby
      - uses: ruby/setup-ruby@v1
        with:
          ruby-version: 3.1 # Not needed with a .ruby-version file
          bundler-cache: true # runs 'bundle install' and caches installed gems automatically

      # use jekyll-action-ts to build
      # https://github.com/limjh16/jekyll-action-ts
      - uses: limjh16/jekyll-action-ts@v2
        with:
          enable_cache: true

      # use actions-gh-pages to deploy
      # https://github.com/peaceiris/actions-gh-pages
      - name: Deploy
        uses: peaceiris/actions-gh-pages@v3
        with:
          # GITHUB_TOKEN secret is set up automatically
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./_site
{% endraw %}
```

編集ページの下部までスクロールし、コミットメッセージを入力してファイルをコミットします。

コミットすると、新しいコミットをプッシュしたりプルリクエストをマージしたりするたびに、この Action が実行されます。

ただし、初回は GitHub Pages を手動で有効にする必要がある場合があります。
リポジトリの "Settings" を開き、サイドナビゲーションの "Pages" をクリックします。
"Source"（ソース）のドロップダウンで "Deploy from a branch"（ブランチからデプロイ）を選び、"Branch"（ブランチ）のドロップダウンで "gh-pages" を選んで保存します。
Pages を有効にしたあと、実際にサイトを公開するには、もう一度新しいコミットを作成する必要がある場合があります。

### Action の詳細

`on` キーは、"main" ブランチへのプッシュまたはプルリクエストのたびにビルドすることを指定しています（都合のよい別のブランチに変更することもできますが、gh-pages ブランチは使わないでください）。

`jobs` キーには、実行する作業の一覧が書かれています。
各 `uses` の値は GitHub 上のリポジトリになっており、コードを見て何をしているか確認したり、独自バージョンを用意したりできます。
このワークフローでは、次の処理を行っています。

- [actions/checkout@v3](https://github.com/actions/checkout) は、GitHub の main ブランチからコードをチェックアウトします。
- [ruby/setup-ruby@v1](https://github.com/ruby/setup-ruby) は、ビルド済みの Ruby とキャッシュされた gem を使ってビルド時間を短縮します。
- [limjh16/jekyll-action-ts@v2](https://github.com/limjh16/jekyll-action-ts) は、`jekyll build` の処理を実行します。
- [peaceiris/actions-gh-pages@v3](https://github.com/peaceiris/actions-gh-pages) は、生成された出力を `gh-pages` ブランチにコミットします。

リポジトリの "Actions"（アクション）タブではワークフローの進行状況が詳しく表示されるため、問題が起きたときに既定の GitHub Pages よりも原因を調べやすくなっています。
すべて正常に完了すると、最新のコミットメッセージの横に緑色のチェックマークが表示されます。
エラーが起きた場合は、赤い × マークが表示されます。

Action が実行されるたびに、"github actions" ボットによるコミットが記録され、新しくビルドされたサイトのファイルが "gh-pages" ブランチにプッシュされます。
