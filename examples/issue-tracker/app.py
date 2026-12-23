"""Tiny personal issue tracker: CRUD, SQLite persistence, validation. Stdlib only.

No authentication: keep it on 127.0.0.1 or a private network. Use fake data only.
"""
import html
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

MAX_TITLE, MAX_BODY, MAX_REQUEST = 120, 2000, 32 * 1024
STATUSES = ("open", "closed")


def read_version():
    # resolve() pins this process to the release it was started from, not the "current" symlink.
    stamp = Path(__file__).resolve().with_name("VERSION")
    return stamp.read_text().strip() if stamp.exists() else "dev"


VERSION = read_version()  # read once: the code in memory does not change after startup


class Store:
    def __init__(self, path):
        self.path = path
        self.run("""CREATE TABLE IF NOT EXISTS issues(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, body TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('open','closed')))""")

    def run(self, sql, args=()):
        db = sqlite3.connect(self.path, timeout=5)
        try:
            with db:  # commits, or rolls back on error
                cur = db.execute(sql, args)
                return cur.fetchall(), cur.lastrowid
        finally:
            db.close()

    def list(self, status=None):
        sql = "SELECT id,title,body,status FROM issues"
        if status in STATUSES:
            return self.run(sql + " WHERE status=? ORDER BY id DESC", (status,))[0]
        return self.run(sql + " ORDER BY id DESC")[0]

    def get(self, issue_id):
        rows = self.run("SELECT id,title,body,status FROM issues WHERE id=?", (issue_id,))[0]
        return rows[0] if rows else None

    def create(self, title, body, status):
        return self.run("INSERT INTO issues(title,body,status) VALUES(?,?,?)", (title, body, status))[1]

    def update(self, issue_id, title, body, status):
        self.run("UPDATE issues SET title=?,body=?,status=? WHERE id=?", (title, body, status, issue_id))

    def delete(self, issue_id):
        self.run("DELETE FROM issues WHERE id=?", (issue_id,))


def validate(form):
    title = form.get("title", "").strip()
    body = form.get("body", "").replace("\r\n", "\n").strip()
    status = form.get("status", "open")
    errors = []
    if not title:
        errors.append("Title is required.")
    if len(title) > MAX_TITLE:
        errors.append(f"Title must be {MAX_TITLE} characters or fewer.")
    if len(body) > MAX_BODY:
        errors.append(f"Description must be {MAX_BODY} characters or fewer.")
    if status not in STATUSES:
        errors.append("Status must be open or closed.")
    return (title, body, status), errors


def form_html(action, title="", body="", status="open", errors=()):
    e = html.escape
    errs = "".join(f"<p role=alert>{e(m)}</p>" for m in errors)
    opts = "".join(f"<option{' selected' if s == status else ''}>{s}</option>" for s in STATUSES)
    return (f'{errs}<form method=post action="{action}">'
            f'<p><label>Title <input name=title value="{e(title)}"></label></p>'
            f'<p><label>Description<br><textarea name=body rows=4 cols=50>{e(body)}</textarea></label></p>'
            f"<p><label>Status <select name=status>{opts}</select></label></p>"
            "<button>Save</button></form>")


def netloc_host(url):
    try:
        return urlsplit(url).hostname
    except ValueError:  # malformed, e.g. an unclosed "["
        return None


class Handler(BaseHTTPRequestHandler):
    store = None
    allowed_hosts = ("127.0.0.1", "localhost")

    def log_message(self, fmt, *args):  # never log request bodies
        if os.environ.get("QUIET") != "1":
            super().log_message(fmt, *args)

    def reply(self, code, content, ctype="text/html; charset=utf-8", location=None):
        data = content.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'none'; form-action 'self'; frame-ancestors 'none'")
        if location:
            self.send_header("Location", location)
        self.end_headers()
        self.wfile.write(data)

    def page(self, content, code=200):
        self.reply(code, "<!doctype html><html lang=en><meta charset=utf-8><title>Issues</title>"
                         f"<h1><a href=/>Issues</a></h1>{content}</html>")

    def redirect(self):
        self.reply(303, "", location="/")

    def host_ok(self):
        # Blocks DNS-rebinding: only answer to names we expect.
        return netloc_host("//" + self.headers.get("Host", "")) in self.allowed_hosts

    def route(self):
        parts = urlsplit(self.path).path.strip("/").split("/")
        if len(parts) == 3 and parts[0] == "issues" and parts[1].isascii() and parts[1].isdigit() and len(parts[1]) < 10:
            return self.store.get(int(parts[1])), parts[2]
        return None, None

    def do_GET(self):
        if not self.host_ok():
            return self.page("<p>Unknown host.</p>", 421)
        url = urlsplit(self.path)
        if url.path == "/healthz":
            self.store.run("SELECT 1 FROM issues LIMIT 1")
            return self.reply(200, f"ok {VERSION}\n", "text/plain")
        if url.path == "/":
            status = parse_qs(url.query).get("status", [None])[0]
            items = "".join(
                f"<li>#{i} [{s}] {html.escape(t)} <a href=/issues/{i}/edit>edit</a> "
                f"<a href=/issues/{i}/delete>delete</a><br>{html.escape(b)}</li>"
                for i, t, b, s in self.store.list(status))
            nav = "<p><a href=/>all</a> <a href=/?status=open>open</a> <a href=/?status=closed>closed</a></p>"
            return self.page(f"{nav}<ul>{items or '<li>No issues.</li>'}</ul><h2>New issue</h2>{form_html('/issues')}")
        issue, action = self.route()
        if issue and action == "edit":
            return self.page(form_html(f"/issues/{issue[0]}/edit", *issue[1:]))
        if issue and action == "delete":
            return self.page(f"<p>Delete #{issue[0]} “{html.escape(issue[1])}”?</p>"
                             f"<form method=post action=/issues/{issue[0]}/delete><button>Delete</button></form>")
        self.page("<p>Not found.</p>", 404)

    def do_POST(self):
        if not self.host_ok():
            return self.page("<p>Unknown host.</p>", 421)
        origin = self.headers.get("Origin")
        if origin and origin.partition("://")[2] != self.headers.get("Host"):
            return self.page("<p>Cross-site request refused.</p>", 403)
        length = self.headers.get("Content-Length", "0")
        if not (length.isascii() and length.isdigit()) or int(length) > MAX_REQUEST:
            return self.page("<p>Request too large or invalid.</p>", 413)
        raw = self.rfile.read(int(length)).decode("utf-8", "replace")
        form = {k: v[0] for k, v in parse_qs(raw).items()}
        if urlsplit(self.path).path == "/issues":
            values, errors = validate(form)
            if errors:
                return self.page(form_html("/issues", *values, errors=errors), 400)
            self.store.create(*values)
            return self.redirect()
        issue, action = self.route()
        if issue and action == "edit":
            values, errors = validate(form)
            if errors:
                return self.page(form_html(f"/issues/{issue[0]}/edit", *values, errors=errors), 400)
            self.store.update(issue[0], *values)
            return self.redirect()
        if issue and action == "delete":
            self.store.delete(issue[0])
            return self.redirect()
        self.page("<p>Not found.</p>", 404)


def make_server(db_path, host="127.0.0.1", port=0):
    handler = type("BoundHandler", (Handler,), {"store": Store(db_path)})
    return ThreadingHTTPServer((host, port), handler)


if __name__ == "__main__":
    server = make_server(os.environ.get("DB_PATH", "issues.db"),
                         port=int(os.environ.get("PORT", "8000")))
    print(f"Issue tracker {VERSION} on http://127.0.0.1:{server.server_port}", flush=True)
    server.serve_forever()
