#!/usr/bin/env python3
"""推送后立即回读 PR head，验证新 sha 已上位，再谈轮询 CI。
用法: check_head_after_push.py <owner/repo> <PR号> <期望sha前缀或40位>
退出: 0 head 匹配 / 1 不匹配（推送没生效）/ 2 取不到"""
import sys
from _gh import gh_get
repo, n, want = sys.argv[1], sys.argv[2], sys.argv[3]
head = gh_get(f"/repos/{repo}/pulls/{n}")["head"]["sha"]
ok = head.startswith(want)
print(f"head={head} 期望前缀={want}")
print("OK 新 sha 已上位" if ok else "FAIL head 未更新，推送没生效，勿轮询")
sys.exit(0 if ok else 1)
