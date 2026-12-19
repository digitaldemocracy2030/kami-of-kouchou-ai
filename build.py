"""閲覧用のページ docs/index.html を、Markdown のファイルから生成する。

使い方: python3 build.py   （Python の markdown パッケージが必要）
冒頭の部分は page/hero.html、見た目は page/style.css を直す。
"""
import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).parent


def md(text, shift=1):
    """Markdown を HTML にする。見出しを shift 段下げ、表と【要合意】を整える。"""
    text = re.sub(r"^  - ", "    - ", text, flags=re.M)  # 2字下げの入れ子を markdown が読めるように
    out = markdown.markdown(text, extensions=["tables"])
    if shift:
        out = re.sub(r"<(/?)h([1-5])", lambda m: f"<{m[1]}h{min(int(m[2]) + shift, 6)}", out)
    out = re.sub(r"<code>【(.+?)】</code>", r'<span class="todo">\1</span>', out)
    out = re.sub(r"【(要合意|要確認|未定)】", r'<span class="todo">\1</span>', out)

    def table(m):
        cols = m[0].split("</tr>")[0].count("<th")
        cls = ' class="stack"' if cols > 2 else ""
        return f'<div class="tw"><table{cls}>{m[1]}</table></div>'

    return re.sub(r"<table>(.*?)</table>", table, out, flags=re.S)


def strip_title(text):
    """先頭の # 見出しを取り除き、(見出し, 残り) を返す。"""
    first, _, rest = text.partition("\n")
    return first.lstrip("# ").strip(), rest


sections = []  # (id, nav label, h2, body html)


def add(id_, label, title, body):
    sections.append((id_, label, title, body))


# 憲章: 冒頭の状態の行は hero で扱い、## ごとに節にする
charter = (ROOT / "charter.md").read_text()
_, rest = strip_title(charter)
preamble, *parts = re.split(r"\n## ", rest)
add("about", "この憲章", "この憲章について", md(preamble.replace("\n---\n", "\n")))
labels = ["仕事", "4つの問い", "資料", "制限", "始め方", "却下の記録", "終わらせ方"]
for i, part in enumerate(parts):
    head, _, body = part.partition("\n")
    title = re.sub(r"^\d+\.\s*", "", head.strip())
    add(f"c{i + 1}", labels[i] if i < len(labels) else title, head.strip(), md(body.replace("\n---\n", "\n"), shift=0))

# 3つのメモ
memos = []
for name in ["SOUL", "IDENTITY", "USER"]:
    t, body = strip_title((ROOT / "notes" / f"{name}.md").read_text())
    memos.append(f'<div class="memo"><h3>{html.escape(name)}.md</h3>{md(body, shift=2)}</div>')
add("notes", "3つのメモ", "3つのメモのたたき台（キーパーの承認前）",
    '<p class="text">Kami が自分で書いた案と見比べて、キーパーが直して承認します。</p><div class="three">' + "".join(memos) + "</div>")

for fname, id_, label in [("quick-check.md", "check", "クイックチェック"),
                          ("ledger.md", "ledger", "却下の記録の表"),
                          ("trace.md", "trace", "トレース")]:
    t, body = strip_title((ROOT / fname).read_text())
    add(id_, label, t, md(body))

# 指示（コピーできるように）
prompt = (ROOT / "prompt.md").read_text()
t, body = strip_title(prompt)
intro, _, ptext = body.partition("\n---\n")
add("prompt", "指示", t,
    md(intro) + '<div class="prompt"><div class="bar"><button id="cp" type="button">指示をコピー</button>'
    '<span id="cpst" aria-live="polite"></span></div><div id="ptext">' + md(ptext) + "</div></div>")

nav = "".join(f'<a href="#{i}">{html.escape(l)}</a>' for i, l, _, _ in sections)
body = []
for n, (i, _, title, content) in enumerate(sections):
    alt = " alt" if n % 2 else ""
    body.append(f'<section class="band{alt}" id="{i}"><div class="in md"><h2>{html.escape(title)}</h2>{content}</div></section>')

page = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>広聴AI Kami 憲章草案</title>
<meta name="description" content="広聴AI（kouchou-ai）のソフトと開発コミュニティを健康に保つ Kami の憲章草案。仕事の範囲、PR の扱い、4つの問い、気をつける害、制限の層、3つのメモ、クイックチェック、却下の記録、指示の日本語訳。">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=BIZ+UDPGothic:wght@400;700&family=Zen+Kaku+Gothic+New:wght@500;700;900&display=swap" rel="stylesheet">
<style>
{(ROOT / "page" / "style.css").read_text()}</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head>
<body>
<!-- このファイルは build.py が生成します。直接は編集しないでください。 -->
{(ROOT / "page" / "hero.html").read_text()}
<nav class="scroll" aria-label="この文書の節">{nav}</nav>
{chr(10).join(body)}
<footer class="band deep"><div class="in">
<p>Markdown 版と議論の場: <a style="color:#fff" href="https://github.com/digitaldemocracy2030/kami-of-kouchou-ai">digitaldemocracy2030/kami-of-kouchou-ai</a>。出典は README を参照。日本語訳と草案は Claude（Opus 5.5）が作成しました。</p>
</div></footer>
<script>
{{
const b=document.getElementById('cp'),s=document.getElementById('cpst'),t=document.getElementById('ptext');
b.addEventListener('click',async()=>{{
try{{await navigator.clipboard.writeText(t.innerText.trim());s.textContent='コピーしました';}}
catch(e){{const r=document.createRange();r.selectNodeContents(t);const sel=getSelection();sel.removeAllRanges();sel.addRange(r);s.textContent='コピーできませんでした。選択した本文を手でコピーしてください';}}
}});
}}
</script>
</body>
</html>
"""
(ROOT / "docs" / "index.html").write_text(page)
print(f"wrote docs/index.html ({len(page)} bytes, {len(sections)} sections)")
