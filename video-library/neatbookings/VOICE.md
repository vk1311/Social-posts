# NeatBookings voice

Decided by Vatsal on Dec 10, 2026: NeatBookings uses **the same voice and style as Staffkin**.

## The setting (exactly the same as Staffkin)

| | |
|---|---|
| Engine | Kokoro TTS v1.0 (Kokoro-82M, run with `kokoro-onnx`), Apache 2.0, commercial use allowed |
| Voice | **af_heart** (female, natural North American) |
| Speed | **0.95** for tutorials (calm, unhurried) |
| Language | `en-us` |
| Where it runs | A private Kaggle notebook (GPU), through `video-library/tools/kaggle_tts.py`. The notebook is deleted after each batch, which deletes its output too. |
| Loudness | About −16 LUFS, peaks under −1.5 dBTP, no clipping |
| Music | None on tutorials. Social cut-downs use an original pad synthesized with ffmpeg (no licence needed), ducked under the voice. |

Kokoro has no Canadian voice. af_heart is its warmest, most natural North American voice, and it's the closest fit to the Staffkin brief: warm, calm and conversational, like a helpful colleague, not an announcer.

Not used: Qwen3 TTS (it sounded distorted, see `november-2026/reels/CAPTIONS.md`), and no voice is cloned from, or made to imitate, a real person.

## How the words are written

- Plain, friendly how-to, in short sentences: "Open Hours in the menu. Check your timezone."
- The narration means the same as the burnt-in caption on screen. It can say less, never something different.
- Each line starts just after its caption appears, and ends before the next one would run late.
- The brand name is written so the voice says it as two words: `{NeatBookings::Neat Bookings}`, and the site as "Neat Bookings dot com".
- No made-up numbers, reviews or customers. Prices in CAD if a price is ever spoken.
- Social cut-downs sell the feeling (a calmer week, fewer back-and-forth emails), not the feature list, and carry an "AI voice" label.

## The French video

One help video has French captions (`lang: fr` in the help content). Its narration uses Kokoro's French voice **ff_siwis** at speed 0.95 (lang fr-fr), the only French voice in Kokoro v1.0. Same engine, same licence (Apache 2.0), same loudness and mixing. The automated check (an English speech model) can't score French, so that one was checked by ear and against the caption text.
