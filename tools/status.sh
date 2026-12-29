#!/usr/bin/env bash
# 広聴AI の GitHub の状況を一覧にする。読むだけで、何も変えない。
# 必要なもの: GitHub CLI（gh）とログイン
R=digitaldemocracy2030/kouchou-ai
command -v gh >/dev/null || { echo "gh がありません: https://cli.github.com/" >&2; exit 1; }
sha=$(gh api "repos/$R/commits/main" --jq '.sha[:7]') || { echo "GitHub から読めません。gh auth status を確かめてください" >&2; exit 1; }
echo "# 広聴AI の状況 $(date '+%Y-%m-%d %H:%M %Z') main $sha"
echo; echo "## open の PR"
gh pr list -R "$R" -L 50 --json number,title,isDraft,updatedAt --jq '.[]|"#\(.number) \(.updatedAt[:10]) \(if .isDraft then "[draft] " else "" end)\(.title)"'
echo; echo "## 最近動いた open の Issue"
gh issue list -R "$R" -L 25 --search 'sort:updated-desc' --json number,title,updatedAt,assignees --jq '.[]|"#\(.number) \(.updatedAt[:10]) \(if (.assignees|length)>0 then "[担当あり] " else "" end)\(.title)"'
echo; echo "## main の CI（直近 10 件）"
gh run list -R "$R" -b main -L 10 --json conclusion,status,workflowName,createdAt --jq '.[]|"\(.createdAt[:16]) \(if .conclusion=="" then .status else .conclusion end) \(.workflowName)"'
