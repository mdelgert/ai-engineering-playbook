"""Smoke test a running deployment. Usage: smoke.py URL EXPECTED_VERSION [--write]

Read-only by default. --write creates one synthetic issue, checks it, deletes it.
"""
import re
import sys
import uuid
from urllib.parse import urlencode
from urllib.request import urlopen

base, expected = sys.argv[1].rstrip("/"), sys.argv[2]


def get(path, data=None):
    with urlopen(base + path, urlencode(data).encode() if data is not None else None, timeout=5) as res:
        return res.read().decode()


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        sys.exit(1)


check("health reports expected version", get("/healthz").strip() == f"ok {expected}")
check("main page renders", "New issue" in get("/"))
if "--write" in sys.argv:
    marker = "smoke-" + uuid.uuid4().hex[:8]
    get("/issues", {"title": marker, "status": "open"})
    found = re.search(rf"#(\d+) \[open\] {marker}", get("/"))
    check("synthetic issue created and readable", bool(found))
    get(f"/issues/{found.group(1)}/delete", {})
    check("synthetic issue removed", marker not in get("/"))
