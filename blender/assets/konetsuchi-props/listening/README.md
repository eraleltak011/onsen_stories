# レコードと喫茶・暮らしの小物 / v04

[全17点のカタログ](listening-catalog.jpg) ／ [ゲーム縮尺：1セル45px](listening-at-45px.jpg)

- **レコード屋・リユース店**：オリジナルLPジャケット5種（夜更けの月、田園鉄道、喫茶時間、雪山の朝、紫のグルーヴ）、穴あり7インチ盤、木のジャケットスタンド、布張りのレコードケース、LP試聴棚セット。
- **喫茶・休憩所・自宅**：卓上ラジオ、カセット、コーヒーカップと受け皿、ホーローのコーヒー缶、雑誌三冊、ニス木目のローテーブル、喫茶店のラジオ卓セット。
- **ナイトクラブ・レトロ喫茶**：丸窓ジュークボックス。選択キーと布グリルは別パーツ。操作や音は未実装。

listening.blend の Collection → Listening | … を Append。寸法と全IDは [listening.json](listening.json)。+Zが上、正面−Y、足元中央原点。ネイティブはm、既存マップは1 unit/セルなので置き場所に合わせて倍率を調整してください。
ヘルパーなら place("listening", "Listening | jukebox", (x, y, z), scale=3.8) も可（倍率は参考値）。既存の kit.py やマップには変更なし。

レコードは大きな図柄と明度差を優先。木ニス・ホーローは Coat、ケースやスピーカー布は Sheen。既存の材質IDを再利用し、新色も共有パレットで管理しています。試聴棚と喫茶卓は単品の Collection Instance を組み合わせたセットです。
見本のグリッドでは .26 m が横45pxに相当します。右下の盤は平置き。本体マップには未配置です。

再生成・レンダー：blender -b -t 8 --python-exit-code 1 --python build_listening.py -- --render
カタログの文字と JPEG を再生成するには、Pillow 環境で python make_previews.py を実行（任意で日本語フォントファイルを第1引数に指定）。
