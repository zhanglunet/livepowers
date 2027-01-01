#!/usr/bin/env python3
"""合 PR 前必读 base.ref：合并是合进 base 分支，不是默认进 main。
用法: check_pr_base.py <owner/repo> <PR号> [期望base=main]
退出: 0 base 符合期望 / 1 不符合 / 2 取不到"""
import sys
from _gh import gh_get
repo, n = sys.argv[1], sys.argv[2]
want = sys.argv[3] if len(sys.argv) > 3 else "main"
pr = gh_get(f"/repos/{repo}/pulls/{n}")
base = pr["base"]["ref"]
print(f"base={base} head={pr['head']['ref']} state={pr['state']}")
print("OK" if base == want else f"FAIL base 不是 {want}，合了不进 {want}")
sys.exit(0 if base == want else 1)
