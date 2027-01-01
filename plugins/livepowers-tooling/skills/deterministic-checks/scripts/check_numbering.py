#!/usr/bin/env python3
"""状态汇报编号序列连续性核对，防漏报。
用法: check_numbering.py <起> <止> <已报编号...>   # 如 120 128 120 121 123
      check_numbering.py --file <文件> <起> <止>   # 从文本提取 #n 核对
退出: 0 无缺号 / 1 有缺号并列出"""
import re, sys
if sys.argv[1] == "--file":
    text = open(sys.argv[2], encoding="utf-8").read()
    lo, hi = int(sys.argv[3]), int(sys.argv[4])
    got = {int(x) for x in re.findall(r"#(\d+)", text)}
else:
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    got = {int(x.lstrip("#")) for x in sys.argv[3:]}
missing = [n for n in range(lo, hi + 1) if n not in got]
print(f"区间 {lo}-{hi} 共 {hi-lo+1} 号，已报 "
      f"{len([n for n in got if lo <= n <= hi])}，缺 {missing if missing else '无'}")
sys.exit(1 if missing else 0)
