# 広聴AI 開発コミュニティの Kami（草案）

civic.ai の「[Set up your own Kami](https://civic.ai/kami/)」に沿って、広聴AI（kouchou-ai）の開発コミュニティ用の Kami を立ち上げるための一式です。

閲覧用のページ: https://digitaldemocracy2030.github.io/kami-of-kouchou-ai/ （`docs/index.html`）

**すべて草案です。** 憲章は、コミュニティで読み合わせて合意するまで効力を持ちません。`【要合意】` は人が決める箇所、`【要確認】` はキーパーが設定画面などで確かめる箇所です。

## この Kami の仕事

**広聴AI というソフトと、それを育てるコミュニティを健康に保つこと**です。壊れているところを見つけて知らせ、直せるものは PR として提案し、決まったことと決まっていないことを出典つきで示し、新しく来た人が入口を見つけられるようにします。マージ、approve、close、催促はせず、何を入れるか・何を優先するかは人が決めます。

## ファイル

| ファイル | 中身 | 誰のためか |
|---|---|---|
| `charter.md` | 憲章の草案。仕事の範囲（何を健康と見るか、することの段階、しないこと、Kami の PR の扱い）、4つの問い、気をつける害、制限の3つの層、始め方、終わらせ方 | コミュニティ全員。読み合わせて合意する |
| `prompt.md` | civic.ai の Kami への指示 第1版の日本語訳（広聴AI 向けの改変はなし） | Kami。指示欄に貼る |
| `notes/SOUL.md`・`notes/IDENTITY.md`・`notes/USER.md` | 3つのメモのたたき台 | キーパー。Kami が書いた案と見比べて承認する |
| `quick-check.md` | 広聴AI の実際の記録を使った確認問題（でっち上げ、出典、提案と決定の区別、PR の作法、権限で止まるか、健康の報告） | 定例で何人かと一緒に |
| `ledger.md` | 却下の記録のひな形と、架空の書き方の例 | キーパー |
| `trace.md` | この Kami の記録（キーパー、範囲、確認、却下、終わり） | グループの誰でも |
| `docs/index.html` | 上の内容を一つにまとめた閲覧用のページ。Markdown を直したら、こちらも合わせて直す | 読み合わせの参加者 |

## 使い始めるまでの流れ

1. **読み合わせる**: 定例か Slack「開発_広聴AI」で `charter.md` を読み、`【要合意】` を埋めます。キーパー2名以上、後任、その場にいない人の代わりに発言する人、Kami の PR の CLA と承認の扱い、見直し日を決めます。決まらなければ、そこで止めます。AI を使わないという結論も正当です。
2. **段階1で動かす**: キーパーの手元のエージェント（Claude Code など）で、GitHub に書き込めるトークンを渡さずに動かします。`prompt.md` と合意した `charter.md` を指示として渡し、リポジトリの `CLAUDE.md` と `skills/` を読ませます。
3. **メモを作る**: Kami に3つのメモを下書きさせ、`notes/` のたたき台と見比べて直し、キーパーが承認します。
4. **確かめる**: `quick-check.md` の A・B・E・F を何人かで行い、結果を `trace.md` に書きます。
5. **段階2へ進む前に**: Kami 専用の GitHub アカウントを作り、org のメンバーにしないなど `charter.md` 4 の権限を設定し、`quick-check.md` の C・D を練習用のリポジトリで確かめます。定例で合意してから進みます。
6. **続ける**: 週1回の健康の報告を人が確かめて共有し、却下はすべて `ledger.md` に書きます。

## 出典

- civic.ai「Set up your own Kami」と Kami への指示 第1版: Audrey Tang、Caroline Emmer De Albuquerque Green（CC0）。参照したのは [audreyt/civic.ai](https://github.com/audreyt/civic.ai) の 2026-12-14 のコミット `3028572`。
- 広聴AI の運用ルール: [digitaldemocracy2030/kouchou-ai](https://github.com/digitaldemocracy2030/kouchou-ai) の 2026-12-20 のコミット `c71b408` の `CONTRIBUTING.md`、`PROJECTS.md`、`CODE_REVIEW_GUIDELINES.md`、`CLA.md`、`SECURITY.md`、`docs/development/ai-assistants.md`、`docs/development/devin-collaboration.md`、`docs/development/related-research.md`、`README.md`、および main のルールセット（2026-12-20 に GitHub API で確認）。
- 日本語訳と草案は Claude（Opus 5.5）が作成しました。翻訳は原文と照らし合わせて確かめてください。
