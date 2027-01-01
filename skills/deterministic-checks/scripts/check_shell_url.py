#!/usr/bin/env python3
"""脚本 lint：URL 含 & 必须引号包裹（防被 shell 当后台符），
search 查询里的 < > 必须 URL 编码。
用法: check_shell_url.py <脚本文件>
退出: 0 无问题 / 1 有问题"""
import re, sys
bad = 0
for i, line in enumerate(open(sys.argv[1], encoding="utf-8"), 1):
    if "http" in line and "&" in line and not re.search(r'["\'][^"\']*&', line):
        print(f"FAIL L{i} 未引号 URL 含 &"); bad += 1
    if "/search/" in line and re.search(r"(?<!%)[<>]", line.split("/search/")[1]):
        print(f"FAIL L{i} search 含未编码 < 或 >"); bad += 1
print("OK" if not bad else f"{bad} 处问题")
sys.exit(1 if bad else 0)
