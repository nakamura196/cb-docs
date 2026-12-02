---
title: Sass の移行
release: 2025-03-04
---

新しいバージョンの Sass で多数の[破壊的変更](https://sass-lang.com/documentation/breaking-changes/)が予定されているため、新しくインストールして使っている環境では、サイトをビルドする際にターミナルに大量の非推奨警告が表示されていました。
"assets/css/cb.scss" と "_sass/" のパーシャルを書き直し、古い Sass コードを取り除いて、そうした不安になるメッセージが出ないようにしました。
