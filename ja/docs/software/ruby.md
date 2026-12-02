---
title: Ruby のインストール
parent: ソフトウェアの準備
nav_order: 3
---

# Ruby のインストール

[Ruby](https://www.ruby-lang.org/en/) は、ウェブアプリケーションで広く使われているオープンソースのプログラミング言語です。
CollectionBuilder を使うために **_Ruby について何か知っておく必要はありません_** が、お使いのパソコンで Jekyll を動かすために必要です。

Jekyll には Ruby 2.5.0 以上が必要ですが、通常はより新しいバージョンの Ruby を使います。

お使いの OS（たとえば Mac）によっては、開発環境の準備の中でここがいちばん複雑になることがあるため、手順を 3 つのセクションに分けました。

- [Windows での Ruby]({{ '/ja/docs/software/ruby_windows/' | relative_url }})
- [Mac での Ruby]({{ '/ja/docs/software/ruby_mac/' | relative_url }})
- [Linux での Ruby]({{ '/ja/docs/software/ruby_linux/' | relative_url }})

これらは私たちの環境でうまくいった方法ですが、さらにヒントが必要な場合は Jekyll 公式の[インストールガイド](https://jekyllrb.com/docs/installation/)もあわせて参照してください。

## Ruby インストールのヒント

{:.alert .alert-red}
ずいぶん前に Ruby と Jekyll をインストールしたものの、一度も更新していないということはありませんか？
古いバージョンの Ruby や Jekyll による不具合や競合は、私たちが指導する中でよく出会うつまずきポイントです。
そもそもどうやってインストールしたか覚えていない場合、既存のバージョンをアンインストールするのは分かりにくく大変かもしれませんが、正しく動く最新のバージョンをそろえるためにも、最初からやり直すことをおすすめします。

{:.alert .alert-purple}
Ruby のバージョンを切り替えたり更新したりしたあとで、Jekyll を使おうとして Bundler のエラーが出た場合は、リポジトリ内にある古い "Gemfile.lock" を削除すると、たいていすぐに解決します。

{:.alert .alert-yellow}
Gem は、Ruby に付属しているツールで、お使いのパソコンに Ruby Gems のパッケージをインストールするために使います。
すでに Ruby をインストールしている場合や、エラーが出ている場合は、`gem update --system` を実行して Gem を最新の状態にしておくことをおすすめします。
