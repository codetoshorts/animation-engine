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

Copy this and paste it. Claude makes the voice and finds the second of every word. You only sign in to your ElevenLabs account and say yes to the price, which is paid with your credits. **No voice in your Short? Skip it.**

```text
Make the voice of my Short with ElevenLabs. The text is the
narration in STORY.md.

1. If there is already an audio file with that text in this folder, use
   it and go to step 4.
2. If ElevenLabs is not connected, connect it yourself with its official
   MCP server, https://api.elevenlabs.io/v1/mcp, and tell me step by
   step what to click to sign in to my account. If the session has to
   restart, tell me. Never ask me for keys or passwords.
3. Choose a voice that fits the text. Tell me which one it is, how many
   credits it costs and whether my plan lets me use it on YouTube, and
   wait for my yes. Make one single take, download it and save it in
   this folder as voice.mp3. If you can't download it, tell me which
   button to click.
4. Claude Code can't listen to audio by itself, so install a free
   speech-to-text tool that runs on this computer. Transcribe the audio,
   use my text to fix any word it hears wrong, and save the start and
   end of every word in timings.json, in the same format as
   examples/chairlift/timings.json. Save the audio as voice/voice.wav
   too.
5. Show me the list of words with their seconds, and stop. From now on,
   every shot and every caption must match it.
```

<details>
<summary>The one from the video (it needs an ElevenLabs API key)</summary>

```text
Read STORY.md. Make ONE take with scripts/voice.py (show me characters
and remaining credits first and wait for my yes). Then run voice_post.py
and list the start time of every key word.
```

</details>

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
