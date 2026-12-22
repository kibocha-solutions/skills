"""Exercise the local grant store without touching personal browser data."""
import contextlib
import io
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
from unittest.mock import patch

main = runpy.run_path(str(Path(__file__).parents[1] / "scripts/browser_grants.py"))["main"]
KEY = ["--key", "https://example.org", "Chrome", "work", "reports", "attach"]


class BrowserGrants(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.enterContext(patch.object(Path, "home", return_value=Path(tmp.name)))
        self.root = self.enterContext(patch.dict(main.__globals__, repository=lambda: "repo-a"))

    def invoke(self, op, scope="repository", *args, key=KEY):
        with patch.object(sys, "argv", ["grants", op, scope, *args, *key]):
            return main()

    def test_exact_scope_and_revocation(self):
        self.assertEqual(self.invoke("check"), 1)
        self.invoke("grant")
        self.assertEqual(self.invoke("check"), 0)
        for field in range(1, len(KEY)):
            altered = KEY.copy()
            altered[field] = "different"
            self.assertEqual(self.invoke("check", key=altered), 1)
        self.root["repository"] = lambda: "repo-b"
        self.assertEqual(self.invoke("check"), 1)
        self.root["repository"] = lambda: "repo-a"
        self.invoke("revoke")
        self.assertEqual(self.invoke("check"), 1)

    def test_temporary_scopes(self):
        for scope in ("action", "task", "session"):
            args = [scope, "--id", "first"]
            with patch("time.time", return_value=100):
                self.invoke("grant", *args, "--seconds", "5")
                self.assertEqual(self.invoke("check", scope, "--id", "second"), 1)
                self.assertEqual(self.invoke("check", *args), 0)
                self.assertEqual(self.invoke("check", *args), int(scope == "action"))
            with patch("time.time", return_value=105):
                self.assertEqual(self.invoke("check", *args), 1)

    def test_device_and_exclusions(self):
        self.invoke("grant", "device")
        self.assertEqual(self.invoke("check", "device"), 0)
        self.invoke("clear", "device", key=[])
        self.assertEqual(self.invoke("check", "device"), 1)
        for browser in ("Helium", "*"):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                self.invoke("grant", key=KEY[:2] + [browser] + KEY[3:])


if __name__ == "__main__":
    unittest.main()
