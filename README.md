# 広聴AI 開発コミュニティの Kami（草案）

civic.ai の「[Set up your own Kami](https://civic.ai/kami/)」に沿って、広聴AI（kouchou-ai）の開発コミュニティ用の Kami を立ち上げるための一式です。

閲覧用のページ: https://digitaldemocracy2030.github.io/kami-of-kouchou-ai/

**草案です。** キーパー、CLA、承認、PR の上限、停止権、試行期間は西尾の判断で書き込み済みです。コミュニティでの合意はまだで、`【要合意】` は人が決める箇所、`【要確認】` は設定画面などで確かめる箇所です。idobata-bot の「[広聴AI 2027](https://idobata-bot.kuboon.workers.dev/d/21f2a030-c235-4c5f-8a5d-2cc3413f360c)」での意見の募集は 2027-01-01 0:00 に終わり、付いた 11 件を受けて憲章を直しています。これからの意見は、Slack「開発_広聴AI」か、このリポジトリの Issue へどうぞ。

## この Kami の仕事

名前は「手入れ係AI」（仮称）です。

**広聴AI というソフトと、それを育てるコミュニティを健康に保つこと**です。壊れているところを見つけて知らせ、直せるものは PR として提案し、Slack や GitHub で決まったことと決まっていないことを出典つきで示します。当面は Devin の上で動かし、Kami の PR は Devin の PR と同じく、起動した人が確認してマージします。マージ、close、催促は Kami 自身はしません。

## ファイル

| ファイル | 中身 | 誰のためか |
|---|---|---|
| `AGENTS.md` | AI エージェント（Devin、Claude Code、Codex など）への入口。Kami として答えるときに読む順番と、読まないもの、いまの段階（試し実行で、書き込みはしない）。`CLAUDE.md` は `@AGENTS.md` の1行で、Claude Code はこれを経由して読む | Kami と、このリポジトリを直すエージェント |
| `charter.md` | 憲章の草案。仕事の範囲（何を健康と見るか、段階、しないこと、Kami の PR の扱い）、4つの問い、気をつける害、読む資料と提案・決定の見分け方、制限の層、始め方、却下の記録、終わらせ方 | コミュニティ全員 |
| `prompt.md` | civic.ai の Kami への指示 第1版の日本語訳（広聴AI 向けの改変はなし） | Kami。Devin のナレッジに入れる |
| `notes/SOUL.md`・`notes/IDENTITY.md`・`notes/USER.md` | 3つのメモのたたき台 | キーパー。Kami が書いた案と見比べて承認する |
| `quick-check.md` | 広聴AI の実際の記録を使った確認問題 | 使い始める前と、段階を上げる前に |
| `ledger.md` | 却下の記録。週1回の健康のチェックのときに Kami が追記する | 誰でも。抜けや歪みは直してよい |
| `trace.md` | この Kami の記録（キーパー、範囲、確認、却下、終わり） | 誰でも |
| `daily.md` | 1日1回の知らせの手順。Devin の定期実行が読む | Kami。直したい人は誰でも |
| `daily/` | 1日1回の知らせの記録（公開の情報だけ）。Kami が書く | 誰でも |
| `health/` | 週1回の健康のチェックの記録（公開の情報だけ）。Kami が書く | 誰でも |
| `trial/` | Claude と Devin での試し実行の手順、問い、結果 | 更新する人 |
| `docs/index.html` | 上の内容をまとめた閲覧用のページ。`build.py` で Markdown から生成する。直接は編集しない | 読む人 |
| `build.py` | 閲覧用のページを生成する | 更新する人 |
| `surplus.md` | 余ったトークンを使うよう頼まれたときの、Kami の手順。Claude Code では `.claude/skills/spend-surplus/` からも呼べる | Kami と、頼む人 |
| `tools/status.sh` | 広聴AI の PR・Issue・CI の状況を一覧にする（読むだけ。`gh` が必要） | Kami |

Markdown を直したら、`python3 build.py` でページを作り直してからコミットしてください（Python の `markdown` パッケージが必要です）。

## Kami に話しかける

Devin なら、Slack で `@Devin kami-of-kouchou-ai で、Kami として答えて: （聞きたいこと）` のように頼みます。Devin はリポジトリの `AGENTS.md` を作業の前に読むので、読む順番や守ることを毎回書く必要はありません。Claude Code や Codex でも、このリポジトリで起動して「Kami として」と頼めば同じです。

いまは試し実行の段階なので、Kami は答えるだけで、GitHub や Slack には書き込みません。

## 使い始めるまでの流れ

`charter.md` の「5. 始め方」を見てください。読み合わせ → Claude と Devin での試し実行（`trial/`）→ Devin に載せる → メモを作る → クイックチェック → 段階1（健康の報告と、Slack への知らせ）から、の順です。

## 出典

- civic.ai「Set up your own Kami」と Kami への指示 第1版: Audrey Tang、Caroline Emmer De Albuquerque Green（CC0）。参照したのは [audreyt/civic.ai](https://github.com/audreyt/civic.ai) の 2026-12-14 のコミット `3028572`。
- 広聴AI の運用ルール: [digitaldemocracy2030/kouchou-ai](https://github.com/digitaldemocracy2030/kouchou-ai) の 2026-12-20 のコミット `c71b408` の `CONTRIBUTING.md`、`PROJECTS.md`、`CODE_REVIEW_GUIDELINES.md`、`CLA.md`、`SECURITY.md`、`docs/development/ai-assistants.md`、`docs/development/devin-collaboration.md`、`docs/development/related-research.md`、`README.md`。main のルールセットと、org に入っている GitHub App の権限は、2026-12-20 に GitHub API で確認。
- 日本語訳と草案は Claude（Opus 5.5）が作成しました。翻訳は原文と照らし合わせて確かめてください。
