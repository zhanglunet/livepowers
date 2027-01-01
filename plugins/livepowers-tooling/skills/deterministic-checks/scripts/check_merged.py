#!/usr/bin/env python3
"""判 merged 只认 PR 详情的 merged 字段，不用列表接口的近似字段。
用法: check_merged.py <owner/repo> <PR号>
退出: 0 已合并 / 1 未合并 / 2 取不到"""
import sys
from _gh import gh_get
pr = gh_get(f"/repos/{sys.argv[1]}/pulls/{sys.argv[2]}")
print(f"merged={pr.get('merged')} merged_at={pr.get('merged_at')} "
      f"state={pr.get('state')} base={pr['base']['ref']}")
sys.exit(0 if pr.get("merged") else 1)
