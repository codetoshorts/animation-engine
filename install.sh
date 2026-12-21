#!/usr/bin/env bash
# animation-engine installer (macOS / Linux). What it does, in order:
#   1. checks git, Python 3.9+, ffmpeg and Blender (says what is missing; installs no system software)
#   2. creates .venv with numpy, pillow, scipy, requests (+ faster-whisper only if you say yes)
#   3. downloads the Montserrat font (SIL OFL) into .cache/fonts
#   4. paints the engine's textures in code (engine/bake_textures.py) into .cache/tex
#   5. copies SKILL.md to ~/.claude/skills/animation-engine/ (or ./.claude/skills with --project)
# It never asks for or stores your ElevenLabs key. Usage: ./install.sh [--project] [--whisper] [--yes]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE"
SCOPE=user; WHISPER=ask
for a in "$@"; do
  case "$a" in
    --project) SCOPE=project ;;
    --whisper) WHISPER=yes ;;
    --yes) [ "$WHISPER" = ask ] && WHISPER=no ;;
  esac
done
ok(){ printf ' \033[32m✔\033[0m %s\n' "$*"; }
warn(){ printf ' \033[33m!\033[0m %s\n' "$*"; }
bad(){ printf ' \033[31m✘\033[0m %s\n' "$*"; }

echo "== animation-engine install =="
command -v git >/dev/null && ok "git" || warn "git not found (only needed to update the repo)"
PY=$(command -v python3 || true)
[ -z "$PY" ] && { bad "python3 not found: install Python 3.9+"; exit 1; }
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' && ok "python3 $("$PY" -V 2>&1)" || { bad "Python 3.9+ needed"; exit 1; }
command -v ffmpeg >/dev/null && ok "ffmpeg" || warn "ffmpeg not found: brew install ffmpeg (macOS) / sudo apt install ffmpeg (Linux), or set FFMPEG"
BL="${BLENDER:-$(command -v blender || true)}"
[ -z "$BL" ] && [ -x /Applications/Blender.app/Contents/MacOS/Blender ] && BL=/Applications/Blender.app/Contents/MacOS/Blender
[ -n "$BL" ] && ok "Blender: $BL" || warn "Blender not found: install Blender 5.x from https://www.blender.org (tested on 5.3) or set BLENDER"

echo "== Python packages (.venv) =="
[ -d .venv ] || "$PY" -m venv .venv
.venv/bin/python -m pip install -q --upgrade pip
.venv/bin/python -m pip install -q numpy pillow scipy requests
ok "numpy pillow scipy requests"
if [ "$WHISPER" = ask ] && [ -t 0 ]; then
  read -r -p "Install faster-whisper to check takes locally (~200 MB with a model)? [y/N] " r; [ "${r:-n}" = y ] && WHISPER=yes
fi
[ "$WHISPER" = yes ] && .venv/bin/python -m pip install -q faster-whisper && ok "faster-whisper"

echo "== Font (Montserrat, SIL Open Font License) =="
mkdir -p .cache/fonts
F=.cache/fonts/Montserrat-Black.ttf
if [ ! -s "$F" ]; then
  if curl -fsSL -o "$F.tmp" "https://github.com/JulietaUla/Montserrat/raw/master/fonts/ttf/Montserrat-Black.ttf"; then mv "$F.tmp" "$F"; ok "Montserrat-Black.ttf"
  else rm -f "$F.tmp"; warn "font download failed: captions and labels will use the default font"; fi
else ok "Montserrat already there"; fi

echo "== Textures (painted in code) =="
.venv/bin/python engine/bake_textures.py
ok ".cache/tex"

echo "== Claude Code skill =="
if [ "$SCOPE" = project ]; then DEST="$PWD/../.claude/skills/animation-engine"; else DEST="$HOME/.claude/skills/animation-engine"; fi
mkdir -p "$DEST"
sed "s#{{ENGINE_DIR}}#$HERE#g" SKILL.md > "$DEST/SKILL.md"
ok "SKILL.md -> $DEST"

echo
echo "Next: python3 $(basename "$HERE")/doctor.py"
echo "Voice step needs an ElevenLabs key: export ELEVENLABS_API_KEY=... (or copy .env.example to .env). It is never printed."
