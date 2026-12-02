---
title: リポジトリを開く
parent: リポジトリ
nav_order: 3
---

# リポジトリを開く

初めてコンピューターにクローンした直後はリポジトリを簡単に開けますが、Visual Studio Code や GitHub Desktop を一度閉じたあと、再び作業を始めようとしたときにリポジトリの開き方を思い出すのが少し難しいことがあります。

プロジェクトのリポジトリはコンピューター上にある単なるファイルのフォルダーにすぎず、おそらく "/Documents/Github" フォルダーの中にあることを覚えておいてください。
リポジトリのフォルダーには、エクスプローラー (Windows) や Finder (Mac) を使って移動できます。
また、Visual Studio Code や GitHub Desktop を使ってリポジトリを開く方法もいくつかあります。

## Visual Studio Code を使ってリポジトリを開く

1. Visual Studio Code アプリケーションを開きます。
2. 上部のメニューから、"File > Open Folder"（ファイル > フォルダーを開く）(Windows) または "File > Open..."（ファイル > 開く...）(Mac) を選択します。
3. エクスプローラーまたは Finder でプロジェクトのリポジトリのフォルダー（おそらく "/Documents/GitHub" の中）を選び、"Open"（開く）を選択します。

最近作業したプロジェクトであれば、File > Open Recent（ファイル > 最近使用した項目を開く）の一覧にも表示されているはずです。

## GitHub Desktop を使ってリポジトリを開く

1. GitHub Desktop アプリケーションを開きます。
2. アプリケーションの左上にある "Current Repository"（現在のリポジトリ）ドロップダウンを見つけてクリックし、開きたいリポジトリを選択します。
3. 上部のメニューから "Repository"（リポジトリ）を見つけてクリックし、"Open in Visual Studio Code"（Visual Studio Code で開く）を選択します。
    - 別の方法として、"Open the repository in your external editor"（外部エディタでリポジトリを開く）と書かれた枠内にある "Open in Visual Studio Code" ボタンをクリックすることもできます。

{% include feature/image.html img="open-repository.gif" alt="GitHub Desktop で上部のメニューの Repository をクリックし、Open in Visual Studio Code を選択している画面" border=true width="80%" %}
