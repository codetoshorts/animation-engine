---
name: animation-engine
description: Turn a one-line idea into a vertical 3D animated short in Blender — writes the story (8 shots, one narration line each), records the voice first with ElevenLabs word timestamps, writes a camera brief for the hardest shot, programs every shot in Python for Blender, test-renders, reviews one frame per second, measures faces and light, and renders the final at 1080x1920. Use when the user types /animation-engine or asks for a 3D animated short / cartoon short with Blender.
---

# animation-engine

Engine folder: `{{ENGINE_DIR}}` (written by install.sh; if it still shows the braces, use the folder that contains
`engine/` and `doctor.py`). Run every command from the user's project folder and call the engine by its path.
Full guide: `GUIDE.md` in the engine folder. The 5 prompts: `prompts/`.

One skill does both jobs: plan the short AND write the Blender code. Do not split it into two tools.

## Fixed rules

1. **Voice first.** No shot is animated before `timings.json` exists. Shots are timed to words, never the other way round.
2. **One heavy job at a time.** Every Blender render, optics pass and montage goes through `engine/run_locked.py`
   (`engine/render.py` already does). Never start two renders.
3. **Nothing that spends credits without a yes.** `scripts/voice.py` without `--yes` only shows characters and credits.
   Show that to the user, wait for an explicit yes in chat, then run it with `--yes`. One take at a time, max 2.
4. **Never print, log or save the API key.** It comes only from `ELEVENLABS_API_KEY` (or `.env`). Never put it in a file you write.
   No key? The user can connect ElevenLabs to Claude instead (official MCP server, https://api.elevenlabs.io/v1/mcp). Then make the take there, after a yes to the credits, and write `voice/voice.wav` and `timings.json` in the format of `examples/chairlift/timings.json`; `scripts/voice.py` is not needed.
5. **Previews are cheap, finals are not.** Test with `--preview` (432×768, 12 samples). Finals: 1080×1920, 40 samples.
6. **If the same mistake comes back, measure it** (`engine/measure.py`) and report numbers, not adjectives.
7. **Stop at the storyboard** in step 1 and wait for the user before building anything.

## Flow and files

| Step | What you do | Produces |
|---|---|---|
| 1 Story | prompt `prompts/1_story.md`: one verified fact, comedy told to "you", shots with one narration line each. Stop. | `STORY.md` + `script.txt` (`N \| line`) |
| 2 Voice | `python3 ENGINE/scripts/voice.py .` (show), user says yes, `... --yes`; then `python3 ENGINE/scripts/voice_post.py .`; list the start time of every key word | `voice/take1.mp3`, `voice/take1_align.json`, `voice/voice.wav`, `timings.json` |
| 3 Plan | `shots.json` (schema `engine/schema/shots.schema.json`): each shot's frames a..b from the words; `python3 ENGINE/engine/shots.py .` to check | `shots.json` |
| 4 Hardest shot | prompt `prompts/3_hardest_shot.md`: brief START / FOLLOW / ON EACH WORD in `PROMPT.md` under `HARDEST SHOT`; build only that shot | `PROMPT.md`, `world.py`, `shots.py` |
| 5 Test | `python3 ENGINE/engine/render.py . --preview --shots K` | `renders/preview/frames/uK/` |
| 6 Review | `python3 ENGINE/engine/review.py sheet renders/preview/frames review/contact.jpg --every 10`; prompt `prompts/4_review_1fps.md` | `review/contact.jpg` |
| 7 Measure | prompt `prompts/5_measure.md`; `python3 ENGINE/engine/measure.py ...` before and after | numbers in `PROMPT.md` |
| 8 All shots | the rest of the shots, previews, review again | |
| 9 Final | `python3 ENGINE/engine/render.py .` (resumable; `status`, `accept K`, `--redo`) | `renders/final/frames/`, `out/short.mp4` |

Characters: draw cards with `characters/kit_basic.py` (see `characters/examples/skier.py`) into `cards/`, then
`python3 ENGINE/characters/kit_basic.py --check cards/*.png` (feet must stay planted on the same row).

## Writing shots.py

Copy `examples/chairlift/shots.py` and `world.py`. In `shots.py`:
- `@build(k)` makes the set and the camera and returns `{"cam": camera, ...}` (light comes from the shot's `look`).
- `@animate(k)` returns `step(f)`, f = frame inside the shot. Use `put`, `cam`, `face`, `pose`, `E`, `kv`, `bounce`, `hit`
  from `engine.anim`, and `word("turning", k)` to hit a word on its frame.
- Call `prepare(cam)` at the start of each animate (cards then turn to the camera with real keys, so motion blur works).
