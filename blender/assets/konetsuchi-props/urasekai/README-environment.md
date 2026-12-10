# こね土の湯｜裏世界：夕闇の景観小物

別パック `urasekai-dusk-environment.blend`。Blender 4.3.2、メートル実寸、Z上、正面−Y、設置原点は足元中央。小物庫の palette.py / game_scale.py の仕上げを使用。外部画像・フォントの依存なし。見本用の照明とカメラは納品 .blend に含まれません。

| ID | 用途 |
| --- | --- |
| shadow-inari-torii | 黒い笠木と朱の縁、鏡字の「稲荷」。中央通路に当たり判定を置かない。 |
| vermilion-lantern-garland | 藍の夕闇用、朱の灯り5灯。吊り高さはモデルに収録。 |
| broken-violet-vending-machine | 紫に光るひび入り窓。取り出し口のふたは独立メッシュ。 |
| mossy-stone-lantern | 薄い琥珀色の小窓、屋根と足に苔。 |
| faded-alley-noren | 色あせた四枚の布。布は別々のメッシュ。高さはモデルに収録。 |

`Urasekai | <ID>` を個別Append。寸法と設置条件は `urasekai-dusk-environment.json`。鳥居は、当たり判定が必要な場合でもJSON記載の**二本の柱の足元だけ**に付ける。提灯と暖簾には地上の当たり判定を付けない。

別シーンで全5コレクションのAppend、各2インスタンスの寸法と原点を確認。ゲーム上での配置・衝突描画は未検証。
