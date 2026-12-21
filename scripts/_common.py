"""Shared bits for the voice scripts: API key (env only, never printed), narration lines, ffmpeg."""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from engine import paths  # noqa: E402

API = "https://api.elevenlabs.io"


def _dotenv(path):
    """read ELEVENLABS_API_KEY from a .env file if the variable is not set (nothing else is read)"""
    if os.environ.get("ELEVENLABS_API_KEY") or not os.path.exists(path):
        return
    for l in open(path):
        m = re.match(r"\s*ELEVENLABS_API_KEY\s*=\s*['\"]?([^'\"\s#]+)", l)
        if m:
            os.environ["ELEVENLABS_API_KEY"] = m.group(1)
            return


def api_key(project=None):
    for p in ([os.path.join(project, ".env")] if project else []) + [os.path.join(os.getcwd(), ".env"), os.path.join(REPO, ".env")]:
        _dotenv(p)
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not k:
        sys.exit("ELEVENLABS_API_KEY is not set. Export it in your shell (export ELEVENLABS_API_KEY=...) or put it in a .env file "
                 "(see .env.example). It is never printed or saved by these scripts.")
    return k


LINE = re.compile(r"^\s*(\d+)\s*\|\s*(.+?)\s*$")


def narration(project):
    """[(n, text)] from script.txt ('N | line'), else from the 'N | line' lines of STORY.md"""
    for name in ("script.txt", "STORY.md"):
        p = os.path.join(project, name)
        if os.path.exists(p):
            L = [(int(m.group(1)), m.group(2)) for m in map(LINE.match, open(p, encoding="utf-8").read().splitlines()) if m]
            if L:
                return L
    sys.exit(f"no narration found: write lines like '1 | You didn't get off the chairlift.' in {project}/script.txt or STORY.md")


def ffmpeg():
    f = paths.ffmpeg()
    if not f:
        sys.exit("ffmpeg not found (install it or set FFMPEG)")
    return f
