#!/usr/bin/env python3
"""派活前按 issue 号查关联 PR（open + 已合并都查），防重复实现。
用法: check_dup_pr.py <owner/repo> <issue号>
退出: 0 无 open 关联 PR / 1 有 open 关联 PR / 2 取不到"""
import sys, urllib.parse
from _gh import gh_get
repo, n = sys.argv[1], sys.argv[2]
q = urllib.parse.quote(f"repo:{repo} is:pr {n} in:title,body")
items = gh_get(f"/search/issues?q={q}&per_page=20").get("items", [])
hits = [i for i in items if f"#{n}" in (i["title"] + " " + (i.get("body") or ""))]
for i in hits:
    print(i["state"], f"#{i['number']}", i["title"][:70], i["html_url"])
print(f"共 {len(hits)} 个关联 PR（open+closed）")
sys.exit(1 if any(i["state"] == "open" for i in hits) else 0)
