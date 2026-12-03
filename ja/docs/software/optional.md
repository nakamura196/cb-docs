---
title: ImageMagick と Ghostscript
parent: ソフトウェアの準備
nav_order: 8
---

# ImageMagick と Ghostscript
{: id="imagemagick-and-ghostscript" }

ほとんど（*すべてではありません！*）の CollectionBuilder プロジェクトでは、デジタルオブジェクト（資料のファイル）のコレクション、つまり JPEG、PDF、MP3 などを扱います。
CollectionBuilder-CSV プロジェクトで使うデジタルファイルを一括処理するために、以下に示すソフトウェアを使用します。

この方法は**任意**で、GH や SHEETS では不要ですし、すでに適切な画像を用意している場合や、別の手順（たとえば PhotoShop や [GIMP](https://www.gimp.org/) を使う方法）でオブジェクトを処理している場合もあります。

CB-CSV テンプレートには、PDF や画像の資料から派生画像を自動作成する [Rake](https://github.com/ruby/rake) タスクが含まれています。
Rake はすべての Ruby に標準で含まれているため、Jekyll を使っていればすでにインストールされています！

ただし、[CollectionBuilder の Rake タスク]({{ '/ja/docs/objects/derivatives/#generate-derivatives-rake-task' | relative_url }}) `generate_derivatives` を使うには、コマンドラインツールの [ImageMagick](https://imagemagick.org) と [Ghostscript](https://www.ghostscript.com/) をパソコンにインストールしておく必要があります。
これらは*とても*広く使われているオープンソースのツールで、多くのアプリケーションやウェブプラットフォームでデジタルオブジェクトの処理に利用されているほか、手元のパソコンでの一括処理にも役立ちます。

### Windows へのインストール

- [ImageMagick のダウンロードページ](https://imagemagick.org/script/download.php)を開き、推奨されているバージョン（一覧の一番上にあるもの）をダウンロードします。
- このファイルは単体で動作するインストーラーなので、ダウンロード後にダブルクリックし、初期設定のままパソコンにインストールします。
- [Ghostscript のダウンロードページ](https://ghostscript.com/releases/gsdnld.html)を開き、"AGPL release"（AGPL リリース）を選びます。
- このファイルは単体で動作するインストーラーなので、ダウンロード後にダブルクリックし、初期設定のままパソコンにインストールします。

### Mac へのインストール

[Homebrew](https://brew.sh/) を使ってインストールします。

- ターミナルを開きます。
- 次のコマンドを入力します: `brew install imagemagick`
- 次のコマンドを入力します: `brew install ghostscript`

### Linux へのインストール

Linux では、お使いのディストリビューションのリポジトリから imagemagick と ghostscript のパッケージをインストールします。

- Ubuntu の場合: `sudo apt install imagemagick ghostscript`

*ヒント:* Linux でリポジトリから ImageMagick をインストールすると、おそらく旧版の ImageMagick 6 が入り、現在のバージョン 7 とはコマンドがわずかに異なります。
こちらの Rake タスクは、バージョンの違いを自動で処理します。
あるいは、最新の Magick を使いたい場合（ただし設定や管理は手動で行う必要があります）は、[ImageMagick のダウンロードページ](https://imagemagick.org/script/download.php)からバイナリ版を入手できます。
