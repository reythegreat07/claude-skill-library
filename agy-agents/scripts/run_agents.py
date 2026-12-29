"""Run several `agy` agents in parallel and print only their final answers.

Usage: python -I run_agents.py TASKS.json [--repo DIR] [--parallel 3] [--timeout 20]
TASKS.json: [{"name": "tests", "prompt": "...", "model": "optional", "effort": "optional"}]
"""
import argparse
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

REPORT = ("\n\nWhen finished, reply with only a report under 120 words: "
          "what you changed (file paths), what you verified, and anything unfinished.")
MAX_CHARS = 1500  # per agent: keeps the caller's token use bounded

parser = argparse.ArgumentParser()
parser.add_argument("tasks")
parser.add_argument("--repo", default=".")
parser.add_argument("--parallel", type=int, default=3)
parser.add_argument("--timeout", type=int, default=20, help="minutes per agent")
args = parser.parse_args()

agy = shutil.which("agy")
if not agy:
    sys.exit("agy is not on PATH")
with open(args.tasks, encoding="utf-8") as f:
    tasks = json.load(f)
names = [t["name"] for t in tasks]
if len(set(names)) != len(names) or not all(re.fullmatch(r"[\w-]+", n) for n in names):
    sys.exit("task names must be unique, using letters, digits, - or _")


def git(folder, *cmd):
    return subprocess.run(["git", "-C", folder, *cmd], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


repo = os.path.abspath(args.repo)
is_repo = git(repo, "rev-parse", "--verify", "HEAD").returncode == 0
if not is_repo and len(tasks) > 1:
    sys.exit("parallel agents need a git repo with a commit; otherwise send one task")
run_dir = tempfile.mkdtemp(prefix="agy-run-")

folders = {}
for t in tasks:
    if is_repo:  # one worktree each, so agents never edit the same checkout
        folders[t["name"]] = os.path.join(run_dir, t["name"])
        made = git(repo, "worktree", "add", "--detach", "-q", folders[t["name"]], "HEAD")
        if made.returncode:
            sys.exit(f"could not create worktree: {made.stderr.strip()}")
    else:
        folders[t["name"]] = repo


def run(task):
    name, folder = task["name"], folders[task["name"]]
    cmd = [agy, "--dangerously-skip-permissions", "--add-dir", folder,
           "--print-timeout", f"{args.timeout}m"]
    for key in ("model", "effort"):
        if task.get(key):
            cmd += [f"--{key}", task[key]]
    cmd.append("--print=" + task["prompt"] + REPORT)
    log = os.path.join(run_dir, name + ".log")
    with open(log, "w", encoding="utf-8") as err:
        try:
            done = subprocess.run(cmd, cwd=folder, stdin=subprocess.DEVNULL,
                                  stdout=subprocess.PIPE, stderr=err, text=True,
                                  encoding="utf-8", errors="replace",
                                  timeout=args.timeout * 60 + 60)
            out, code = done.stdout.strip(), done.returncode
        except subprocess.TimeoutExpired:
            out, code = "", "timeout"
    with open(os.path.join(run_dir, name + ".out.txt"), "w", encoding="utf-8") as f:
        f.write(out)
    return name, code, out


sys.stdout.reconfigure(encoding="utf-8", errors="replace")
with concurrent.futures.ThreadPoolExecutor(max_workers=args.parallel) as pool:
    for name, code, out in pool.map(run, tasks):
        status = "ok" if code == 0 and out else f"FAILED (exit {code})"
        print(f"\n=== {name}: {status}")
        print(out[-MAX_CHARS:] or f"no output; log: {os.path.join(run_dir, name + '.log')}")
        if not out:
            with open(os.path.join(run_dir, name + ".log"), encoding="utf-8", errors="replace") as f:
                if "Authentication required" in f.read():
                    print("agy is not signed in: run `agy` in a terminal, sign in, then retry")
        if is_repo:
            changed = git(folders[name], "status", "--porcelain").stdout.splitlines()
            print(f"worktree: {folders[name]} ({len(changed)} changed)")
            for line in changed[:20]:
                print("  " + line)
