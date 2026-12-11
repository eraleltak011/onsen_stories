# こね土の湯：立ち飲みとNPCの手持ち素材

素材のみの追加。ゲーム側の登録や既存アクションの切り替えは含まない。

## 主人公：立ち飲み

- `public/art/hero/life/milk-stand-work/right/`：作務衣
- `public/art/hero/life/milk-stand-casual/right/`：山吹の私服
- 両方とも右向き8枚、透過WebP、192×240、足元 [96,211]。左向きは基準点を保ったまま左右反転。
- 01〜02：ふた、03〜06：一気飲み、07〜08：飲み終わり。既存の牛乳と同じ [210,180,145,195,210,190,170,330] ms。
- 牛乳冷蔵庫など立って飲む場所では新ID、ベンチなど座って飲む場所では既存IDを選べる。既存の `milk-work` / `milk-casual` は変更していない。
- ゲーム側の登録先は `src/life-art-manifest.js`。モーションの呼び出しは既存の座り版と用途ごとに分ける。

## 名前のあるNPC

`public/art/npc-animations/<id>/` のアトラスとmanifestに `actions.gesture` を追加。従来の160×220の切り抜き、基準点、idle/talk/nodは維持。

| ID | しぐさ |
| --- | --- |
| senpai | 牛乳を差し出す |
| shopkeeper | 牛乳瓶を回して見せる |
| kouhai | タオルを広げて畳む |
| farmer | 手ぬぐいで額をぬぐう |
| driver | 時刻表を見る |
| grocer | 値札を貼り直す |
| curator | 小さなランプをかざす |
| thrift | 古いラジオに耳を寄せる |
| reception | 伝言をメモする |
| stationer | 腕時計を見る |
| baker | パンの紙袋を整える |
| stylist | 布を広げる |
| bookseller | 本をめくる |
| mina | 絵はがきの角をそろえる |
| nobu | 野鳥をスケッチする |

`src/npc-anim.js` は `j.actions` を読み込むが、現状の選択処理はidle/talk/nodのみ。仕草イベント中はgestureを経過時間で一回再生し、全コマの合計時間でidleに戻す。既存の図形小物・旧腕パーツを合わせて重複描画しない。keeper・riderは今回変更しない。

## 組み合わせ式の町の人

`public/art/townfolk/gesture-props/` に買い物袋、ラムネ瓶、回覧板、買い物メモ。小物画像を手の位置に置き、肌色に合った指を同じ基準点でその前へ重ねる。向きの反転は指と小物に同じ変換を適用する。
