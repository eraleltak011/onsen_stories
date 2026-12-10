# こね土の湯｜裏世界の路地・壊せる小物＋拾える物

配置先：`blender/assets/konetsuchi-props/urasekai/`。Blender 4.3.2、メートル実寸、Z上、正面−Y、足元中央が原点。小物庫の共通 palette.py / game_scale.py で仕上げ。外部テクスチャ不要、レンダー用舞台・カメラ・ライトは .blend に含みません。

| ID | 未破壊コレクション | 破壊後コレクション |
|---|---|---|
| crate | `Urasekai \| crate-intact` | `Urasekai \| crate-broken` |
| trash-bags | `Urasekai \| trash-bags-intact` | `Urasekai \| trash-bags-broken` |
| bottles | `Urasekai \| bottles-intact` | `Urasekai \| bottles-broken` |

同一の設置基準点で破壊前後を切り替え、破壊後は当たり判定を外す想定。割れ物は破片を記号化し、鋭い実写調にせず、灰紫の釉薬と朱色のラベルで見分けます。寸法は `urasekai-alley-pack.json` に記載。

拾えるコーヒー牛乳・十円玉は .blend にも収録。個別の透過WebP（192×240、足元 [96,211]）も同梱し、`pickups-manifest.json` で管理。十円玉は元データと違い、画面上で読めるようWebPだけ大きくしています。プレビュー画像の十円玉も見やすいよう拡大した表示です。

別シーンで全8コレクションをAppendし、二つのインスタンスで同じコレクションを参照できることと、接地・寸法を検証済み。ゲーム本体・衝突・破壊処理には未連携。
