#!/usr/bin/env python3
"""Checks this machine for animation-engine and says what is missing. Installs nothing.

    python3 animation-engine/doctor.py             everything, including ONE test frame (432x768, 12 samples = preview settings), timed
                                                   (first GPU render: Cycles kernel compile is timed apart, then the frame again)
    python3 animation-engine/doctor.py --no-render skip the test frame
Checks: Python and packages, git, ffmpeg, Blender (version, GPU it can see), memory, free disk, ElevenLabs key present
(yes/no only, never shown), the baked textures and the skill install."""
import argparse
import os
import platform
import shutil
import subprocess as sp
import sys
import time

REPO = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, REPO)
from engine import paths  # noqa: E402

OK, WARN, BAD = "\033[32m✔\033[0m", "\033[33m!\033[0m", "\033[31m✘\033[0m"
problems = []


def say(mark, what, detail=""):
    print(f" {mark} {what:<26} {detail}")
    if mark is BAD:
        problems.append(what)


def mem_gb():
    try:
        if sys.platform == "darwin":
            return int(sp.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout) / 2 ** 30
        for l in open("/proc/meminfo"):
            if l.startswith("MemTotal"):
                return int(l.split()[1]) / 2 ** 20
    except (OSError, ValueError):
        pass
    return None


PROBE = ("import bpy,sys;p=bpy.context.preferences.addons['cycles'].preferences;r=[]\n"
         "for k in ('METAL','OPTIX','CUDA','HIP','ONEAPI'):\n"
         "  try:\n    p.compute_device_type=k;p.get_devices();r+=[k+':'+d.name for d in p.devices if d.type==k]\n"
         "  except TypeError: pass\n"
         "print('AE_GPU='+'|'.join(r));sys.stdout.flush()")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-render", action="store_true")
    o = ap.parse_args()
    print(f"animation-engine doctor · {platform.system()} {platform.machine()}")
    v = sys.version_info
    say(OK if v >= (3, 9) else BAD, "Python", f"{v.major}.{v.minor}.{v.micro} ({paths.python()})")
    py = paths.python()
    r = sp.run([py, "-c", "import numpy,PIL,scipy;print(numpy.__version__,PIL.__version__,scipy.__version__)"], capture_output=True, text=True)
    say(OK if r.returncode == 0 else BAD, "numpy / Pillow / scipy", r.stdout.strip() or "missing: run install.sh")
    r = sp.run([py, "-c", "import faster_whisper"], capture_output=True)
    say(OK if r.returncode == 0 else WARN, "faster-whisper (optional)", "" if r.returncode == 0 else "not installed (only for scripts/check_words.py)")
    say(OK if shutil.which("git") else BAD, "git", shutil.which("git") or "not found")
    ff = paths.ffmpeg()
    say(OK if ff else BAD, "ffmpeg", ff or "not found: install it (brew install ffmpeg / apt install ffmpeg) or set FFMPEG")
    bl = paths.blender()
    gpu = None
    if not bl:
        say(BAD, "Blender", "not found: install Blender 5.x from blender.org or set BLENDER=/path/to/blender")
    else:
        out = sp.run([bl, "-b", "--factory-startup", "--python-expr", PROBE], capture_output=True, text=True, timeout=300).stdout
        ver = next((l for l in out.splitlines() if l.startswith("Blender ")), "Blender ?")
        major = ver.split()[1].split(".")[0] if len(ver.split()) > 1 else "?"
        say(OK if major == "5" else WARN, "Blender", f"{ver} ({bl})" + ("" if major == "5" else "  - tested on 5.3 only"))
        gpu = next((l[7:] for l in out.splitlines() if l.startswith("AE_GPU=")), "")
        say(OK if gpu else WARN, "GPU seen by Blender", gpu.replace("|", ", ") or "none: Cycles will use the CPU (much slower)")
    m = mem_gb()
    say(OK if (m or 0) >= 16 else WARN, "Memory", f"{m:.0f} GB" + ("" if (m or 0) >= 16 else "  - 16 GB or more recommended") if m else "unknown")
    free = shutil.disk_usage(REPO).free / 2 ** 30
    say(OK if free >= 20 else WARN, "Free disk", f"{free:.0f} GB" + ("" if free >= 20 else "  - a 1-minute final at 1080x1920 needs ~10-20 GB of frames"))
    sys.path.insert(0, os.path.join(REPO, "scripts"))
    key = bool(os.environ.get("ELEVENLABS_API_KEY"))
    if not key:
        for p in (os.path.join(os.getcwd(), ".env"), os.path.join(REPO, ".env")):
            if os.path.exists(p) and any(l.strip().startswith("ELEVENLABS_API_KEY=") and len(l.strip()) > 20 for l in open(p)):
                key = True
    say(OK if key else WARN, "ElevenLabs key", "set" if key else "not set (needed only for the voice step): export ELEVENLABS_API_KEY=...")
    tex = [f for f in ("wood_grain.png", "snow_grain.png") if os.path.exists(os.path.join(paths.TEX, f))]
    say(OK if len(tex) == 2 else WARN, "Baked textures", "ok" if len(tex) == 2 else "missing: python3 engine/bake_textures.py")
    sk = [p for p in (os.path.expanduser("~/.claude/skills/animation-engine/SKILL.md"), os.path.join(os.getcwd(), ".claude", "skills", "animation-engine", "SKILL.md")) if os.path.exists(p)]
    say(OK if sk else WARN, "Claude Code skill", sk[0] if sk else "not installed: run install.sh")
    if bl and not o.no_render:
        out = os.path.join(paths.CACHE, "doctor")
        kdir = os.path.expanduser(os.path.join("~", ".cache", "cycles", "kernels"))
        compile_first = bool(gpu) and not (os.path.isdir(kdir) and os.listdir(kdir))
        if compile_first:
            print(f" {WARN} first GPU render with this Blender: Cycles compiles its GPU kernels once (can take ~5 min), then it is fast", flush=True)

        def frame():
            shutil.rmtree(out, ignore_errors=True)
            t = time.time()
            rc = sp.run([sys.executable, os.path.join(REPO, "engine", "run_locked.py"), os.path.join(out, "log.txt"), "--", bl, "-b", "--factory-startup",
                         "--python-exit-code", "1", "-P", os.path.join(REPO, "engine", "bl_render.py"), "--", "--project", os.path.join(REPO, "examples", "chairlift"),
                         "--shot", "1", "--res", "432", "--samples", "12", "--blur", "1", "--out", out, "--frames", "0"]).returncode
            return rc == 0 and os.path.exists(os.path.join(out, "u1", "00000.png")), time.time() - t

        good, secs = frame()
        png = os.path.join(out, "u1", "00000.png")
        if good and compile_first and secs > 20:  # it really compiled: time the frame again
            say(OK, "GPU kernel compile", f"one time only: {secs:.0f} s (cached in {kdir})")
            good, secs = frame()
        if good:
            say(OK, "Test frame", f"432x768, 12 samples (preview settings): {secs:.1f} s (scene build included) -> {png}")
        else:
            say(BAD, "Test frame", f"failed: read {os.path.join(out, 'log.txt')}")
    print()
    if problems:
        print("Fix these first:", ", ".join(problems))
        sys.exit(1)
    print("Ready. In Claude Code type /animation-engine")


if __name__ == "__main__":
    main()
