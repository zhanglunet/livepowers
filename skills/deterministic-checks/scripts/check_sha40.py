#!/usr/bin/env python3
"""Git Data / Contents API 的 sha 必须完整 40 位，短 sha 会被拒。
用法: check_sha40.py <sha...> 或 check_sha40.py --file <文件>（扫文本中 sha=短值）
退出: 0 全部合格 / 1 有短 sha"""
import re, sys
bad = 0
args = sys.argv[1:]
if args[:1] == ["--file"]:
    text = open(args[1], encoding="utf-8").read()
    for m in re.finditer(r'\bsha["\']?\s*[:=]\s*["\']?([0-9a-f]{4,39})\b', text):
        print(f"FAIL 短 sha {m.group(1)}（{len(m.group(1))} 位）"); bad += 1
else:
    for a in args:
        ok = bool(re.fullmatch(r"[0-9a-f]{40}", a))
        print(("OK  " if ok else "FAIL"), a); bad += not ok
sys.exit(1 if bad else 0)
