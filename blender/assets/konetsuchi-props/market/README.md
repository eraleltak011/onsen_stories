# 青果と売り場の小物 v03

`market-02.blend` の **Market | ...** コレクションが追加用素材。寸法・IDは [JSON](market-02.json)。
青果10点、什器3点、配置済みセット2点。どれも Blender で編集可能。
[45pxのチェック画像](market-at-45px.jpg)は720×405の検証用セット、[カタログ](market-catalog.jpg)は拡大見本です。実際のゲーム画面を変更するものではありません。

- 青果: とうもろこし、白菜、濃紫のなす、ピーマン、葉つきかぶ、しょうが、れんこん、しいたけ、いちご、枝豆。
- 什器: ホーロートレイ、浅木箱、帆布の買い物袋。
- 配置済み: 濃紫のなすと赤いいちごの平台、とうもろこしとピーマンの箱。中身は Collection Instance。

```python
from place_asset import place
place("market", "Market | market-counter", (3.2, 4.0, 0.0), scale=3.8)
```

上の座標は仮の例。1セルを0.26mとする検証シーンを付属させ、解像度720×405で横方向1セルが45pxになることをカメラ投影で確認。部屋の縮尺は既存モデルに合わせること。
`game_scale.py` のレシピはこの追加素材に焼き込み済み。既存マップ用の `kit.glaze()` を新素材に重ねると艶・凹凸が二重調整されるので、呼ばずに配置する。マップ側の `blender/kit.py` と `blender/market.py` はこの追加では変更しない。

再生成: `blender -b -t 6 --python-exit-code 1 --python market/build_market_02.py -- --render`
