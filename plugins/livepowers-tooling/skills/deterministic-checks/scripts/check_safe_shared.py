#!/usr/bin/env python3
"""共享长文件编辑防误删邻行。
用法: check_safe_shared.py diff <before> <after> [--allow-remove 子串...]
        列出被删行，有未批准删除退出 1
      check_safe_shared.py anchor <文件> <old_text>
        old_text 须是完整行（非截断前缀），否则退出 1"""
import sys
from collections import Counter
mode = sys.argv[1]
if mode == "anchor":
    lines = open(sys.argv[2], encoding="utf-8").read().splitlines()
    anchor = sys.argv[3]
    if anchor in lines:
        print("OK 锚点是完整行"); sys.exit(0)
    pref = [l for l in lines if l.startswith(anchor)]
    print("FAIL 锚点不是完整行" +
          (f"，是 {len(pref)} 行的截断前缀" if pref else "，文件中不存在"))
    sys.exit(1)
before = open(sys.argv[2], encoding="utf-8").read().splitlines()
after = open(sys.argv[3], encoding="utf-8").read().splitlines()
allow = sys.argv[5:] if len(sys.argv) > 4 and sys.argv[4] == "--allow-remove" else []
removed = list((Counter(before) - Counter(after)).elements())
bad = [l for l in removed if not any(a in l for a in allow)]
for l in removed:
    print(("批准删除 " if l not in bad else "FAIL 未批准删除 ") + l[:100])
print(f"删除 {len(removed)} 行，未批准 {len(bad)} 行")
sys.exit(1 if bad else 0)
