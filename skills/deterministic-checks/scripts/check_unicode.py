#!/usr/bin/env python3
"""写文件后按码点复核特殊符号在位（编辑工具可能吞全角/Unicode 符号）。
用法: check_unicode.py <文件> <期望字符串...>
退出: 0 全部在位 / 1 有缺失"""
import sys
raw = open(sys.argv[1], encoding="utf-8").read(); bad = 0
for s in sys.argv[2:]:
    ok = s in raw
    print(("OK  " if ok else "FAIL 缺失"), s, [hex(ord(c)) for c in s]); bad += not ok
sys.exit(1 if bad else 0)
