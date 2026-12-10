#!/usr/bin/env python3
"""Turn narration scripts into voiced videos.

  build.py jobs  <script.md>... > jobs.json        # Kokoro lines still needed (feed to kaggle_tts.py)
  build.py mix   <script.md>... --wav DIR --out DIR # place lines, mix, add audio (-c:v copy), write .srt/.vtt
  build.py fit   <script.md>... --wav DIR           # only report how each line fits its window

Script format (Markdown): a few "- Key: value" lines, then a table
  | # | Start | End | On screen | Say |
Times are m:ss(.s) or seconds. "Say" may use {display::spoken} for words the voice should
read differently from the caption, e.g. {staffkin.com::Staffkin dot com}.

Keys read here: Video (path to the silent original), Output (path of the voiced file),
Voice (e.g. "Kokoro v1.0 af_heart, speed 0.95"), Music (none | pad | original: keep the video's own track, ducked), Fit (strict | loose).
"""
import hashlib, json, os, re, subprocess, sys, tempfile

PAD_SRC = ("aevalsrc='(0.10*sin(2*PI*220*t)+0.08*sin(2*PI*277.18*t)+0.07*sin(2*PI*329.63*t)"
           "+0.05*sin(2*PI*415.3*t)+0.04*sin(2*PI*110*t))*(0.65+0.35*sin(2*PI*0.08*t))':s=48000:d={d}")
GAP = 0.2      # silence kept between two lines
LEAD = 0.15    # a line starts this long after its caption appears


def tsec(s):
    s = s.strip()
    if ":" in s:
        m, x = s.split(":", 1)
        return int(m) * 60 + float(x)
    return float(s)


def spoken(say):
    return re.sub(r"\{([^}]*?)::([^}]*)\}", r"\2", say).strip()


def display(say):
    return re.sub(r"\{([^}]*?)::([^}]*)\}", r"\1", say).strip()


def parse(path):
    meta, rows = {}, []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^- \*?\*?([A-Za-z ]+?)\*?\*?:\s*(.+)$", line.strip())
        if m and not rows:
            meta[m.group(1).strip().lower()] = m.group(2).strip()
        if line.startswith("|"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 5 and re.match(r"^\d+$", c[0]):
                rows.append({"n": int(c[0]), "start": tsec(c[1]), "end": tsec(c[2]), "screen": c[3], "say": c[4]})
    v = meta.get("voice", "")
    voice = re.search(r"\b([abfehijpz][fm]_[a-z]+)\b", v)
    speed = re.search(r"speed\s*([0-9.]+)", v)
    meta["_voice"] = voice.group(1) if voice else "af_heart"
    meta["_speed"] = float(speed.group(1)) if speed else 1.0
    root = os.path.dirname(os.path.abspath(path))
    for k in ("video", "output"):
        if k in meta:
            meta[k] = meta[k].strip("`")
    meta["_rows"] = [r for r in rows if spoken(r["say"]) and spoken(r["say"]) != "—"]
    return meta


def line_id(meta, text):
    return hashlib.sha1(f"{meta['_voice']}|{meta['_speed']}|{text}".encode()).hexdigest()[:16]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


def place(meta, wav):
    """Start each line just after its caption appears, never on top of the previous line."""
    out, t_prev = [], 0.0
    rows = meta["_rows"]
    for i, r in enumerate(rows):
        p = os.path.join(wav, line_id(meta, spoken(r["say"])) + ".wav")
        d = dur(p)
        t = max(r["start"] + LEAD, t_prev + GAP if t_prev else 0)
        limit = r["end"] if meta.get("fit", "loose") == "strict" else (
            rows[i + 1]["end"] - 0.6 if i + 1 < len(rows) else r["end"])
        out.append({**r, "wav": p, "at": round(t, 2), "dur": round(d, 2), "over": round(t + d - r["end"], 2),
                    "over_limit": round(t + d - limit, 2)})
        t_prev = t + d
    return out


def fmt(t, sep):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)) % 1000:03d}"


def wrap(text, width=42):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    if len(lines) > 2:  # balance into two lines
        half = len(text) // 2; k = text.rfind(" ", 0, half + 8)
        lines = [text[:k].strip(), text[k:].strip()]
    return "\n".join(lines)


def captions(placed, base):
    srt, vtt = [], ["WEBVTT", ""]
    for i, p in enumerate(placed, 1):
        a, b = p["at"], p["at"] + p["dur"] + 0.2
        txt = wrap(display(p["say"]))
        srt += [str(i), f"{fmt(a, ',')} --> {fmt(b, ',')}", txt, ""]
        vtt += [f"{fmt(a, '.')} --> {fmt(b, '.')}", txt, ""]
    open(base + ".srt", "w", encoding="utf-8").write("\n".join(srt))
    open(base + ".vtt", "w", encoding="utf-8").write("\n".join(vtt))


def loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    return j


def mix(meta, placed, out_mp4, base_dir):
    video = os.path.join(base_dir, meta["video"]) if not os.path.isabs(meta["video"]) else meta["video"]
    vd = dur(video)
    with tempfile.TemporaryDirectory() as td:
        args, flt = ["ffmpeg", "-v", "error", "-y"], []
        for i, p in enumerate(placed):
            args += ["-i", p["wav"]]
            flt.append(f"[{i}:a]aresample=48000,adelay={int(p['at'] * 1000)}:all=1[a{i}]")
        n = len(placed)
        flt.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{vd:.3f}[voice]")
        voice = os.path.join(td, "voice.wav")
        subprocess.run(args + ["-filter_complex", ";".join(flt), "-map", "[voice]", "-ac", "1", voice], check=True)
        src = voice
        music = meta.get("music", "none").lower()
        if music.startswith("pad") or music.startswith("original"):
            pad = os.path.join(td, "pad.wav")
            if music.startswith("original"):
                # the video's own music track (already licensed with the video), mono, ducked the same way
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-map", "0:a:0", "-ac", "1", "-ar", "48000",
                                "-af", f"apad,atrim=0:{vd:.3f}", pad], check=True)
            else:
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", PAD_SRC.format(d=vd),
                                "-af", f"lowpass=f=900,afade=t=in:d=1.5,afade=t=out:st={max(vd - 2, 0):.2f}:d=2", pad], check=True)
            mixed = os.path.join(td, "mixed.wav")
            # music under the voice: ducked by a sidechain, so it sits at about 20–30% while she speaks
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pad, "-i", voice, "-filter_complex",
                            "[0:a]volume=0.35[m];[1:a]asplit=2[v1][v2];[m][v1]sidechaincompress=threshold=0.02:ratio=4:attack=20:release=400[d];"
                            "[d][v2]amix=inputs=2:normalize=0:weights='0.6 1'", mixed], check=True)
            src = mixed
        m = loudness(src)
        norm = os.path.join(td, "norm.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                        f"loudnorm=I=-16:TP=-2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.7:level=false",
                        "-ar", "48000", norm], check=True)
        os.makedirs(os.path.dirname(out_mp4) or ".", exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", norm, "-map", "0:v:0", "-map", "1:a:0",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", meta.get("audio bitrate", "64k"), "-ac", "1",
                        "-t", f"{vd:.3f}", "-movflags", "+faststart", out_mp4], check=True)
    f = loudness(out_mp4)
    return {"lufs": float(f["input_i"]), "true_peak": float(f["input_tp"]), "size": os.path.getsize(out_mp4),
            "video_seconds": round(vd, 2)}


def main():
    cmd, *rest = sys.argv[1:]
    scripts = [a for a in rest if a.endswith(".md")]
    opt = dict(zip(rest[::2], rest[1::2])) if False else {}
    for i, a in enumerate(rest):
        if a.startswith("--"):
            opt[a[2:]] = rest[i + 1]
    if cmd == "jobs":
        jobs, seen = [], set()
        for s in scripts:
            m = parse(s)
            for r in m["_rows"]:
                t = spoken(r["say"]); i = line_id(m, t)
                if i not in seen:
                    seen.add(i); jobs.append({"id": i, "text": t, "voice": m["_voice"], "speed": m["_speed"],
                                 "lang": {"f": "fr-fr", "b": "en-gb"}.get(m["_voice"][0], "en-us")})
        json.dump(jobs, sys.stdout, indent=1)
        return
    report = {}
    for s in scripts:
        m = parse(s)
        placed = place(m, opt["wav"])
        bad = [p for p in placed if p["over_limit"] > 0.05 or (m.get("fit") == "strict" and p["over"] > 0.05)]
        last_end = max(p["at"] + p["dur"] for p in placed)
        root = opt.get("root", os.getcwd())
        vpath = m["video"] if os.path.isabs(m["video"]) else os.path.join(root, m["video"])
        if os.path.exists(vpath) and last_end > dur(vpath) - 0.3:
            bad.append({"n": "end", "over": round(last_end - dur(vpath), 2), "over_limit": 0})
        info = {"lines": len(placed), "overflows": [(p["n"], p["over"], p["over_limit"]) for p in bad],
                "speech_end": round(last_end, 2)}
        if cmd == "mix":
            base_dir = opt.get("root", os.getcwd())
            out = m["output"] if os.path.isabs(m["output"]) else os.path.join(base_dir, m["output"])
            info.update(mix(m, placed, out, base_dir))
            captions(placed, os.path.splitext(out)[0])
            cap_dir = opt.get("captions")
            if cap_dir:  # a copy of the captions next to the script, for the library
                os.makedirs(cap_dir, exist_ok=True)
                captions(placed, os.path.join(cap_dir, os.path.splitext(os.path.basename(s))[0]))
            info["placed"] = [{"n": p["n"], "at": p["at"], "dur": p["dur"]} for p in placed]
        report[os.path.basename(s)] = info
        print(os.path.basename(s), json.dumps({k: v for k, v in info.items() if k != "placed"}), flush=True)
    if opt.get("report"):
        old = json.load(open(opt["report"])) if os.path.exists(opt["report"]) else {}
        old.update(report)
        json.dump(old, open(opt["report"], "w"), indent=1)


if __name__ == "__main__":
    main()
