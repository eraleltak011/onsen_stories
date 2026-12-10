# こね土の湯

Blenderで作った粘土ジオラマの銭湯を歩くブラウザゲーム（Canvas 2D）。スマホ対応。

- ゲーム: https://eraleltak011.github.io/onsen_stories/
- スマホ表示を強制: https://eraleltak011.github.io/onsen_stories/?mode=phone （縦持ちのスマホでは自動で切り替わる）

mainへのpushでテスト → ViteでビルドしてGitHub Pagesへ公開します（Settings → Pages → Source: GitHub Actions）。

## しくみ

背景はBlenderでレンダリングした静止画（webp）で、ゲームは2Dで主人公・小物・湯気を重ねます。
3Dモデル（GLB）をスマホで動かす方式はやめました。粘土の質感・照り返し・灯りを画像に焼き込めるので、
見た目が保てて、スマホでも軽く動きます。

- 部屋: 玄関・廊下・脱衣所・大浴場・サウナ・露天風呂（`blender/*.py`）
- 町の通り: お稲荷さん〜銭湯〜スーパー〜角のお地蔵さん〜裏通りの店が一枚の横長マップ（`blender/street.py` が `town.py` と `lanes.py` を中に組み込んで描く。画面より広いマップはカメラが追う）
- 動線: 廊下 → 女湯 → 脱衣所 → 大浴場 → 露天風呂 / サウナ。男湯は準備中。
- 脱衣所の籐かごの前で「タオルに着替える」。洗い場の風呂椅子に座れる。
- 当たり判定・扉・湯の流れ・灯り・湯気の位置は、Blenderのシーンから `public/maps/*.json` と `src/blender-art.js` に書き出す。

## ローカル

```sh
npm ci
npm run dev -- --host 0.0.0.0   # 同じWi-Fiのスマホから http://<MacのIP>:5173/ で確認
npm test
```

部屋の描き直し（Blender 5.x、Mac）:

```sh
./build.sh            # 全部屋
./build.sh bath       # 1部屋だけ
```

レンダリングは手元で行い、書き出したwebp・JSONをコミットします（CIではレンダリングしません）。
