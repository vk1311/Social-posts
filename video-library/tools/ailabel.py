#!/usr/bin/env python3
"""Burn a small "AI voice" corner label into voiced videos meant for social (drafts, for approval).

usage: ailabel.py file.mp4 [file.mp4 ...]

Same look as the November reels: a small dark pill, top right. 9:16 videos get it at y=180 (just
under the top bar of the apps), 16:9 at the top right corner. Audio is copied; the picture is
re-encoded once (x264, CRF 18). A file already listed in labelled.json is skipped, so running it
twice never stacks two labels. After re-mixing a file with build.py, remove its entry
from labelled.json and label it again.
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DONE = os.path.join(HERE, "labelled.json")


def size(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", f], capture_output=True, text=True, check=True).stdout.strip()
    w, h = out.split(",")[:2]
    return int(w), int(h)


def pill(path, scale):
    fs = round(26 * scale)
    html = (f"<!doctype html><html><body style='margin:0;background:transparent'>"
            f"<div id=p style=\"display:inline-block;font:600 {fs}px/1 system-ui,'DejaVu Sans',sans-serif;color:#fff;"
            f"background:rgba(22,28,40,.82);border-radius:999px;padding:{round(9*scale)}px {round(16*scale)}px;"
            f"letter-spacing:.2px\">AI voice</div></body></html>")
    cards = os.path.join(os.path.dirname(path), "cards.json")
    json.dump([{"html": html, "out": path, "w": round(220 * scale), "h": round(60 * scale), "transparent": True}], open(cards, "w"))
    subprocess.run(["node", os.path.join(HERE, "cards.js"), cards], check=True, env={**os.environ, "NODE_PATH": subprocess.run(
        ["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()})
    # trim to the pill itself
    subprocess.run(["python3", "-c", f"""
from PIL import Image
im = Image.open({path!r}); im.crop(im.getbbox()).save({path!r})"""], check=True)


def main():
    done = json.load(open(DONE)) if os.path.exists(DONE) else []
    for f in sys.argv[1:]:
        key = os.path.relpath(os.path.abspath(f), os.path.dirname(os.path.dirname(HERE)))
        if key in done:
            print("skip (already labelled)", f); continue
        w, h = size(f)
        portrait = h > w
        scale = w / 1080 if portrait else w / 1920 * 1.1
        with tempfile.TemporaryDirectory() as td:
            png = os.path.join(td, "pill.png"); pill(png, scale)
            x = f"W-w-{round(48 * scale)}"; y = str(round(180 * scale)) if portrait else str(round(40 * scale))
            out = os.path.join(td, "out.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-i", png, "-filter_complex", f"[0:v][1:v]overlay={x}:{y}",
                            "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-movflags", "+faststart", out], check=True)
            os.replace(out, f)
        done.append(key)  # relative to the Social-posts root ("../<repo>/..." for the other repos)
        json.dump(done, open(DONE, "w"), indent=1)
        print("labelled", f, os.path.getsize(f))


if __name__ == "__main__":
    main()
