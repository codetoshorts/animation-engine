#!/usr/bin/env python3
"""Run ONE heavy job at a time (render, optics, montage).

    python3 -m engine.run_locked <log file> -- <command ...>

The lock is a folder created atomically (mkdir). While holding it, the job also checks that no other
Blender/ffmpeg is running on the machine; if one is, it releases the lock and waits. The lock is always released.
Lock path: AE_LOCK env var, default <repo>/.cache/render.lock
"""
import os
import subprocess
import sys
import time

try:
    from engine.paths import CACHE
except ImportError:
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from engine.paths import CACHE

LOCK = os.environ.get("AE_LOCK", os.path.join(CACHE, "render.lock"))
BUSY = ("blender", "ffmpeg")


def busy():
    """another heavy process on this machine? (macOS/Linux: ps; Windows: tasklist)"""
    try:
        if os.name == "nt":
            out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower().splitlines()
            return next((l[:80] for l in out if l.startswith(BUSY)), None)
        out = subprocess.run(["ps", "-axo", "ucomm="], capture_output=True, text=True).stdout.splitlines()
    except OSError:
        return None
    for l in out:
        u = l.strip().lower()
        if u.startswith(BUSY):
            return u
    return None


def acquire(poll=0.05):
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    time.sleep(float(os.environ.get("AE_LOCK_PAUSE", "0.3")))
    waited = False
    while True:
        try:
            os.mkdir(LOCK)
        except FileExistsError:
            if not waited:
                print(f"[run_locked] waiting for {LOCK}", flush=True)
                waited = True
            time.sleep(poll)
            continue
        b = busy()
        if b:
            os.rmdir(LOCK)
            if not waited:
                print(f"[run_locked] another job is running ({b}); waiting", flush=True)
                waited = True
            time.sleep(0.5)
            continue
        return


def release():
    try:
        os.rmdir(LOCK)
    except OSError:
        pass


def run(log, cmd):
    acquire()
    try:
        os.makedirs(os.path.dirname(os.path.abspath(log)), exist_ok=True)
        with open(log, "a") as f:
            f.write(f"[run_locked] start {time.strftime('%H:%M:%S')} {' '.join(cmd)[:200]}\n")
            f.flush()
            r = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT)
            f.write(f"[run_locked] end {time.strftime('%H:%M:%S')} code {r.returncode}\n")
        return r.returncode
    finally:
        release()


if __name__ == "__main__":
    if "--" not in sys.argv or sys.argv.index("--") != 2:
        sys.exit(__doc__)
    sys.exit(run(sys.argv[1], sys.argv[3:]))
