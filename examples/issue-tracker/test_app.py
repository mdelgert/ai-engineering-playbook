import os
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from urllib.parse import urlencode

import app

os.environ["QUIET"] = "1"


class TrackerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, "t.db")
        self.start()

    def start(self):
        self.server = app.make_server(self.db)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def stop(self):
        self.server.shutdown()
        self.server.server_close()

    def tearDown(self):
        self.stop()
        self.tmp.cleanup()

    def call(self, method, path, form=None, headers=None):
        conn = HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            conn.request(method, path, urlencode(form) if form else None, headers or {})
            res = conn.getresponse()
            return res.status, res.read().decode()
        finally:
            conn.close()

    def add(self, title="Fix the gate", **extra):
        return self.call("POST", "/issues", {"title": title, "body": "", "status": "open", **extra})

    def test_create_read_update_delete(self):
        self.assertEqual(self.add()[0], 303)
        self.assertIn("Fix the gate", self.call("GET", "/")[1])
        status = self.call("POST", "/issues/1/edit", {"title": "Gate fixed", "status": "closed"})[0]
        self.assertEqual(status, 303)
        self.assertIn("[closed] Gate fixed", self.call("GET", "/")[1])
        self.assertIn("Delete #1", self.call("GET", "/issues/1/delete")[1])
        self.assertIn("Gate fixed", self.call("GET", "/")[1], "GET must not delete")
        self.assertEqual(self.call("POST", "/issues/1/delete")[0], 303)
        self.assertIn("No issues.", self.call("GET", "/")[1])

    def test_data_survives_restart(self):
        self.add("Persist me")
        self.stop()
        self.start()
        self.assertIn("Persist me", self.call("GET", "/")[1])

    def test_validation_rejects_and_saves_nothing(self):
        for form in ({"title": "  "}, {"title": "x" * 121}, {"title": "ok", "body": "y" * 2001},
                     {"title": "ok", "status": "done"}):
            with self.subTest(form=str(form)[:40]):
                self.assertEqual(self.call("POST", "/issues", form)[0], 400)
        self.assertIn("No issues.", self.call("GET", "/")[1])

    def test_boundary_lengths_accepted(self):
        self.assertEqual(self.add("x" * 120, body="y" * 2000)[0], 303)

    def test_status_filter(self):
        self.add("still-open")
        self.add("all-done", status="closed")
        page = self.call("GET", "/?status=closed")[1]
        self.assertIn("all-done", page)
        self.assertNotIn("still-open", page)

    def test_html_is_escaped(self):
        self.add("<script>alert(1)</script>")
        page = self.call("GET", "/")[1]
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;", page)

    def test_cross_site_post_and_unknown_host_refused(self):
        form = {"title": "evil"}
        self.assertEqual(self.call("POST", "/issues", form, {"Origin": "http://evil.example"})[0], 403)
        self.assertEqual(self.call("GET", "/", headers={"Host": "evil.example"})[0], 421)
        self.assertIn("No issues.", self.call("GET", "/")[1])

    def test_malformed_headers_get_a_response(self):
        self.assertEqual(self.call("GET", "/", headers={"Host": "[bad"})[0], 421)
        self.assertEqual(self.call("POST", "/issues", {"title": "a"}, {"Origin": "http://[x"})[0], 403)

    def test_oversized_and_missing(self):
        self.assertEqual(self.call("POST", "/issues", {"title": "a", "body": "z" * 40000})[0], 413)
        self.assertEqual(self.call("GET", "/issues/999/edit")[0], 404)

    def test_health(self):
        status, body = self.call("GET", "/healthz")
        self.assertEqual((status, body.split()[0]), (200, "ok"))

    def test_version_is_fixed_at_startup(self):
        # A running old process must not report the version of a newer release.
        before = self.call("GET", "/healthz")[1]
        stamp = os.path.join(os.path.dirname(app.__file__), "VERSION")
        self.assertFalse(os.path.exists(stamp), "run tests from a source checkout")
        with open(stamp, "w") as f:
            f.write("9.9.9")
        try:
            self.assertEqual(self.call("GET", "/healthz")[1], before)
        finally:
            os.remove(stamp)


if __name__ == "__main__":
    unittest.main()
