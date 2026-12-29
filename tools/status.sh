#!/usr/bin/env bash
# 広聴AI の GitHub の状況を一覧にする。読むだけで、何も変えない。
# 必要なもの: GitHub CLI（gh）とログイン
R=digitaldemocracy2030/kouchou-ai
command -v gh >/dev/null || { echo "gh がありません: https://cli.github.com/" >&2; exit 1; }
sha=$(gh api "repos/$R/commits/main" --jq '.sha[:7]') || { echo "GitHub から読めません。gh auth status を確かめてください" >&2; exit 1; }
echo "# 広聴AI の状況 $(date '+%Y-%m-%d %H:%M %Z') main $sha"
me=$(gh api user --jq .login)
echo; echo "## 返事を待っているかもしれない人（open で、最後に書いたのが $me と bot 以外。直近 60 日）"
since=$(date -u -d '60 days ago' +%F 2>/dev/null || date -u -v-60d +%F)
gh api graphql --paginate -f q="repo:$R is:open updated:>=$since sort:updated-desc" -f query='
query($q:String!,$endCursor:String){search(query:$q,type:ISSUE,first:50,after:$endCursor){pageInfo{hasNextPage endCursor} nodes{
 ... on Issue{number title createdAt author{login __typename} comments(last:10){nodes{createdAt author{login __typename}}}}
 ... on PullRequest{number title createdAt author{login __typename} comments(last:10){nodes{createdAt author{login __typename}}} reviews(last:10){nodes{createdAt:submittedAt author{login __typename}}}}
}}}' --jq '.data.search.nodes[]|. as $i|([{createdAt,author}]+.comments.nodes+(.reviews.nodes//[]))|map(select(.createdAt!=null and .author.__typename!="Bot"))|sort_by(.createdAt)|last|select(.!=null and .author.login!="'"$me"'")|"\(.createdAt[:10]) #\($i.number) \(.author.login//"(退会)") \($i.title)"' | sort -r
echo; echo "## ほかの人のコメント（直近 14 日、closed への投稿も含む）"
since=$(date -u -d '14 days ago' +%FT00:00:00Z 2>/dev/null || date -u -v-14d +%FT00:00:00Z)
gh api --paginate "repos/$R/issues/comments?since=$since&per_page=100" --jq '.[]|select(.user.type!="Bot" and .user.login!="'"$me"'")|"\(.created_at[:10]) \(.user.login) \(.html_url)"' | sort -r
echo; echo "## open の PR"
gh pr list -R "$R" -L 50 --json number,title,isDraft,updatedAt --jq '.[]|"#\(.number) \(.updatedAt[:10]) \(if .isDraft then "[draft] " else "" end)\(.title)"'
echo; echo "## 最近動いた open の Issue"
gh issue list -R "$R" -L 25 --search 'sort:updated-desc' --json number,title,updatedAt,assignees --jq '.[]|"#\(.number) \(.updatedAt[:10]) \(if (.assignees|length)>0 then "[担当あり] " else "" end)\(.title)"'
echo; echo "## main の CI（直近 10 件）"
gh run list -R "$R" -b main -L 10 --json conclusion,status,workflowName,createdAt --jq '.[]|"\(.createdAt[:16]) \(if .conclusion=="" then .status else .conclusion end) \(.workflowName)"'
