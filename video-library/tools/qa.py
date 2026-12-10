#!/usr/bin/env python3
"""Check voiced videos with speech recognition (faster-whisper, base.en, CPU).

usage: qa.py <build-report.json> <scripts dir> <repo root> [script.md ...]
For every line: the words heard between its start and end must match what the script says
(fuzzy score >= 70). Prints one row per video and writes "qa" into the report.
"""
import json, os, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
from rapidfuzz import fuzz
sys.path.insert(0, os.path.dirname(__file__))
import build

NUM = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "nine": "9", "ten": "10"}


def norm(s):
    s = s.lower().replace("-", " ").replace(".com", " dot com")
    s = re.sub(r"(\d)x(\d)", r"\1 by \2", s)
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return " ".join(NUM.get(w, w) for w in s.split())


def slice_text(model, path, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{max(a, 0):.2f}", "-t", f"{b - a:.2f}", "-i", path, "-vn", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    segs, _ = model.transcribe(np.frombuffer(raw, np.int16).astype(np.float32) / 32768)
    return " ".join(x.text.strip() for x in segs)


def audio(p):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def main():
    report_path, scripts_dir, root, *only = sys.argv[1:]
    rep = json.load(open(report_path))
    model = WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=4)
    for name, info in rep.items():
        if only and name not in [os.path.basename(o) for o in only]:
            continue
        meta = build.parse(os.path.join(scripts_dir, name))
        out = meta["output"] if os.path.isabs(meta["output"]) else os.path.join(root, meta["output"])
        segs, _ = model.transcribe(audio(out), word_timestamps=True, vad_filter=False)
        words = [w for s in segs for w in (s.words or [])]
        bad = []
        for row, pl in zip(meta["_rows"], info["placed"]):
            a, b = pl["at"] - 0.4, pl["at"] + pl["dur"] + 0.4
            heard = " ".join(w.word.strip() for w in words if a <= (w.start + w.end) / 2 <= b)
            want = norm(build.spoken(row["say"]))
            score = fuzz.ratio(norm(heard), want)
            if score < 70:  # whisper sometimes drops or merges a line in a long file: hear the line on its own
                heard = slice_text(model, out, pl["at"] - 0.2, pl["at"] + pl["dur"] + 0.4)
                score = fuzz.ratio(norm(heard), want)
            if score < 70:
                bad.append({"n": row["n"], "score": round(score), "heard": heard[:80]})
        info["qa"] = {"ok": not bad, "low": bad}
        print(f"{'OK ' if not bad else 'LOW'} {name} {bad if bad else ''}", flush=True)
    json.dump(rep, open(report_path, "w"), indent=1)


if __name__ == "__main__":
    main()
