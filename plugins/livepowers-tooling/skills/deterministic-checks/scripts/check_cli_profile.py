#!/usr/bin/env python3
"""多租户/多账号 CLI 命令必须显式带 --profile，防切错环境且不扰动 active。
用法: check_cli_profile.py <脚本> [--command <命令名，默认 lark-cli>]
豁免: 行尾注释 # no-profile-ok，或 --help / auth status / config init。
退出: 0 无问题 / 1 有未带 --profile 的命令"""
import sys
cmd = "lark-cli"
args = sys.argv[1:]
if "--command" in args:
    i = args.index("--command"); cmd = args[i + 1]; del args[i:i + 2]
bad = 0
for i, line in enumerate(open(args[0], encoding="utf-8"), 1):
    s = line.strip()
    if cmd not in s or s.startswith("#") or "# no-profile-ok" in s:
        continue
    if any(x in s for x in ("--help", "auth status", "config init")):
        continue
    if "--profile" not in s:
        print(f"FAIL L{i} {cmd} 未带 --profile: {s[:90]}"); bad += 1
print("OK" if not bad else f"{bad} 处问题")
sys.exit(1 if bad else 0)
