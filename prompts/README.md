# The prompts from the video

In the same order as in the video. Copy one, paste it into Claude Code, and look at the result before you go to the next one.

Not installed yet? [Start here](../README.md).

## 1 · Story

Claude writes the story and stops, so you can read it before anything is built. The fact is our example: put yours, with a source you checked.

```text
Here is one verified fact: in 1948, Idaho Fish and Game dropped 76
beavers by parachute into roadless backcountry, to move them away from
farms and orchards. Write a comedy told in second person, to "you", the
beaver. Make the wrong choice sound like the better one. Give me the
shots with one line of narration each and stop at the storyboard.
```

## 2 · Voice first

Makes the voice in one take and finds the time of every word. It shows the ElevenLabs credits first and waits for your yes. (The video explains this one out loud.)

```text
Read STORY.md. Make ONE take with scripts/voice.py (show me characters
and remaining credits first and wait for my yes). Then run voice_post.py
and list the start time of every key word.
```

## 3 · Hardest shot

Plans the camera of the hardest shot and makes one cheap test of it. (The video explains this one out loud.)

```text
Here are the recording, timings.json and the story with the cast. Pick
the hardest shot and write a camera brief with three things: where we
start, what we follow, and where we must be on each word. Then build
only that shot as a 432×768 preview with 12 samples.
```

## 4 · Slow shots

Puts the frames side by side, to find where the picture stops keeping up with the story.

```text
Export one frame every ten frames of this render as a contact sheet,
with the frame number on each. Tell me where the image stops following
the narration. Keep the timing, move the camera further.
```

## 5 · Measure the mistake

When a mistake keeps coming back, ask for a number, not for "better".

```text
Don't tell me it looks better — measure it. Head width/height ratio
across the shot (vertical line, not chin vs widest line) and rim light
vs cheek brightness; target rim ≥ 20 % brighter. Report numbers before
and after.
```
