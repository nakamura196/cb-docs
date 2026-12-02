---
title: Codespaces
parent: 応用
nav_order: 4
---

# GitHub Codespaces

[Codespaces](https://github.com/features/codespaces) は、ウェブブラウザの中で開発環境をそのまま開ける、ほぼ無料で使える GitHub のサービスです。
設定ファイルをいくつか用意してボタンをクリックするだけで、クラウド上で動くコンテナに接続されたターミナル付きの VS Code エディタを使えるようになります。

つまり、何もインストールせずに CollectionBuilder プロジェクトを開発できます！
手元のパソコンにすべてのソフトウェアをインストールできない場合や、インストールの手順を省いて本格的な開発環境を教えたい場合に、Codespaces はよい代替手段になります。

Codespaces は従量課金制である点にご注意ください。
GitHub には無料の利用枠がありますが、内容はいつでも変更される可能性があります。
無料枠が正確にどれくらい持つかを知るのは少し難しいですが、私たちの経験（2026 年）では、基本的なコレクションのセットアップ、設定、テストを行うには十分すぎるほどです。

## GitHub Codespaces を設定する

Codespaces を使うには、CollectionBuilder プロジェクトの ".devcontainer" フォルダに 2 つのファイル（"Dockerfile" と "devcontainer.json"）を追加します。

GitHub 上で、通常どおり CollectionBuilder プロジェクトのリポジトリを作成します。
その後、以下の手順で設定ファイルを追加します（この作業は最初の 1 回だけで構いません）。

### devcontainer.json
 
1. プロジェクトリポジトリのトップページを開きます。
2. "Add file"（ファイルを追加）をクリックし、"Create new file"（新しいファイルを作成）を選びます。
3. テキストエディタの上にある "Name your file"（ファイル名を入力）の入力欄をクリックします。`.devcontainer/devcontainer.json` と入力します（これにより新しいフォルダとファイルが作成されます）。
4. エディタの本文に次の JSON を貼り付けます。

```
{
  "name": "CollectionBuilder",
  "build": {
    "dockerfile": "Dockerfile",
    "context": ".."
  },
  "postCreateCommand": "bundle install",
  "forwardPorts": [4000],
  "workspaceFolder": "/workspaces/${localWorkspaceFolderBasename}",
  "remoteUser": "vscode"
}

```

### Dockerfile

1. プロジェクトリポジトリのトップページを開きます。
2. "Add file" をクリックし、"Create new file" を選びます。
3. テキストエディタの上にある "Name your file" の入力欄をクリックします。`.devcontainer/Dockerfile` と入力します。
4. エディタの本文に次の設定を貼り付けます。

```
FROM mcr.microsoft.com/devcontainers/base:ubuntu-24.04

ARG RUBY_VERSION=4.0.5

# Install system dependencies and CollectionBuilder tooling.
RUN apt-get update \
  && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    build-essential \
    autoconf \
    bison \
    libssl-dev \
    zlib1g-dev \
    libyaml-dev \
    libreadline-dev \
    libgmp-dev \
    libncurses5-dev \
    libffi-dev \
    libgdbm-dev \
    libdb-dev \
    libbz2-dev \
    liblzma-dev \
    libsqlite3-dev \
    uuid-dev \
    rustc \
    curl \
    ca-certificates \
    git \
    imagemagick \
    ghostscript \
  && rm -rf /var/lib/apt/lists/*

# Install rbenv + ruby-build and compile the requested Ruby version.
ENV RBENV_ROOT=/usr/local/rbenv
ENV PATH=${RBENV_ROOT}/bin:${RBENV_ROOT}/shims:${PATH}

RUN git clone https://github.com/rbenv/rbenv.git ${RBENV_ROOT} \
  && mkdir -p ${RBENV_ROOT}/plugins \
  && git clone https://github.com/rbenv/ruby-build.git ${RBENV_ROOT}/plugins/ruby-build \
  && ${RBENV_ROOT}/plugins/ruby-build/install.sh \
  && rbenv install ${RUBY_VERSION} \
  && rbenv global ${RUBY_VERSION} \
  && gem update --system \
  && gem install bundler \
  && rbenv rehash

RUN chown -R vscode:vscode ${RBENV_ROOT}

```

*注:* Dockerfile の先頭で Ruby のバージョンを指定しています（上記の例では `4.0.5`）。
必要に応じて、最近の安定版に更新してください。

## Codespace を起動する

設定ファイルを用意できたら、いつでも Codespace を起動できます。

1. プロジェクトリポジトリのトップページを開きます。
2. "Code"（コード）ボタンをクリックします。
3. ドロップダウンの中で、"Codespaces" タブをクリックします。
4. 初めて使う場合は、"Create codespace on main"（main に Codespace を作成）ボタンをクリックします。以前すでに Codespace を起動したことがある場合は、その名前をクリックして再起動します（名前はランダムに付けられます）。

新しいブラウザウィンドウ（"github.dev" ドメイン）が開き、VS Code が表示されます。
エディタにファイルが表示されることがありますが、コンテナの読み込みが終わるまで待ってください。
ターミナルが開いて空のプロンプトが表示されたら、準備完了です。

初回は Codespace のビルドに 5 分以上と長い時間がかかりますが、そのままお待ちください！
[CB ソフトウェアの準備セクション]({{ '/ja/docs/software/' | relative_url }}) にあるものを*すべて*インストールしているためです。
同じ Codespace を次回以降使うときは、ずっと速く起動します。

読み込みが終われば、この Codespace は手元のパソコンに完全な CB 環境を用意したのと同じように使えます。

### 開発用サイトを表示する

サイトを表示するには、ターミナルで `bundle exec jekyll s` と入力します（手元のパソコンで行うのと同じです）。

右下に "Your application running on port 4000 is available"（ポート 4000 で実行中のアプリケーションを利用できます）という通知が表示されます。
"Open in Browser"（ブラウザで開く）ボタンをクリックします。

### 変更をコミットする

コミットするには、Source Control（ソース管理）ペインを使います。

"Sync Changes"（変更の同期）/ git push を忘れないようにしてください！

Codespace は別のコンピュータであり、GitHub リポジトリとは自動で同期されません。
手元のパソコンで作業するときと同じです。

同様に、既存の Codespace を再起動したり開き直したりしても、GitHub から最新の履歴は自動で取得されません。
作業を始める前に、必ず git pull を行ってください！
左下の "main"（またはブランチ名）の隣にある更新アイコンをクリックします。

### オブジェクト（資料のファイル）

"objects" ディレクトリにファイルを追加するには、手元のパソコンのファイルエクスプローラから、VS Code の Explorer（エクスプローラ）ペインにある "objects" フォルダへドラッグ＆ドロップします。

その後は、手元のパソコンと同じように、`rake generate_derivatives` などの Rake タスクを実行できます。

## Codespace を停止する

まず、すべての変更をコミットしてプッシュしたことを確認してください！

次に、VS Code を開いているブラウザのタブを閉じます。

ブラウザを閉じただけでは、コンテナは停止しません。
操作がない状態が続けばいずれ自動で停止しますが、利用枠を無駄に消費しないよう、手動で Codespace を停止してください。

プロジェクトリポジトリのトップページで、"Code" ボタンをクリックし、"Codespaces" タブを開いて、自分の Codespace の名前を探します。
名前の近くにあるメニューアイコンをクリックし、"Stop codespace"（Codespace を停止）を選びます。

また、[github.com/codespaces](https://github.com/codespaces) にアクセスすれば、すべての Codespace をまとめて管理できます。
