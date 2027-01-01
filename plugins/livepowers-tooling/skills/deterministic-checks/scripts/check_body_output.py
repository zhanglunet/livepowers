#!/usr/bin/env python3
"""请求体文件与 shell 重定向输出绝不能同名：重定向先截空，API 收到空 body。
用法: check_body_output.py <body文件> <output文件>
      check_body_output.py --script <脚本>  # lint 脚本中同名重定向
退出: 0 不同名 / 1 同名"""
import os, re, sys
if sys.argv[1] == "--script":
    bad = 0
    for i, line in enumerate(open(sys.argv[2], encoding="utf-8"), 1):
        m = re.search(r'(\S+\.json)\b.*?>\s*(\S+)', line)
        if m and os.path.realpath(m.group(1).strip("\'")) == \
                os.path.realpath(m.group(2).strip("\'")):
            print(f"FAIL L{i} body 与 output 同名 {m.group(1)}"); bad += 1
    print("OK" if not bad else f"{bad} 处问题"); sys.exit(1 if bad else 0)
same = os.path.realpath(sys.argv[1]) == os.path.realpath(sys.argv[2])
print("FAIL body 与 output 同名，会截空 body" if same else "OK body != output")
sys.exit(1 if same else 0)
