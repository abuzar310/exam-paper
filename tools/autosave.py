#!/usr/bin/env python3
"""Autosave: keeps a session's conversation and work on GitHub while the session runs,
so a lost or broken session never loses anything (the user's request, 6 Dec 2026, after a
session died before handing its work over).

Run by Claude Code's Stop hook (.claude/settings.json) each time Claude finishes a reply.
Every SAVE_EVERY replies, or when SAVE_MINUTES have passed since the last save, it:
  1. writes the conversation so far as sessions/live/<date>-<session>-transcript.md
     (through sessions/to_md.py: no tool output, images, hidden text; tokens and the
     lines of sessions/.redact are blanked),
  2. commits that file, every changed tracked file, and new files under 2 MB,
  3. pushes the current branch to origin.
The save runs in the background, so a reply is never held up. It never touches a detached
HEAD and never force-pushes. Log: .git/autosave.log. Turn it off: AUTOSAVE=0.
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

SAVE_EVERY = 5        # replies
SAVE_MINUTES = 30
MAX_NEW_FILE = 2 * 1024 * 1024
IST = timezone(timedelta(hours=5, minutes=30))
NAME, EMAIL = "Abuzar", "238496494+abuzar310@users.noreply.github.com"


def git(repo, *args, check=True):
    env = dict(os.environ, GIT_AUTHOR_NAME=NAME, GIT_AUTHOR_EMAIL=EMAIL,
               GIT_COMMITTER_NAME=NAME, GIT_COMMITTER_EMAIL=EMAIL)
    return subprocess.run(["git", "-C", str(repo), *args], env=env, check=check,
                          capture_output=True, text=True).stdout.strip()


def save(repo, transcript, session_id, log):
    branch = git(repo, "symbolic-ref", "--short", "-q", "HEAD", check=False)
    if not branch:
        log("detached HEAD: not saved")
        return
    out = repo / "sessions" / "live" / f"{datetime.now(IST):%Y-%m-%d}-{session_id[:8]}-transcript.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    title = f"Live session {session_id[:8]} (autosaved, branch {branch})"
    subprocess.run([sys.executable, str(repo / "sessions" / "to_md.py"), str(transcript), str(out), title],
                   check=True, capture_output=True)
    git(repo, "add", "-u")
    new = git(repo, "ls-files", "--others", "--exclude-standard", "-z").split("\0")
    small = [f for f in new if f and (repo / f).is_file() and (repo / f).stat().st_size <= MAX_NEW_FILE]
    for i in range(0, len(small), 100):
        git(repo, "add", "--", *small[i:i + 100])
    if not git(repo, "diff", "--cached", "--name-only"):
        log("nothing new")
        return
    git(repo, "commit", "-q", "-m", f"Autosave: work and conversation so far ({datetime.now(IST):%d %b %Y %H:%M} IST)")
    for attempt in range(4):
        r = subprocess.run(["git", "-C", str(repo), "push", "-q", "-u", "origin", branch],
                           capture_output=True, text=True)
        if r.returncode == 0:
            log(f"saved and pushed to {branch}")
            return
        time.sleep(2 ** (attempt + 1))
    log(f"commit made, push failed: {r.stderr.strip()[-300:]}")


def main():
    if os.environ.get("AUTOSAVE") == "0":
        return
    try:
        hook = json.load(sys.stdin)
    except ValueError:
        hook = {}
    if "--now" not in sys.argv and hook.get("stop_hook_active"):
        return
    transcript = Path(hook.get("transcript_path") or "")
    session_id = hook.get("session_id") or os.environ.get("CLAUDE_CODE_SESSION_ID", "session")
    repo = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parent.parent)
    gitdir = repo / ".git"
    if not transcript.is_file() or not gitdir.is_dir():
        return
    state_file = gitdir / f"autosave-{session_id[:8]}.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {"turns": 0, "last": time.time()}
    state["turns"] += 1
    due = "--now" in sys.argv or state["turns"] >= SAVE_EVERY or time.time() - state["last"] >= SAVE_MINUTES * 60
    if due:
        state = {"turns": 0, "last": time.time()}
    state_file.write_text(json.dumps(state))
    if not due:
        return

    def log(msg):
        with open(gitdir / "autosave.log", "a", encoding="utf-8") as f:
            f.write(f"{datetime.now(IST):%Y-%m-%d %H:%M:%S} {session_id[:8]} {msg}\n")

    if "--foreground" in sys.argv:
        save(repo, transcript, session_id, log)
        return
    # Save in the background so the reply is not held up.
    args = [sys.executable, __file__, "--worker", str(repo), str(transcript), session_id]
    kw = {"start_new_session": True} if os.name != "nt" else {"creationflags": 0x00000008}
    subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kw)


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "--worker":
        repo, transcript, sid = Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]

        def log(msg):
            with open(repo / ".git" / "autosave.log", "a", encoding="utf-8") as f:
                f.write(f"{datetime.now(IST):%Y-%m-%d %H:%M:%S} {sid[:8]} {msg}\n")
        try:
            save(repo, transcript, sid, log)
        except Exception as e:  # never break the session over a save
            log(f"error: {e}")
    else:
        main()
