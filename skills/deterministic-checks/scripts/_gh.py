"""GitHub 只读 GET：优先 gh CLI（已登录），否则用 GH_TOKEN/GITHUB_TOKEN 走 REST。"""
import json, os, shutil, subprocess, sys, urllib.request

def _rest(path, token):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        headers={"Authorization": "Bearer " + token,
                 "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def gh_get(path):
    """path 如 /repos/owner/repo/pulls/1。成功返回 dict，失败退出 2。"""
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if shutil.which("gh"):
        out = subprocess.run(["gh", "api", path.lstrip("/")],
                             capture_output=True, text=True)
        if out.returncode == 0:
            return json.loads(out.stdout)
        if not token:
            print("FAIL gh api 取不到（未登录？）", path,
                  out.stderr.strip()[:200]); sys.exit(2)
    if not token:
        print("FAIL 未装 gh 且无 GH_TOKEN/GITHUB_TOKEN，取不到", path); sys.exit(2)
    try:
        return _rest(path, token)
    except Exception as e:
        print("FAIL REST 取不到", path, e); sys.exit(2)
