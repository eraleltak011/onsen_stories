# 町の通り：公園の二連ごみ箱
`blender/assets/konetsuchi-props/street/` に置く形式。Blender 4.3.2、メートル、Z上、正面−Y、足元中央が原点。外寸 0.82 × 0.4265 × 0.854 m、閉状態の底台座の外周 0.82 × 0.42 m。コレクション `Town | park-sorting-bin`。

- Collection Instance 1点目の名前を `st_park_bin_a` にしたときの `blender/street.py` の登録例：
  `('park-sorting-bin', '公園の二連ごみ箱', ('st_park_bin_a',)),`
- 2点目を置く場合は `st_park_bin_b` と別のID。二点を同じ行の接頭辞でまとめると矩形が合算されるので避ける。どちらも同じCollectionを参照できる。
- `bin_door_paper_pivot`（紙）と `bin_door_bottles_pivot`（ボトル）は別の可動部。Z軸で開閉。普段は閉状態、レバーやアイコンは扉と一緒に動く。共有Collectionの中を直接動かすと全参照に反映されるため、個別アクションは独立したレイヤーか個別コピーで行う。
- 現行のCollection Instanceの当たり判定はインスタンス全体の平面範囲。閉状態の前側ラベルが台座より6.5 mmだけ張り出す。開いた状態で固定当たり判定を再生成しない。メートル→シーン倍率は現地の既存物に合わせる。
- `feat/town-expand` の `object_parts` / `world_box` をBlenderで使い、名前で1点だけ拾えること、閉状態の範囲、扉を左右別々に開けられることまで確認。マップへの配置、マスク再生成とゲーム内プレイは未実施。
