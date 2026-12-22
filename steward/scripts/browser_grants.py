"""Local browser permissions. Never trust consent records from a checkout."""
import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import time


def repository():
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                          capture_output=True, text=True, check=True).stdout.strip()
    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["grant", "check", "list", "revoke", "clear"])
    parser.add_argument("scope", choices=["device", "repository", "session", "task", "action"])
    parser.add_argument("--id", default="")
    parser.add_argument("--key", nargs=5, metavar=("SITE", "BROWSER", "PROFILE", "PURPOSE", "ACTION"))
    parser.add_argument("--seconds", type=int)
    args = parser.parse_args()
    temporary = args.scope in ("session", "task", "action")
    if temporary != bool(args.id):
        parser.error("Use a unique --id only for session, task or action scope")
    if bool(args.key) != (args.operation in ("check", "grant", "revoke")):
        parser.error("Supply --key only for check, grant or revoke")
    if args.seconds is not None and (args.operation != "grant" or args.seconds <= 0):
        parser.error("Use a positive --seconds only with grant")
    if temporary and args.operation == "grant" and not args.seconds:
        parser.error("Temporary grants require --seconds")
    if args.key and any(not v.strip() or '*' in v for v in args.key):
        parser.error("Use exact nonempty values")
    if args.key and args.operation == "grant":
        if "helium" in args.key[1].casefold() and args.scope not in ("task", "action"):
            parser.error("Helium requires an explicit task exception")
    root = "" if args.scope == "device" else repository()
    scope = json.dumps([root, args.scope, args.id])
    key = json.dumps(args.key)
    folder = Path.home() / ".agents" / "steward"
    path = folder / "browser-grants.sqlite"
    if not path.exists() and args.operation != "grant":
        return int(args.operation == "check")
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not path.exists():
        path.touch(mode=0o600, exist_ok=True)
    with closing(sqlite3.connect(path, isolation_level=None)) as db, db:
        if args.operation in ("grant", "revoke", "clear") or args.scope == "action":
            db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS grants (scope TEXT, item TEXT, expires INTEGER, PRIMARY KEY(scope,item))")
        now = int(time.time())
        if args.operation == "grant":
            expiry = now + args.seconds if args.seconds else None
            db.execute("INSERT OR REPLACE INTO grants VALUES (?,?,?)", (scope, key, expiry))
        elif args.operation == "clear":
            db.execute("DELETE FROM grants WHERE scope=?", (scope,))
        elif args.operation == "revoke":
            db.execute("DELETE FROM grants WHERE scope=? AND item=?", (scope, key))
        else:
            rows = db.execute("SELECT item,expires FROM grants WHERE scope=? AND (expires IS NULL OR expires>?)",
                              (scope, now))
            for item, expiry in rows:
                if args.operation == "list":
                    print(json.dumps({"key": json.loads(item), "expires": expiry}))
                elif item == key:
                    if args.scope == "action":
                        db.execute("DELETE FROM grants WHERE scope=? AND item=?", (scope, key))
                    return 0
            return int(args.operation == "check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
