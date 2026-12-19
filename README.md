# 広聴AI 開発コミュニティの Kami（草案）

civic.ai の「[Set up your own Kami](https://civic.ai/kami/)」に沿って、広聴AI（kouchou-ai）の開発コミュニティ用の Kami を立ち上げるための一式です。

閲覧用のページ: https://digitaldemocracy2030.github.io/kami-of-kouchou-ai/ （`docs/index.html`）

**すべて草案です。** 憲章は、コミュニティで読み合わせて合意するまで効力を持ちません。`【要合意】` は人が決める箇所、`【要確認】` はキーパーが設定画面などで確かめる箇所です。

## この Kami の仕事

**開発の記録係**です。「何が決まったか」「今どうなっているか」「どこから始めればよいか」に、Issue、PR、docs、定例メモを出典として示しながら答えます。コードを書く、レビューする、投稿する、通知する、といったことはしません。

## ファイル

| ファイル | 中身 | 誰のためか |
|---|---|---|
| `charter.md` | 憲章の草案。4つの問い、仕事の範囲、気をつける害、制限の3つの層、始め方、終わらせ方 | コミュニティ全員。読み合わせて合意する |
| `prompt.md` | civic.ai の Kami への指示 第1版の日本語訳（広聴AI 向けの改変はなし） | Kami。指示欄に貼る |
| `notes/SOUL.md`・`notes/IDENTITY.md`・`notes/USER.md` | 3つのメモのたたき台 | キーパー。Kami が書いた案と見比べて承認する |
| `quick-check.md` | 広聴AI の実際の記録を使った確認問題（でっち上げ、出典、提案と決定の区別、境界など） | 定例で何人かと一緒に |
| `ledger.md` | 却下の記録のひな形と、架空の書き方の例 | キーパー |
| `trace.md` | この Kami の記録（キーパー、範囲、確認、却下、終わり） | グループの誰でも |
| `docs/index.html` | 上の内容を一つにまとめた閲覧用のページ。Markdown を直したら、こちらも合わせて直す | 読み合わせの参加者 |

## 使い始めるまでの流れ

1. **読み合わせる**: 定例か Slack「開発_広聴AI」で `charter.md` を読み、`【要合意】` を埋めます。キーパー2名以上、後任、その場にいない人の代わりに発言する人、見直し日を決めます。決まらなければ、そこで止めます。AI を使わないという結論も正当です。
2. **入れ物を作る**: いま使っている AI アシスタントで、この Kami 専用の非公開プロジェクトを作ります。コネクタとウェブ検索を切り、共有はキーパーだけにします。ホスティングの条件（学習に使われるか、保持期間、書き出せるか）を確かめます。
3. **指示を渡す**: `prompt.md` の本文と、合意した `charter.md` を指示欄に貼ります。正本の docs は、取得日を付けてアップロードします。
4. **メモを作る**: Kami に3つのメモを下書きさせ、`notes/` のたたき台と見比べて直し、キーパーが承認します。承認した版をキーパーが手元に保管し、プロジェクトにも入れます。
5. **確かめる**: `quick-check.md` を何人かで行い、結果を `trace.md` に書きます。不合格があれば、直してから使います。
6. **使い始める**: 定例の後に「何が決まった？」と聞き、下書きをみんなで直します。却下はすべて `ledger.md` に書きます。

## 出典

- civic.ai「Set up your own Kami」と Kami への指示 第1版: Audrey Tang、Caroline Emmer De Albuquerque Green（CC0）。参照したのは [audreyt/civic.ai](https://github.com/audreyt/civic.ai) の 2026-12-14 のコミット `3028572`。
- 広聴AI の運用ルール: [digitaldemocracy2030/kouchou-ai](https://github.com/digitaldemocracy2030/kouchou-ai) の 2026-12-19 のコミット `24d1d61` の `CONTRIBUTING.md`、`PROJECTS.md`、`SECURITY.md`、`docs/development/ai-assistants.md`、`docs/development/devin-collaboration.md`、`docs/development/related-research.md`、`README.md`。
- 日本語訳と草案は Claude（Opus 5.5）が作成しました。翻訳は原文と照らし合わせて確かめてください。
