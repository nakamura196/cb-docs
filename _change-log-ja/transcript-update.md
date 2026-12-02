---
title: object_transcript の記法の更新
release: 2023-10-16
---

"object_transcript" 項目でファイルを参照する際の記法が、ほかのオブジェクト（資料のファイル）の項目で使われている相対 URL の記法に合わせる形で更新されました。
ローカルの文字起こしファイルへの参照は、今後必ず `/` から始める必要があります（例: `/objects/demo_01.md`）。
また、テンプレートの仕組みでも、プロジェクトのリポジトリ内のどのフォルダにある文字起こしファイルでも読み込めるようになりました（例: `/transcripts/example.txt` や `/text/demo_003.md` など）。

詳しくは [CB-CSV のメタデータのドキュメント]({{ '/ja/docs/metadata/csv_metadata/#object_transcript' | relative_url }})をご覧ください。
