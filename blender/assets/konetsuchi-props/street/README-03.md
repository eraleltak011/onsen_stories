# こね土の湯｜道路の小物 03
このフォルダの素材は `blender/assets/konetsuchi-props/street/` 用。3コレクションをひとつの .blend に収録。個別に Append できる。メートル実寸、Z上、正面−Y、原点＝底面中央。足元は実体のある受け皿、台座だけ。プレビューの床と照明は .blend に入っていない。

| ID | 外寸（m） | 足元（m） | 可動部 |
|---|---|---|---|
| bath-umbrella-stand | 0.520 × 0.340 × 0.8158 | 0.52 × 0.34 | `umbrella_1_grip` / `umbrella_2_grip` をZ方向に移動 |
| capsule-machine | 0.490 × 0.540 × 1.146 | 0.49 × 0.54 | `capsule_crank_pivot` はY回転、`capsule_return_flap` はX回転 |
| park-payphone | 0.536 × 0.466 × 1.164 | 0.536 × 0.466 | `telephone_receiver_pickup` は持ち上げ用。コードは初期姿勢の別パーツ |

## 台帳の行（配置名の例）
```python
('bath-umbrella-stand', '銭湯前の傘立て', ('st_bath_umbrella_stand_a',)),
('capsule-machine', 'カプセル自販機', ('st_capsule_machine_a',)),
('park-payphone', '公園入口の緑電話', ('st_park_payphone_a',)),
```
`Town | <ID>` を利用。シーン単位への倍率は既存オブジェクトと並べて決める。複数設置ならCollection Instanceと別配置IDを使う。二点を同じ台帳行のprefixで拾うと、2点間全部が一つの当たり判定になるので分ける。

Blender 4.3.2で既存Appendヘルパー、2インスタンスでの共有、町の名前抽出・閉状態の足元範囲、可動部の追従を確認。ゲーム内への投入とマスク生成、個別のアニメーションは未実施。共有コレクションのパーツを直接動かすと他の同じ物にも反映されるので、ゲーム側の動く差分は個別レンダーか別レイヤーに。
