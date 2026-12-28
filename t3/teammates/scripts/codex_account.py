#!/usr/bin/env python3
"""Pick the Codex account to use next. Reads usage only; makes no model calls.

Usage: codex_account.py NAME=CODEX_HOME [NAME=CODEX_HOME ...]
"""
import json
import os
import select
import subprocess
import sys
import time

SESSION_MAX = 80  # percent used; above this a long call may not finish
WEEKLY_MAX = 95
TIMEOUT = 20


def read_limits(home):
    env = {**os.environ, "CODEX_HOME": os.path.expanduser(home)}
    p = subprocess.Popen(["codex", "app-server"], env=env, stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=0)

    def send(msg):
        p.stdin.write(json.dumps(msg).encode() + b"\n")

    try:
        send({"id": 1, "method": "initialize",
              "params": {"clientInfo": {"name": "codex-account", "version": "1"}}})
        end, buf = time.monotonic() + TIMEOUT, b""
        while True:
            left = end - time.monotonic()
            if left <= 0 or not select.select([p.stdout], [], [], left)[0]:
                raise RuntimeError("timed out")
            chunk = os.read(p.stdout.fileno(), 65536)
            if not chunk:
                raise RuntimeError("codex app-server exited")
            *lines, buf = (buf + chunk).split(b"\n")
            for line in filter(None, lines):
                msg = json.loads(line)
                if msg.get("id") in (1, 2) and "error" in msg:
                    raise RuntimeError(msg["error"].get("message", "request failed"))
                if msg.get("id") == 1:
                    send({"method": "initialized"})
                    send({"id": 2, "method": "account/rateLimits/read"})
                elif msg.get("id") == 2:
                    return usage(msg["result"])
    finally:
        p.kill()
        p.wait()


def usage(result):
    limits = result["rateLimits"]
    windows = [w for w in (limits.get("primary"), limits.get("secondary")) if w]
    used = lambda test: max((w["usedPercent"] for w in windows
                             if test(w.get("windowDurationMins") or 0)), default=0)
    return {"session": used(lambda m: m < 1440), "weekly": used(lambda m: m >= 1440),
            "blocked": bool(limits.get("rateLimitReachedType"))}


def pick(accounts):
    """Return (name, has_room). Even out weekly use among accounts with room."""
    room = {n: a for n, a in accounts.items() if not a["blocked"]
            and a["session"] < SESSION_MAX and a["weekly"] < WEEKLY_MAX}
    if room:
        return min(room, key=lambda n: (room[n]["weekly"], room[n]["session"])), True
    return min(accounts, key=lambda n: (accounts[n]["blocked"],
               max(accounts[n]["session"], accounts[n]["weekly"]))), False


def main(args):
    if not args or any("=" not in a for a in args):
        sys.exit(__doc__.strip())
    accounts = {}
    for name, home in (a.split("=", 1) for a in args):
        try:
            accounts[name] = u = read_limits(home)
            print(f"{name}: session {u['session']}% used, weekly {u['weekly']}% used"
                  + (", limit reached" if u["blocked"] else ""))
        except Exception as e:
            print(f"{name}: could not check ({e})")
    if not accounts:
        sys.exit("No account could be checked.")
    name, has_room = pick(accounts)
    print(f"use: {name}" + ("" if has_room else " (nearly out; the call may not finish)"))


if __name__ == "__main__":
    main(sys.argv[1:])
