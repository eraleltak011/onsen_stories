# こね土の湯

Blenderで作った銭湯のブラウザゲームとGLB確認画面。

- ゲーム: https://eraleltak011.github.io/onsen_stories/?mode=phone
- GLB確認: https://eraleltak011.github.io/onsen_stories/glb.html

Settings → Pages → Build and deployment → Source を GitHub Actions に設定します。
mainへのpushで玄関・廊下・大浴場・脱衣所・サウナのGLBを生成し、ViteでビルドしてPagesへ公開します。
Actionsの `glb-models` 成果物からGLBをダウンロードできます。PRは生成・ビルドのみです。

## ローカル

Node.js 24で `npm ci`、`npm run dev -- --host 0.0.0.0`。
Blender 4.xで以下を実行するとGLBを生成します（静止画レンダ不要）。

```sh
blender --background --python-exit-code 1 --python blender/entry.py -- --glb
blender --background --python-exit-code 1 --python blender/hallway.py -- --glb
```

GLB画面は回転・拡大のモデル確認用です。ゲーム本編は現在Canvas 2Dです。
GLB材質は基本色・粗さに簡略化しています。元の木目・粘土ノイズ・光加工の再現は未対応です。
スマホの実測性能はまだ確認していません。モデル統計は models/*.json に出力します。
モデル表示には外部配信のmodel-viewerを使用します。

大浴場・脱衣所・サウナは `blender/bath_rooms.py` で新規作成したGLB確認用の部屋です。既存背景を参考にした別モデルで、ゲーム本編への接続は今後の作業です。
