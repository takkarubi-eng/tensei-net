# 転生スロット ― 神引きか、詰みか ―

3つのリールを止めて来世が決まる、15秒の運＋反射ブラウザゲーム。PWA対応（ホーム画面に追加・オフラインで遊べる）。

## ファイル構成
```
index.html             ゲーム本体（HTML/CSS/JS、外部ライブラリなし）＋ SW 登録
manifest.webmanifest   PWA マニフェスト
sw.js                  Service Worker（全ファイルをプリキャッシュ）
icons/                 icon-192/512、maskable-192/512、apple-touch-icon(180)
.nojekyll              GitHub Pages で Jekyll 処理をしない
.github/workflows/pages.yml  main への push で GitHub Pages に自動デプロイ
```

## GitHub Pages で公開する手順
1. このブランチを `main` にマージする
2. リポジトリの Settings → Pages → Build and deployment → Source を **GitHub Actions** にする
   （非公開リポジトリで Pages を使うには GitHub Pro 以上が必要。無料プランならリポジトリを Public にする）
3. Actions タブの「Deploy to GitHub Pages」が成功すると `https://takkarubi-eng.github.io/youtube/` で公開される
4. 公開URLが決まったら `index.html` の `GAME_URL` をそのURLに変更し、`sw.js` の `CACHE_VERSION` を上げて push

他の静的ホスティング（Netlify / Cloudflare Pages / Vercel など）でも、上のファイルをそのまま HTTPS で配信すれば PWA として動きます。

## 現在の公開版
- Claude Artifact: https://claude.ai/artifact/1MYpoeYDgNYJNRHXuidg5h（`GAME_URL` の現在値。アーティファクト上では SW は動かず通常のWebページとして動作）
