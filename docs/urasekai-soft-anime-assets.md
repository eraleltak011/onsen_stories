# こね土の湯：裏世界・素材置き場

2D絵柄の裏世界用素材を置く専用ブランチです。シーン・判定・公開設定は変更していません。

| 素材 | 場所 | 内容 |
|---|---|---|
| 主人公2D | [hero-2d](../public/art/hero-2d) | 待機、傘ぎゅっ、歩き、走り、3段攻撃、回避、のけぞり、倒れ、起き上がり。起点の40枚を納品物と同一のハッシュで照合。 |
| 敵2D | [enemies-anime](../public/art/urasekai/enemies-anime) | かげぼうし、ちょうちんおばけ、化けぎつねの12ポーズに、かげ・ちょうちんの消滅各4コマ、狐の尻尾払い4コマ、独立した狐火3コマを追加。かげぼうしの[すべり移動・腕の攻撃](../public/art/urasekai/enemies-anime/kageboushi/MOTION.md)を各4コマ追加。ちょうちんの[浮遊と火を吐く動き](../public/art/urasekai/enemies-anime/chouchin/MOTION.md)を各5コマ追加。化けぎつねの[突進・白い姿への復帰](../public/art/urasekai/enemies-anime/bakegitsune/MOTION.md)を各5コマ追加。既存の単一ポーズを含め計55枚。 |
| 路地用の看板 | [プレビュー](../blender/assets/konetsuchi-props/urasekai/urasekai-alley-signs-preview.jpg)・[仕様](../blender/assets/konetsuchi-props/urasekai/README-alley-signs.md) | 青い琺瑯の方向看板と、傘修理のチョーク立て看板。編集用Blend、寸法と接地範囲のJSON付き。 |
| 戦闘の効果音 | [一覧](../public/audio/urasekai/soft-anime/README.md) | 傘の横払い・返し上げ・開く音、影と提灯に当たる音の5種。試作用のオリジナルOGG。 |
| 夜の路地の環境音 | [一覧](../public/audio/urasekai/soft-anime/ambient/README.md) | 夜風のループ、紙札のはためき、遠くの店の鐘。対戦音と別に使えるオリジナルOGG 3種。 |
| 回避・接地・復帰の演出 | [一覧・重ね合わせ](../public/art/urasekai/vfx-soft-anime/reaction/README.md) | 回避の風跡、接地の土ぼこり、白狐に戻る粒。独立した透過演出3種×4枚。 |
| 傘と影の演出 | [一覧・重ね合わせ](../public/art/urasekai/vfx-soft-anime/README.md) | 横払い、返し上げ、傘の展開、影の命中の4種×3枚。各アニメの原点と表示時間付き、判定とは別。 |

## 使うとき

- 実素材の絵は192×240透過WebP、足元は[96,211]。既存と同じ描画単位。各ディレクトリに再生マニフェストを同梱。
- 敵の絵は既存敵フォルダと分けてあるため、そのままではゲーム内の絵を置き換えません。ちょうちんの新しい攻撃コマに火は描き込んでいません。3コマ目に独立した狐火を重ねられます。従来の単一コマには狐火が描かれているので、そちらを使う場合は重ねないでください。
- 看板はBlenderでコレクションAppend・寸法・接地・インスタンス共有を確認。置き方や当たり方のゲーム内確認は未実施。
- 音はVorbis・1ch・44.1kHz、長さとピークを確認。ゲーム内接続と音量調整は未実施。

## 今回の追加制作分

素材専用ブランチの6回分では、敵の動き28コマ、演出24コマ、夜の環境音3種を追加。既存の主人公・敵の元のコマは保持。各セットの説明に再生時間と原点を記載。ゲーム内に組み込む順番は、回避・命中などの手応えに関わる演出を先に、環境音をその後にすると確認しやすいです。
