#!/usr/bin/env python3
"""記事の公開日（Article の datePublished）を git の履歴から作る → tools/published.json

  python3 tools/published.py

原稿（content/<学科>/<分野>/<slug>.md）が最初にコミットされた日を、その頁の公開日にする。
前付けの updated より後の日付になったときは updated に合わせる（公開日が更新日より後にならないように）。
build.py はこの表に無い頁（新しい記事・データだけの頁）では updated を公開日に使うので、記事を足すたびに実行しなくてよい。
"""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
out = {}
log = subprocess.run(["git", "log", "--diff-filter=A", "--name-only", "--format=@%ad", "--date=short", "--", "content"],
                     cwd=ROOT, capture_output=True, text=True, check=True).stdout
first, day = {}, ""
for line in log.splitlines():
    if line.startswith("@"):
        day = line[1:]
    elif line.strip():
        first[line.strip()] = day  # 履歴は新しい順なので、最後に残るのが最初のコミット
for p in sorted((ROOT / "content").glob("*/*/*.md")):
    rel = p.relative_to(ROOT).as_posix()
    if rel not in first:
        continue
    raw = p.read_text(encoding="utf-8")
    m = re.search(r"^slug:\s*[\"']?([a-z0-9-]+)", raw, re.M)
    u = re.search(r"^updated:\s*[\"']?(\d{4}-\d{2}-\d{2})", raw, re.M)
    fac, sec = p.parts[-3], p.parts[-2]
    path = "/music/glossary/" if sec == "glossary" else f"/{fac}/{sec}/{m.group(1) if m else p.stem}/"
    d = first[rel]
    if u and u.group(1) < d:
        d = u.group(1)
    out[path] = d
(ROOT / "tools" / "published.json").write_text(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")
print(len(out), "頁")
