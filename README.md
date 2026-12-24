# FORTRESS BLAST

ポトリス風のターン制砲撃バトルロイヤル（2〜8人・CPU補充あり）。8種類のキャラクター、向きと傾きで変わる射角、補給物資つき。ブラウザだけで動く1ファイルのゲームです。

- この端末で対戦：CPU戦・1台を交代で使う対戦（設定不要）
- オンライン対戦：開いている部屋の一覧から選んで別の端末と対戦（Firebaseの設定が必要）

## オンライン対戦の設定（Firebase 無料枠）

1. Firebase コンソールでプロジェクトを作成
2. Authentication → ログイン方法 → **匿名** を有効化
3. Realtime Database を作成（ロックモード）し、ルールに以下を貼り付けて公開

```json
{
  "rules": {
    "fortress": {
      "rooms": {
        "$code": {
          ".read": "auth != null",
          "peers": {
            "$uid": { ".write": "auth != null && auth.uid === $uid" }
          }
        }
      }
    }
  }
}
```

4. プロジェクトの設定 → マイアプリ → ウェブアプリを登録し、`firebaseConfig` の値を `index.html` 冒頭の `FIREBASE_CONFIG` に貼り付け（`databaseURL` も必要）

`apiKey` は公開されても問題ない値です（データの保護はルールで行います）。
