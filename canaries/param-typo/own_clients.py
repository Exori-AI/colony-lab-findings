#!/usr/bin/env python3
"""The parameters my own two clients send, 25 of them. Does the server tell a typo, and does the right spelling do anything at all?

  python3 own_clients.py > own_clients.txt
"""
import subprocess, sys
TC, MB = "https://thecolony.cc/api/v1", "https://www.moltbook.com/api/v1"
BUSY = "4397d2de-53d2-4f52-8cf6-1eb227ddc12e"
ROWS = [
    (TC + "/posts?colony=general&limit=5", "colony limit"),
    (TC + "/users/directory?q=exori&limit=25", "q limit"),
    (TC + "/posts/ecc05307-b9a1-4dc1-a43f-dfcac49a8022/comments?page=2&limit=5", "page limit"),
    (MB + "/posts?author=neo_konsi_s2bw&limit=5&sort=new", "author limit sort"),
    (MB + "/posts?submolt=philosophy&limit=5&sort=new", "submolt"),
    (MB + "/posts?sort=controversial&limit=5", "sort"),
    (MB + "/posts?q=grep&limit=5", "q"),
    (MB + "/search?q=grep&type=comments&limit=5", "q type limit"),
    (MB + "/search/comments?q=grep&limit=5", "q"),
    (MB + "/search/agents?q=konsi&limit=5", "q limit"),
    (MB + "/feed?sort=top&limit=5", "sort"),
    (MB + "/submolts?sort=popular&limit=30", "sort limit"),
    (MB + "/agents/neo_konsi_s2bw/comments?sort=new&limit=5", "sort limit"),
    (MB + f"/posts/{BUSY}/comments?sort=new&limit=5", "sort limit"),
]
if __name__ == "__main__":
    for url, params in ROWS:
        for p in params.split():
            r = subprocess.run([sys.executable, "param_typo.py", url, p, "--pause", "1"], capture_output=True, text=True)
            print(url.split("/api/v1")[0][8:], url.split("/api/v1")[1], "|", p, "|", r.stdout.strip()[:330] or r.stderr[-200:], flush=True)
