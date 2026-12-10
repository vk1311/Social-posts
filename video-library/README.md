# Video library

The index of every video across the repos is **[VIDEO-LIBRARY.md](VIDEO-LIBRARY.md)**. This folder also holds the narration scripts, captions and social drafts, and the tools that make the voiced copies.

## What's where

- `<product>/scripts/<slug>.md`: one narration script per video. The header says which video it is, where the voiced copy goes, the voice, music and where it's used. The table gives each line's start and end, what's on screen, and what's said. `{display::spoken}` writes a word one way in the captions and says it another (`{keegix.com::Keegicks dot com}`).
- `<product>/captions/`: `.srt` and `.vtt` for every voiced video (also saved next to each video).
- `<product>/social/`: 9:16 cut-downs of the tutorials, 15–30 seconds, with a caption draft each. **Drafts, for approval. Nothing here is posted or scheduled.**
- `<product>/build-report.json`: per video, the loudness, peak, size and the speech check.
- `neatbookings/VOICE.md`: the shared Staffkin and NeatBookings voice setting.
- `inventory.json`: every `.mp4` found in the repos (length, size, audio or not, md5).

## Voices

| Brand | Voice | Notes |
|---|---|---|
| Staffkin | Kokoro v1.0 af_heart, 0.95 (tutorials), 1.0 (upbeat, Hollis), 0.92 (HR topics) | Warm, calm, North American |
| NeatBookings | Same as Staffkin (decided Dec 10, 2026) | See `neatbookings/VOICE.md`. The one French video uses ff_siwis, 0.95 |
| Waypoint | Kokoro v1.0 af_bella, 1.0 | Third person, because the voice isn't Vatsal |
| Keegix | Kokoro v1.0 am_puck, 1.0 | Says "Keegicks" |

Kokoro v1.0 (82M) is Apache 2.0. No voice is cloned from a real person. Every voiced file is marked AI: social drafts carry an "AI voice" label on screen, and each caption draft reminds you to turn on Meta's AI label when posting.

## Making a voiced copy

Run these from this folder. The text-to-speech runs in a private Kaggle notebook, with your Kaggle token saved as a network secret for www.kaggle.com (never in a file).

1. Write or change the script in `<product>/scripts/`.
2. `python3 tools/build.py jobs <scripts> --wav <wav dir> > jobs.json` lists the lines to voice.
3. `KAGGLE_API_TOKEN=proxy-injected python3 tools/kaggle_tts.py jobs.json <wav dir>` voices them on Kaggle (GPU, CPU if the GPU queue stalls), downloads the audio and deletes the notebook.
4. `python3 tools/build.py fit <scripts> --wav <wav dir> --root <repo>` checks every line fits its time.
5. `python3 tools/build.py mix <scripts> --wav <wav dir> --root <repo> --captions <product>/captions --report <product>/build-report.json` writes `<video>-vo.mp4` (picture copied, not re-encoded), `.srt` and `.vtt`.
6. `python3 tools/qa.py <product>/build-report.json <product>/scripts <repo> <scripts>` transcribes the result and checks each line was said.
7. For social: `python3 tools/social.py <product> <product>/social/picks.json --wav <wav dir> --root <repo> --out <product>/social` makes the cut-downs. `python3 tools/ailabel.py <file>` adds the "AI voice" label to a voiced reel.
8. `python3 tools/library.py` rewrites VIDEO-LIBRARY.md.
