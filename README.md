# Free skill to make animated Shorts with Claude Code and Blender

## Start in 2 steps

**1. Install.** Open [Claude Code](https://claude.com/claude-code) in an empty folder and paste this:

```text
Install the free animation engine from https://github.com/codetoshorts/animation-engine: clone it into ./animation-engine, run ./animation-engine/install.sh, run python3 animation-engine/doctor.py, fix anything it reports, then tell me when /animation-engine is ready.
```

**2. Make your Short.** Open **[the prompts from the video](prompts/)** and copy them one by one.

In a hurry? Type `/animation-engine` and your idea in one line.

The skill is free. Claude Code needs a paid Claude plan or API credits, and the voice needs your own ElevenLabs account. You need [Blender](https://www.blender.org) 5, which is free. Tested on Mac (Apple chip), not on Windows yet.

<details>
<summary><b>How it works</b></summary>

A Claude Code skill + a small Blender engine that turns a one-line idea into a vertical 3D animated short:
flat cartoon characters (cards) inside a detailed 3D world, with real camera moves, film optics and your own voice-over.

1. **Story** — Claude writes the shots, one narration line each, and stops at the storyboard.
2. **Voice first** — one ElevenLabs take *with timestamps*: start and end of every word.
3. **Claude directs** — picks the hardest shot, writes a camera brief (start / follow / where on each word), builds a test.
4. **Every shot in Python for Blender** — cheap 432×768 previews, then 1080×1920 finals in short resumable turns.
5. **Review** — contact sheets (one frame every N), black-frame check.
6. **Measure, don't ask for "better"** — head ratio, rim light vs cheek.

</details>

<details>
<summary><b>What you need</b></summary>

- [Blender](https://www.blender.org) 5.x (tested on 5.3), Cycles. A GPU helps a lot.
- Python 3.9+, git, ffmpeg.
- [Claude Code](https://claude.com/claude-code).
- An ElevenLabs account for the voice (check your plan's credits in your ElevenLabs account). The key is read from
  `ELEVENLABS_API_KEY` only, never printed, never saved. The voice script shows the characters and your credits and
  waits for your yes before it spends anything.

Tested on macOS (Apple Silicon). Linux and Windows: not tested yet.

</details>

<details>
<summary><b>Install it by hand</b></summary>

```bash
git clone https://github.com/codetoshorts/animation-engine
./animation-engine/install.sh          # .venv, font, textures painted in code, skill copied to ~/.claude/skills
python3 animation-engine/doctor.py     # checks Blender, GPU, memory, disk; renders one test frame and times it
```

</details>

<details>
<summary><b>What is inside</b></summary>

| File | What it is |
|---|---|
| [GUIDE.md](GUIDE.md) | free step-by-step guide |
| [**prompts/**](prompts/) | **the 5 prompts from the video, to copy** |
| [SKILL.md](SKILL.md) | the Claude Code skill |
| [examples/chairlift](examples/chairlift) | a 3-shot example (2.7 s) |
| [characters/kit_basic.py](characters/kit_basic.py) | a neutral character kit to draw your own cast |

```
engine/       Blender engine (scene, materials, light, looks, detail, cards, rig, anim, shots) + tools (render, review, measure, optics, montage)
scripts/      voice: voice.py, credits.py, voice_post.py, check_words.py, captions.py
characters/   kit_basic.py + examples (race skier, lift operator)
examples/     chairlift (3 shots)
prompts/      the 5 prompts
```

</details>

Want more detail? [Step-by-step guide](GUIDE.md).

License: MIT (see [LICENSE](LICENSE) and [THIRD_PARTY.md](THIRD_PARTY.md)).
