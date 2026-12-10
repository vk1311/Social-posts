#!/usr/bin/env python3
"""Make a 9:16 social cut-down (draft, for approval) from a voiced tutorial.

usage: social.py <product> <picks.json> --wav DIR --root REPO --out DIR [slug ...]

picks.json: {"<script slug>": {"rows": [first, last], "headline": "...", "post": "...", "end": "row number or text"}}
The clip runs from the first row's start to the last row's end, then the brand end card (about 4–5 s)
with the tutorial's own end-card line, spoken. Burnt-in captions, a small "AI voice" label,
music: an original synthesized pad (no licence needed), ducked under the voice. About -16 LUFS.
"""
import json, os, re, subprocess, sys, tempfile, html as H
sys.path.insert(0, os.path.dirname(__file__))
import build

HERE = os.path.dirname(os.path.abspath(__file__))
SP = os.path.dirname(os.path.dirname(HERE))  # Social-posts root
REPOS = os.path.dirname(SP)  # the product repos are checked out next to Social-posts


def font_face(name, files):
    # embedded as data URLs: a page set with setContent() can't read file:// fonts
    import base64
    def url(p):
        return "data:font/woff2;base64," + base64.b64encode(open(p, "rb").read()).decode()
    return "".join(f"@font-face{{font-family:'{name}';src:url('{url(p)}') format('woff2');font-weight:{w}}}" for w, p in files)


BRANDS = {
    "staffkin": {
        "fonts": font_face("Outfit", [(w, f"{SP}/staffkin/hub/07-editable-sources/fonts/outfit-latin-{w}-normal.woff2") for w in (400, 500, 600, 700)]),
        "head_font": "Outfit", "body_font": "Outfit",
        "bg": "#2E2A6B", "fg": "#FFFFFF", "accent": "#7B8CF5", "soft": "#C9CFF9", "frame": "#3B3780",
        "mark": open(f"{SP}/staffkin/hub/01-brand/marks-and-icons/staffkin-mark-white-peri.svg").read(),
        "word": "staffkin", "site": "staffkin.com", "button": "Try for free",
        "small": "No card needed · Made in Nova Scotia",
        "tags": "#smallbusiness #HRtips #CanadianBusiness #NovaScotia",
    },
    "keegix": {
        "fonts": font_face("Newsreader", [(500, f"{SP}/video-library/keegix/fonts/newsreader-latin-500-normal.woff2")])
                 + font_face("Archivo", [(w, f"{SP}/video-library/keegix/fonts/archivo-latin-{w}-normal.woff2") for w in (400, 700, 800)]),
        "head_font": "Newsreader", "body_font": "Archivo", "head_weight": 500,
        "bg": "#E3ECE9", "fg": "#15304A", "accent": "#F4C430", "button_fg": "#15304A", "soft": "#4E5C66", "frame": "#D3DCDA",
        "mark": open(f"{REPOS}/keegix/public/favicon.svg").read(),
        "word": "Keegix", "site": "keegix.com", "button": "Start free",
        "small": "Free for one property. No card needed to start.",
        "tags": "#vacationrental #shorttermrental #airbnbhost #NovaScotia",
    },
    "neatbookings": {
        "fonts": font_face("Satoshi", [(w, f"{REPOS}/neatbookings/src/fonts/satoshi-{w}.woff2") for w in (400, 500, 700)])
                 + font_face("Clash", [(w, f"{REPOS}/neatbookings/src/fonts/clash-display-{w}.woff2") for w in (500, 600)]),
        "head_font": "Clash", "body_font": "Satoshi",
        "bg": "#F3F6FD", "fg": "#141A2A", "accent": "#458CF4", "soft": "#3A4157", "frame": "#CBE3FF",
        "mark": open(f"{REPOS}/neatbookings/public/icon.svg").read(),
        "word": "neatbookings<span style='color:#458CF4'>.</span>", "site": "neatbookings.com", "button": "Start free",
        "small": "Solo is free for good. No trial, no card.",
        "tags": "#smallbusiness #booking #scheduling #NovaScotia",
    },
}


def page(b, body, transparent=False):
    bg = "transparent" if transparent else b["bg"]
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{b['fonts']}"
            f"html,body{{margin:0;width:1080px;height:1920px;background:{bg};color:{b['fg']};font-family:'{b['body_font']}';overflow:hidden}}"
            f"*{{box-sizing:border-box}}</style></head><body>{body}</body></html>")


def base_card(b, headline):
    # top 220 px, bottom 420 px and right 120 px stay clear of added text (platform buttons sit there)
    return page(b, f"""
<div style="position:absolute;left:64px;top:236px;font:600 26px '{b['body_font']}';color:{b['fg']};opacity:.85;
  border:2px solid {b['accent']};border-radius:999px;padding:6px 16px">AI voice</div>
<div style="position:absolute;left:64px;right:184px;top:320px;font:{b.get('head_weight', 700)} 70px/1.08 '{b['head_font']}';letter-spacing:-.5px">{H.escape(headline)}</div>
<div style="position:absolute;left:30px;top:640px;width:1020px;height:583px;border-radius:28px;background:{b['frame']}"></div>""")


def caption_card(b, text):
    return page(b, f"""<div style="position:absolute;left:64px;right:184px;top:1270px;font:600 54px/1.18 '{b['body_font']}';color:{b['fg']}">
<span style="background:{b['accent']}33;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:2px 10px;border-radius:10px">{H.escape(text)}</span></div>""", True)


def end_card(b, big):
    return page(b, f"""<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 140px 220px;text-align:center">
<div style="width:200px;height:200px">{b['mark'].replace('<svg', '<svg width="200" height="200"', 1)}</div>
<div style="font:600 44px '{b['head_font']}';margin-top:18px;opacity:.95">{b['word']}</div>
<div style="font:{b.get('head_weight', 700)} 76px/1.1 '{b['head_font']}';margin-top:70px;letter-spacing:-.5px">{H.escape(big)}</div>
<div style="margin-top:70px;background:{b['accent']};color:{b.get('button_fg', '#fff')};font:600 44px '{b['body_font']}';padding:24px 56px;border-radius:999px">{b['button']}</div>
<div style="font:600 46px '{b['body_font']}';margin-top:44px">{b['site']}</div>
<div style="font:400 32px '{b['body_font']}';margin-top:22px;color:{b['soft']}">{b['small']}</div>
</div>
<div style="position:absolute;left:64px;top:236px;font:600 26px '{b['body_font']}';opacity:.85;border:2px solid {b['accent']};border-radius:999px;padding:6px 16px">AI voice</div>""")


def render(cards):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(cards, f)
    subprocess.run(["node", os.path.join(HERE, "cards.js"), f.name], check=True)
    os.unlink(f.name)


def make(product, slug, pick, wav, root, out_dir, scripts_dir):
    b = BRANDS[product]
    meta = build.parse(os.path.join(scripts_dir, slug + ".md"))
    placed = build.place(meta, wav)
    rows = {r["n"]: r for r in meta["_rows"]}
    a, z = pick["rows"]
    t0 = rows[a]["start"]
    clip = [p for p in placed if a <= p["n"] <= z]
    t1 = max(rows[z]["end"], max(p["at"] + p["dur"] for p in clip) + 0.4)
    end = str(pick.get("end", ""))
    if "#" in end:  # borrow the end-card line from another script, e.g. "tour#13"
        o_slug, o_row = end.split("#")
        o_meta = build.parse(os.path.join(scripts_dir, o_slug + ".md"))
        end_p = [p for p in build.place(o_meta, wav) if p["n"] == int(o_row)][0]
    else:
        n_end = int(end) if end.isdigit() else max(p["n"] for p in placed)
        end_p = [p for p in placed if p["n"] == n_end][0]
    ed = max(4.0, end_p["dur"] + 1.4)
    clip_len = t1 - t0
    if clip_len + ed > 30:
        raise SystemExit(f"{slug}: {clip_len + ed:.1f}s is over 30 s; pick fewer rows")
    total = clip_len + ed
    video = os.path.join(root, meta["video"])
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"{slug}-social.mp4")
    with tempfile.TemporaryDirectory() as td:
        caps = [(p["at"] - t0, p["at"] - t0 + p["dur"] + 0.25, build.display(p["say"])) for p in clip]
        cards = [{"html": base_card(b, pick["headline"]), "out": f"{td}/base.png"},
                 {"html": end_card(b, build.display(end_p["say"]).replace(" " + b["site"] + ".", "").replace(" " + b["site"], "")), "out": f"{td}/end.png"}]
        for i, c in enumerate(caps):
            cards.append({"html": caption_card(b, c[2]), "out": f"{td}/cap{i}.png", "transparent": True})
        render(cards)
        # audio: clip lines + end line, ducked pad, -16 LUFS
        args = ["ffmpeg", "-v", "error", "-y"]; flt = []
        lines = [(p["wav"], p["at"] - t0) for p in clip] + [(end_p["wav"], clip_len + 0.5)]
        for i, (w, at) in enumerate(lines):
            args += ["-i", w]; flt.append(f"[{i}:a]aresample=48000,adelay={int(at * 1000)}:all=1[a{i}]")
        n = len(lines)
        flt.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{total:.3f}[v]")
        voice = f"{td}/voice.wav"
        subprocess.run(args + ["-filter_complex", ";".join(flt), "-map", "[v]", "-ac", "1", voice], check=True)
        pad = f"{td}/pad.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", build.PAD_SRC.format(d=total), "-af",
                        f"lowpass=f=900,afade=t=in:d=1,afade=t=out:st={total - 1.5:.2f}:d=1.5", pad], check=True)
        mixed = f"{td}/mixed.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pad, "-i", voice, "-filter_complex",
                        "[0:a]volume=0.35[m];[1:a]asplit=2[v1][v2];[m][v1]sidechaincompress=threshold=0.02:ratio=4:attack=20:release=400[d];"
                        "[d][v2]amix=inputs=2:normalize=0:weights='0.6 1'", mixed], check=True)
        m = build.loudness(mixed)
        norm = f"{td}/norm.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mixed, "-af",
                        f"loudnorm=I=-16:TP=-2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
                        f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.7:level=false", "-ar", "48000", norm], check=True)
        norm = top_up(norm, td)
        # picture
        inputs = ["-loop", "1", "-t", f"{total:.3f}", "-i", f"{td}/base.png",
                  "-ss", f"{t0:.3f}", "-t", f"{clip_len:.3f}", "-i", video,
                  "-loop", "1", "-t", f"{total:.3f}", "-i", f"{td}/end.png"]
        for i in range(len(caps)):
            inputs += ["-loop", "1", "-t", f"{total:.3f}", "-i", f"{td}/cap{i}.png"]
        inputs += ["-i", norm]
        f = [f"[1:v]scale=1000:-2,setpts=PTS-STARTPTS,fps=30,tpad=stop_mode=clone:stop_duration={ed + 1:.2f}[clip]",
             "[0:v][clip]overlay=40:650:shortest=0[v0]"]
        last = "v0"
        for i, (s, e, _) in enumerate(caps):
            e = min(e, clip_len)
            f.append(f"[{last}][{3 + i}:v]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[c{i}]"); last = f"c{i}"
        f.append(f"[{last}][2:v]overlay=0:0:enable='gte(t,{clip_len:.2f})',format=yuv420p,trim=0:{total:.3f}[out]")
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(f), "-map", "[out]",
                        "-map", f"{3 + len(caps)}:a", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-t", f"{total:.3f}",
                        "-movflags", "+faststart", out], check=True)
    # captions file and post draft
    srt = []
    allc = caps + [(clip_len + 0.5, clip_len + 0.5 + end_p["dur"] + 0.3, build.display(end_p["say"]))]
    for i, (s, e, t) in enumerate(allc, 1):
        srt += [str(i), f"{build.fmt(s, ',')} --> {build.fmt(e, ',')}", build.wrap(t), ""]
    open(out[:-4] + ".srt", "w").write("\n".join(srt))
    fin = build.loudness(out)
    open(out[:-4] + ".md", "w").write(f"""# {pick['headline']} (social cut-down)

**Status: draft, for Vatsal's approval. Not posted, not scheduled.**

- File: `{os.path.basename(out)}` (1080 × 1920, {total:.1f} s, {os.path.getsize(out) / 1e6:.1f} MB, {float(fin['input_i']):.1f} LUFS)
- From: `{slug}` ({meta.get('video')}), {build.fmt(t0, '.')[3:8]}–{build.fmt(t1, '.')[3:8]}, then the end card
- Voice: {meta.get('voice')} (AI). "AI voice" label on screen.
- Music: original synthesized pad, made with ffmpeg for this library (no licence needed), ducked under the voice
- Captions: burnt in; `{os.path.basename(out)[:-4]}.srt` for platforms that take a file

## Caption draft

{pick['post']}

{b['site']}

Voiceover is AI-generated.
{b['tags']}

**When posting:** turn on Meta's "AI info" label (Instagram and Facebook ask for it on AI voices).
""")
    print(slug, f"{total:.1f}s", os.path.getsize(out), fin["input_i"])


def top_up(wav, td, target=-16.0):
    """Peaky voices (am_puck) leave linear loudnorm short of the target: add the missing gain under the
    same limiter, a few passes at most, until within 0.5 dB."""
    for n in range(4):
        gain = target - float(build.loudness(wav)["input_i"])
        if gain < 0.5:
            break
        out = os.path.join(td, f"topped{n}.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", f"volume={gain:.2f}dB,alimiter=limit=0.7:level=false",
                        "-ar", "48000", out], check=True)
        wav = out
    return wav

if __name__ == "__main__":
    product, picks_file, *rest = sys.argv[1:]
    opt = {rest[i][2:]: rest[i + 1] for i in range(len(rest)) if rest[i].startswith("--")}
    only = [a for i, a in enumerate(rest) if not a.startswith("--") and (i == 0 or not rest[i - 1].startswith("--"))]
    picks = json.load(open(picks_file))
    scripts_dir = os.path.join(SP, "video-library", product, "scripts")
    for slug, pick in picks.items():
        if only and slug not in only:
            continue
        make(product, slug, pick, opt["wav"], opt["root"], opt["out"], scripts_dir)
