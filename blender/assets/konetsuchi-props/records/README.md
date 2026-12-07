# こね土の小物庫 / レコード屋

**14点**。木目だけ本物寄り、エナメル・紙・つまみなどは丸みのあるこね土風。架空レーベルと架空の図柄のみ使用しています。素材はすべて Blender 内のノードまたは造形で、画像・フォントの別ファイルは不要です。

- `konetsuchi-records.blend` … Blender の元データ。各品は単独のコレクション・アセット。台紙の縮尺は一覧用のみ。
- `records-preview.jpg` … 見本一覧 (番号は下表)。
- `records.json` … コレクション名、名目寸法、原点、前方向。
- `make_records.py` … Blender 4.3 で検証した再生成スクリプト。

## 使い方

1. 移植先 Blender の「ファイル → 追加 (Append)」でこの .blend を開き、`Collection` 下の `REC / xxx` を選びます。`Preview / scaled display only` は選ばないでください。
2. 原点は各品の接地中心、上は +Z、正面は −Y。**1単位=1m**。アセットブラウザーからコレクションとして配置するか、追加後に各パーツを編集できます。レコードの表裏・プレーヤーのアーム・棚の盤などは別パーツです。
3. こね土の湯では、装飾だけなら既存の当たり判定・出入口・カメラは変えず、次回の背景再レンダーで合成します。歩行帯に食い込む什器の場合は、背景と歩行データをセットで要確認。

|#|小物|コレクション ID|
|--|--|--|
|01|朱ラベルの12インチ盤|vinyl_12in|
|02|ブルーアワー紙ジャケット|sleeve_blue_hour|
|03|クレイ・ビート紙ジャケット|sleeve_clay_beat|
|04|夕暮れ線紙ジャケット|sleeve_evening_line|
|05|試聴中のLPと木製スタンド|display_now_playing|
|06|空の木箱|bin_empty|
|07|12枚入り中古レコード木箱|bin_full|
|08|木台レコードプレーヤー|turntable|
|09|ウォールナットのスピーカー2本|speaker_pair|
|10|針メーター付きアンプ|amp|
|11|ヘッドフォンと木製台|headphones|
|12|クリーナー・ブラシの小皿|cleaning_kit|
|13|ジャンル別仕切り札3枚|genre_tabs|
|14|ホーローの卓上サイン|counter_sign|

再生成: `blender -b -t 8 --python-exit-code 1 --python make_records.py -- /保存先`
