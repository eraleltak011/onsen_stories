# 町の通りのオブジェクト（当たり判定・前後関係・アクション）

## 仕組み
`blender/street.py` の `OBJECTS` に「ID・呼び名・メッシュ名の接頭辞」を1行書くと、そこから次が自動で決まる。

| 決まるもの | 中身 | 使われ方 |
| --- | --- | --- |
| 当たり判定 | 地面に接しているパーツの範囲（足元） | `public/maps/town.json` の `blocked`（`obj-<id>`） |
| マスク | その物だけのシルエット（手前の物に隠れた分は抜ける） | `public/art/sprites/town-obj-<id>.webp`（`--object-masks` で生成） |
| 画面上の位置 | 矩形・足元の点・セル範囲 | `town.json` の `objects` |

ゲーム側（`src/scene-objects.js`）は、夜は夜の、昼は昼の背景からマスクで物を切り抜き、人と一緒に足元の高さで並べて描く。物の奥に立つと、物が手前に描かれる。
`objectNear(map, cell)` で隣のオブジェクトが取れるので、アクション（座る・漕ぐ・投函する…）はIDに後から足せる。

長い物（用水路の柵・公園の生け垣）は橋や入口をふさがないよう、当たり判定は手で置いた `blocks` のまま（`OPEN_FOOTPRINT`）。

### 再生成
```sh
cd blender
Blender --background --python street.py -- --meta-only        # 当たり判定と objects だけ更新（数十秒）
Blender --background --python street.py -- --object-masks     # 全マスク（--only=swings,slide で一部だけ）
python3 apply_meta.py
```

## 今あるオブジェクト
| ID | 呼び名 | 候補アクション |
| --- | --- | --- |
| curve-mirror | カーブミラー | 覗く（自分が映る） |
| parked-bikes | 駐輪の自転車 | — |
| post-box | 郵便ポスト | 手紙を投函 |
| notice-board | 町内の掲示板 | 貼り紙を読む（既存スポット） |
| lane-bench | 裏通りのベンチ | 座る・猫をなでる |
| home-sign | 住宅の看板 | — |
| kei-truck | 軽トラ | 荷台の野菜を買う |
| canal-rail | 用水路の柵 | もたれる |
| lot-sign / lot-bike | 駐車場の看板・赤い自転車 | — |
| car-a / car-b | 軽自動車2台 | — |
| cart-corral | カート置き場 | カートを押す |
| lamp-south | 街灯 | — |
| park-hedge | 公園の生け垣 | — |
| swings | ブランコ | 漕ぐ |
| slide | すべり台 | すべる |
| fountain | 水飲み場 | 水を飲む |
| clock | 公園の時計 | 時刻を見る |
| park-bench | 公園のベンチ | 座る |
| park-sorting-bin | 公園の二連ごみ箱（dot さん作、`street/`） | 紙・ボトルの扉を別々に開ける（扉は `bin_door_paper_pivot` / `bin_door_bottles_pivot`） |
| bath-umbrella-stand | 銭湯前の傘立て（dot さん作、`street/`） | 傘を借りる・返す（`umbrella_1_grip` / `umbrella_2_grip`） |
| capsule-machine | カプセル自販機（dot さん作、パチンコ店の横） | ハンドルを回す（`capsule_crank_pivot`、取り出し口 `capsule_return_flap`） |
| park-payphone | 公園入口の緑電話（dot さん作） | 受話器を取る（`telephone_receiver_pickup`） |

## dot さんへの依頼テンプレート
既存の小物庫（`blender/assets/konetsuchi-props/`）と同じ形式で受け取れると、そのまま置けます。

```
『こね土の湯』町の通り用の屋外オブジェクトをお願いします。

■ 形式（小物庫 v04 と同じ）
- 新カテゴリ street/ に .blend ＋ JSON マニフェスト（コレクション名・寸法）
- メートル実寸、Z上、原点は底面の中央、正面は -Y
- game_scale.py の仕上げ基準（粘土らしさ、Coat/Sheen の使い分け）
- 画面では 1マス ≒ 45px。目印になる形（取っ手・ボタン・看板）は 1.5〜2倍に
- 地面に接するパーツは、実際に人が通れない範囲だけにしてください
  （足元の範囲がそのまま当たり判定になります）
- 動く部分（扉・ふた・座面など）があれば、別オブジェクトに分けて名前を付けてください
  （あとでアクションに使います）

■ 欲しいもの
1. （物の名前）… 置き場所：（例：銭湯前の歩道）、アクション予定：（例：飲み物を買う）
2. …
```
