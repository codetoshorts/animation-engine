# animation-engine

**Paste this into Claude Code, inside an empty folder:**

```
Install the free animation engine from https://github.com/codetoshorts/animation-engine: clone it into ./animation-engine, run ./animation-engine/install.sh, run python3 animation-engine/doctor.py, fix anything it reports, then tell me when /animation-engine is ready.
```

Then type `/animation-engine` and give it one idea.

**[Already installed? Here are the prompts from the video, to copy](prompts/).**

Free skill + free guide. No course, no paid tier.

---

A Claude Code skill + a small Blender engine that turns a one-line idea into a vertical 3D animated short:
flat cartoon characters (cards) inside a detailed 3D world, with real camera moves, film optics and your own voice-over.

1. **Story** — Claude writes the shots, one narration line each, and stops at the storyboard.
2. **Voice first** — one ElevenLabs take *with timestamps*: start and end of every word.
3. **Claude directs** — picks the hardest shot, writes a camera brief (start / follow / where on each word), builds a test.
4. **Every shot in Python for Blender** — cheap 432×768 previews, then 1080×1920 finals in short resumable turns.
5. **Review** — contact sheets (one frame every N), black-frame check.
6. **Measure, don't ask for "better"** — head ratio, rim light vs cheek.

| File | What it is |
|---|---|
| [GUIDE.md](GUIDE.md) | free step-by-step guide |
| [**prompts/**](prompts/) | **the 5 prompts from the video, to copy** |
| [SKILL.md](SKILL.md) | the Claude Code skill |
| [examples/chairlift](examples/chairlift) | a 3-shot example (2.7 s) |
| [characters/kit_basic.py](characters/kit_basic.py) | a neutral character kit to draw your own cast |

## Requirements

- [Blender](https://www.blender.org) 5.x (tested on 5.3), Cycles. A GPU helps a lot.
- Python 3.9+, git, ffmpeg.
- [Claude Code](https://claude.com/claude-code).
- An ElevenLabs account for the voice (check your plan's credits in your ElevenLabs account). The key is read from
  `ELEVENLABS_API_KEY` only, never printed, never saved. The voice script shows the characters and your credits and
  waits for your yes before it spends anything.

Tested on macOS (Apple Silicon). Linux and Windows: not tested yet.

## Manual install

```bash
git clone https://github.com/codetoshorts/animation-engine
./animation-engine/install.sh          # .venv, font, textures painted in code, skill copied to ~/.claude/skills
python3 animation-engine/doctor.py     # checks Blender, GPU, memory, disk; renders one test frame and times it
```

## Layout

```
engine/       Blender engine (scene, materials, light, looks, detail, cards, rig, anim, shots) + tools (render, review, measure, optics, montage)
scripts/      voice: voice.py, credits.py, voice_post.py, check_words.py, captions.py
characters/   kit_basic.py + examples (race skier, lift operator)
examples/     chairlift (3 shots)
prompts/      the 5 prompts
```

License: MIT (see [LICENSE](LICENSE) and [THIRD_PARTY.md](THIRD_PARTY.md)).
