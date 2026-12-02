---
title: 地図ページ
parent: テーマの設定
nav_order: 8
---

# 地図ページ

"_data/theme.yml" のこのセクションでは、コレクションの地図ページのオプションを設定します。
なお、資料のポップアップの内容は ["_data/map-config.csv"]({{ '/ja/docs/customization/config-map/' | relative_url }}) で設定します。

### auto-center-map:
- すべての地点が画面に収まるように地図を自動で調整します。
- 地図の中心とズームを手動で設定したい場合は、この値を `false` にし、latitude、longitude、zoom-level の各オプションを設定します。
```yaml
auto-center-map: true
```

### latitude:
- auto-center-map オプションを使わない場合に、地図の中心を手動で指定するために使います。
```yaml
latitude: 46.727485
```

### longitude:
- auto-center-map オプションを使わない場合に、地図の中心を手動で指定するために使います。
```yaml
longitude: -117.014185
```

### zoom-level:
- auto-center-map オプションを使わない場合に、地図のズームレベルを設定します。数値が大きいほど、より拡大表示されます。
	- 範囲: [`0` - `18`] の任意の整数
```yaml
zoom-level: 5
```

### map-base:
- 地図のベースマップレイヤーを指定します。
	- 選択肢: `Esri_WorldStreetMap`、`Esri_NatGeoWorldMap`、`Esri_WorldImagery`（既定値: Esri_WorldStreetMap）
```yaml
map-base: Esri_WorldImagery
```

**以下の項目では、「地図検索（map search）」と「地図クラスター（map cluster）」の機能を設定します。同じ場所に多くの資料がある大規模なコレクションでは、map-cluster オプションを有効にし、map-search 機能を無効にすることをおすすめします。**

### map-search:
- 右上の大きな虫眼鏡アイコンから、ユーザーが地図を検索できるようにします。
	- 大規模なコレクションには推奨されません。
	- 選択肢: `true`、`false`
```yaml
map-search: true
```

### map-search-fuzziness:
- 検索語のあいまい一致の度合いを調整します。
	- 範囲:
		- `0` = 完全一致のみ
		- `1` = すべてに一致
```yaml
map-search-fuzziness: 0.35
```

### map-cluster:
- 近くにあるマーカーをまとめて表示（クラスター化）します。
	- 大規模なコレクションや、同じ場所に多くの資料があるコレクションに推奨されます。
	- 選択肢: `true`、`false`
```yaml
map-cluster: true
```

### map-cluster-radius:
- クラスターの大きさを指定します。半径を小さくすると小さなクラスターが多数作られ、大きくすると大きなクラスターが少数作られます。
	- 範囲: `10` 〜 `80`
```yaml
map-cluster-radius: 25
```

{:.alert .alert-green}
**ヒント:** ユーザーは、ブラウザ上の地図の右上にあるレイヤーボタンをクリックすることで、地図に使われている**レイヤー**を切り替えられます。<br><br>右上のレイヤーボタンのすぐ下にある虫眼鏡アイコンをクリックすると、地図を**検索**できます。
