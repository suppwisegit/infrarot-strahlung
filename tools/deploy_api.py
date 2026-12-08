"""GitHub-Api-Aufrufe für das Deploy der Folien-App.

Aufruf (im Projektordner):  python3 tools/deploy_api.py create|pages|status
Das Token kommt zur Laufzeit aus dem Git-Credential-Store und wird nie ausgegeben.
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

REPO = "suppwisegit/infrarot-strahlung"


def token():
    p = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    return dict(l.split("=", 1) for l in p.stdout.splitlines() if "=" in l).get("password", "")


def call(method, path, data=None):
    req = urllib.request.Request(
        "https://api.github.com" + path, method=method,
        data=json.dumps(data).encode() if data is not None else None,
        headers={"Authorization": "Bearer " + token(), "User-Agent": "infrarot-schulapp",
                 "Accept": "application/vnd.github+json", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")


cmd = sys.argv[1]
if cmd == "create":
    s, d = call("GET", "/repos/" + REPO)
    if s == 404:
        s, d = call("POST", "/user/repos", {"name": "infrarot-strahlung",
                                            "description": "Interaktive Folien zur Infrarotstrahlung (Physik)",
                                            "private": False, "has_issues": False, "has_wiki": False,
                                            "has_projects": False})
        print("create:", s, d.get("full_name") or d.get("message"))
    else:
        print("repo existiert bereits:", s, d.get("full_name"))
elif cmd == "pages":
    s, d = call("GET", "/repos/" + REPO + "/pages")
    if s == 404:
        s, d = call("POST", "/repos/" + REPO + "/pages", {"source": {"branch": "main", "path": "/"}})
        print("pages create:", s, d.get("html_url") or d.get("message"))
    else:
        print("pages:", s, d.get("html_url"), d.get("status") or d.get("message"))
elif cmd == "status":
    s, d = call("GET", "/repos/" + REPO + "/pages")
    print("pages:", s, {k: d.get(k) for k in ("status", "html_url", "build_type", "message")})
    s, d = call("GET", "/repos/" + REPO + "/pages/builds/latest")
    print("build:", s, {k: d.get(k) for k in ("status", "commit", "error", "created_at")})
    s, d = call("GET", "/repos/" + REPO)
    print("repo:", s, {k: d.get(k) for k in ("private", "default_branch", "message")})
