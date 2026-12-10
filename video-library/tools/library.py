#!/usr/bin/env python3
"""Write video-library/VIDEO-LIBRARY.md: every video across the repos, grouped by product.

usage: python3 tools/library.py   (run from video-library/, with the product repos checked out next to Social-posts)

Reads inventory.json (every .mp4 found in the repos: path, length, size, audio, md5), the scripts in
<product>/scripts/, the build reports, the social drafts in <product>/social/ and, where the repos are
there, the help articles that play each video. Videos with the same md5 are one row ("also at").
Anything without a script gets its status from RULES below, with the reason.
"""
import glob, json, os, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # video-library/
SP = os.path.dirname(HERE)
REPOS = os.path.dirname(SP)
PRODUCTS = ["staffkin", "neatbookings", "keegix", "waypoint", "jj"]
NAMES = {"staffkin": "Staffkin", "neatbookings": "NeatBookings", "keegix": "Keegix", "waypoint": "Waypoint", "jj": "JJ (Jay Jalaram Pumps)"}
KOKORO = "Kokoro v1.0 (kokoro-onnx) · {v} · Apache 2.0"
SITE = {"staffkin-tutorials": "", "staffkin": "staffkin.com", "neatbookings": "neatbookings.com", "waypoint-site": "waypointns.ca", "keegix": "keegix.com"}

# (repo, path regex, product, type, voiceover status, voice, social, note). First match wins.
ELEVEN = "ElevenLabs Eleven v4, {v} (november-2026/reels/CAPTIONS.md)"
NOV = {"21_": ("waypoint", "Chris"), "12_": ("staffkin", "Lauren"), "23_": ("keegix", "Brian"), "24_": ("keegix", "Jessica"), "25_": ("waypoint", "Chris")}
RULES = [
    ("keegix", r"^public/media/porch\.mp4$", "keegix", "background loop", "skip", "", "n/a",
     "Skipped: an 8-second muted background loop behind the homepage hero, with no message to narrate. Keegix has no other video on its site, so no /videos page."),
    ("waypoint-site", r"^public/media/(bookings|invoicing|missed-calls)-reel\.mp4$", "waypoint", "marketing reel", "done-before", "not recorded", "the reel is the post",
     "Earlier voiced copy (first person, \"I build\"). Replaced on the site by the third-person -vo copy made here from the silent original (waypoint/reels R2–R4)."),
    ("waypoint-site", r"^public/media/waypoint-reel\.mp4$", "waypoint", "marketing reel", "done-before", "not recorded", "the reel is the post",
     "Broken: the file in git stops after 5 of 21.5 seconds. Replaced on the site by waypoint-reel-vo.mp4 (R1, voiced here)."),
    ("Social-posts", r"^0[1-6]_.*_v2\.mp4$", "keegix", "marketing reel", "done-before", "not recorded (keegix/reels-edit-guide.md)", "the reel is the post",
     "Edited with music and voice; scheduled in Postiz (keegix/social-plan-and-schedule.md)."),
    ("Social-posts", r"^generated/2026-12-reels/(\w+)-", None, "marketing reel", "done-before", "not recorded", "the reel is the post", "December reels, voiced when made."),
    ("Social-posts", r"^november-2026/reels/(\d\d_)", None, "marketing reel", "done-before", "eleven", "the reel is the post",
     "Voiced Oct 28 after the Qwen3 versions sounded distorted; \"AI voice\" label on screen."),
    ("Social-posts", r"^jj/", "jj", "marketing reel", "skip", "", "n/a",
     "Skipped: JJ isn't one of the products in this handoff, and its voiceover is Hinglish with a male voice (jj/BRAND-BIBLE.md), so it needs its own pass."),
    ("Social-posts", r"^keegix/photos/video-", "keegix", "b-roll", "skip", "", "n/a", "Skipped: 8-second b-roll clip (raw footage for edits), nothing to narrate."),
    ("Social-posts", r"^staffkin/video/H-(06|10)_", "staffkin", "marketing reel", "done-before", "not recorded", "the reel is the post", "Voiced edit of the silent hiring reel."),
    ("Social-posts", r"^staffkin/video/H-(01|MOTION)_", "staffkin", "marketing reel", "skip", "", "the reel is the post",
     "Skipped by design: music only (staffkin/hub/06-docs/staffkin-video-editor-brief.md: voice-over on every video except H-01 and H-MOTION)."),
    ("Social-posts", r"(H-01_pov|01-reel-pov)", "staffkin", "marketing reel (silent original)", "skip", "", "n/a",
     "Silent original of H-01, which is music only by design (editor brief). Edited version: staffkin/video/H-01_Tue-06-Oct.mp4."),
    ("Social-posts", r"(H-MOTION_staffkin|staffkin-reel-1080x1920)", "staffkin", "marketing reel (silent original)", "skip", "", "n/a",
     "Silent original of H-MOTION, which is music only by design (editor brief). Edited version: staffkin/video/H-MOTION_Tue-10-Nov.mp4."),
    ("Social-posts", r"(H-06_scoring|06-reel-scoring)", "staffkin", "marketing reel (silent original)", "voiced-copy", "", "n/a", "Voiced copy: staffkin/video/H-06_Thu-22-Oct.mp4."),
    ("Social-posts", r"(H-10_first-job|10-reel-first-job)", "staffkin", "marketing reel (silent original)", "voiced-copy", "", "n/a", "Voiced copy: staffkin/video/H-10_Thu-05-Nov.mp4."),
    ("Social-posts", r"^staffkin/hr-agent/video/HA\d\d_", "staffkin", "marketing reel", "done-before", "not recorded", "the reel is the post", "Voiced Hollis post."),
    ("Social-posts", r"HR-00_meet-your-hr-agent", "staffkin", "marketing reel (silent original)", "skip", "", "n/a",
     "Superseded by HA16 (the same animation, renamed to Hollis), which is voiced here."),
    ("Social-posts", r"hr-agent-vertical-silent/.*HR-0(\d)_", "staffkin", "marketing reel (silent original)", "voiced-copy", "", "n/a", "hr"),
    ("Social-posts", r"^waypoint/ops-ad/screens/", "waypoint", "source footage", "skip", "", "n/a", "Skipped: raw screen recording used inside the ops ad, not a video of its own."),
    ("Social-posts", r"^waypoint/reels-no-audio/concept-suite/(S\d\d)", "waypoint", "marketing reel (silent original)", "voiced-copy", "", "n/a", "cs"),
    ("Social-posts", r"^waypoint/reels-with-audio/concept-suite/(S\d\d)", "waypoint", "marketing reel (music only)", "voiced-copy", "", "n/a", "cs"),
    ("Social-posts", r"^waypoint/reels-voiceover/concept-suite/(bella|michael)/", "waypoint", "marketing reel", "done-before",
     "Kokoro v1.0 · af_bella / am_michael · Apache 2.0 (waypoint/reels-voiceover/concept-suite/README.md)", "the reel is the post", "Concept suite, voiced in both series voices."),
]
HR = {"1": "HA12 (your job is people)", "2": "HA02 (probation ends Friday)", "3": "HA06 (every HR date)", "4": "HA01 (works overnight)",
      "5": "HA13 (every province)", "6": "HA08 (last day sorted)", "7": "HA14 (burnout)", "8": "HA15 (wording and law)"}


def fmt_len(s):
    s = round(s)
    return f"{s // 60}:{s % 60:02d}"


def mb(n):
    return f"{n / 1e6:.1f} MB" if n >= 1e6 else f"{n / 1e3:.0f} KB"


def meta_of(path):
    m, title = {}, ""
    for line in open(path):
        if line.startswith("# ") and not title:
            title = line[2:].strip()
        mm = re.match(r"- ([A-Za-z ]+): (.*)", line)
        if mm:
            m[mm.group(1).strip().lower()] = mm.group(2).strip()
    return title, m


def voice_of(m):
    v = m.get("voice", "")
    mm = re.match(r"Kokoro v1\.0 (\w+), speed ([\d.]+)", v)
    return KOKORO.format(v=f"{mm.group(1)} at {mm.group(2)}") if mm else v


def help_usage():
    use = {}
    st = os.path.join(REPOS, "staffkin-tutorials", "help", "a")
    for f in glob.glob(os.path.join(st, "*.html")):
        for v in set(re.findall(r"deliverables/([a-z0-9-]+)-vo\.mp4", open(f).read())):
            use.setdefault(("staffkin-tutorials", f"deliverables/{v}.mp4"), []).append(f"staffkin-tutorials help/a/{os.path.basename(f)}")
    nb = os.path.join(REPOS, "neatbookings", "content", "help")
    for f in sorted(glob.glob(os.path.join(nb, "*", "*.md")) + glob.glob(os.path.join(nb, "fr", "*", "*.md"))):
        mm = re.search(r"^video:\s*([a-z0-9-]+)", open(f).read(), re.M)
        if mm:
            cat, slug = f.split(os.sep)[-2], os.path.basename(f)[:-3]
            fr = "/fr" if os.sep + "fr" + os.sep in f[len(nb):] else ""
            use.setdefault(("neatbookings", f"public/help/videos/{mm.group(1)}.mp4"), []).append(f"neatbookings.com{fr}/help/{cat}/{slug}")
    return use


def main():
    inv = json.load(open(os.path.join(HERE, "inventory.json")))
    by_md5 = {}
    for v in inv:
        by_md5.setdefault(v["md5"], []).append(v)
    scripts = {}
    for p in PRODUCTS:
        rep = {}
        for r in glob.glob(os.path.join(HERE, p, "build-report.json")):
            rep = json.load(open(r))
        for s in sorted(glob.glob(os.path.join(HERE, p, "scripts", "*.md"))):
            title, m = meta_of(s)
            if "video" in m:
                scripts[m["video"]] = (p, s, title, m, rep.get(os.path.basename(s), {}))
    usage = help_usage()
    rows = {p: [] for p in PRODUCTS}
    seen = set()
    for v in inv:
        if v["md5"] in seen:
            continue
        seen.add(v["md5"])
        group = by_md5[v["md5"]]
        # the copy with a script (or in a product repo) leads the row
        lead = next((g for g in group if g["path"] in scripts), None) or next((g for g in group if g["repo"] != "Social-posts"), group[0])
        also = [f"{g['repo']}:{g['path']}" for g in group if g is not lead]
        row = {"repo": lead["repo"] + (f" (branch `{lead['branch']}`)" if lead.get("branch") else ""), "path": lead["path"],
               "len": fmt_len(lead["dur"]), "also": also, "size": lead["size"]}
        if lead["path"] in scripts:
            p, s, title, m, rep = scripts[lead["path"]]
            slug = os.path.basename(s)[:-3]
            social = glob.glob(os.path.join(HERE, p, "social", f"{slug}-social.mp4"))
            twin = re.search(r"\[(video-[a-z0-9-]+)\]", m.get("source", "")) if slug.startswith("help-") else None
            if twin and not social and glob.glob(os.path.join(HERE, p, "social", f"{twin.group(1)}-social.mp4")):
                social, slug_social = True, twin.group(1)
            else:
                slug_social = slug
            used = m.get("used on", "")
            if (lead["repo"], lead["path"]) in usage:
                arts = usage[(lead["repo"], lead["path"])]
                used = (", ".join(arts[:2]) + (f" (+{len(arts) - 2} more)" if len(arts) > 2 else "")) + (
                    " · help/videos.html" if lead["repo"] == "staffkin-tutorials" else " · /help/videos")
            if not used and lead["path"].startswith("deliverables/social/"):
                used = "social (Staffkin), a draft voiced copy for approval"
            out = m.get("output", "")
            of = os.path.join(REPOS, lead["repo"], out)
            n = os.path.getsize(of) if out and os.path.exists(of) else rep.get("size")
            size = f" ({mb(n)})" if n else ""
            qa = rep.get("qa", {})
            qa_ok = "" if not qa else (" · speech check OK" if qa.get("ok", True) else " · speech check: see report")
            row.update(product=p, title=title, type=m.get("type", ""), used=used or "—",
                       script=f"[{slug}]({p}/scripts/{slug}.md)", status=f"[x] `{os.path.basename(out)}`{size}{qa_ok}",
                       voice=voice_of(m),
                       social=(f"draft, for approval: [{slug_social}-social]({p}/social/{slug_social}-social.md)" + (" (same tutorial, one draft for both)" if slug_social != slug else "") if social else
                               ("the voiced reel is the draft (AI voice label on screen), for approval" if "reel" in m.get("type", "") or lead["path"].endswith(("30s.mp4", "9x16.mp4")) or "YOUTUBE" in lead["path"] or "16x9" in lead["path"] and "HA16" in lead["path"] else "n/a (not a tutorial)")),
                       note="")
        else:
            rule = next((r for r in RULES if r[0] == lead["repo"] and re.search(r[1], lead["path"])), None)
            if not rule:
                rule = (lead["repo"], "", "waypoint" if "waypoint" in lead["path"] else "staffkin", "video", "todo", "", "", "No rule yet")
            _, rx, product, typ, st, voice, social, note = rule
            mm = re.search(rx, lead["path"])
            if product is None:
                product = (NOV[mm.group(1)][0] if mm.group(1) in NOV else mm.group(1))
            if voice == "eleven":
                voice = ELEVEN.format(v=NOV[mm.group(1)][1])
            if note == "hr":
                note = f"Voiced copy: staffkin/hr-agent/video/{HR[mm.group(1)]}."
            if note == "cs":
                note = f"Voiced copies: waypoint/reels-voiceover/concept-suite/bella/{mm.group(1)}_… and michael/{mm.group(1)}_…"
            title = re.sub(r"[_-]+", " ", os.path.splitext(os.path.basename(lead["path"]))[0]).strip()
            status = {"done-before": "[x] already voiced", "voiced-copy": "[x] voiced copy exists", "skip": "skipped", "todo": "[ ]"}[st]
            row.update(product=product, title=title, type=typ, used="—", script="—", status=status, voice=voice or "—",
                       social=social, note=note)
        rows[row["product"]].append(row)

    order = {"tutorial": 0, "overview": 1, "overview (demo)": 1}
    L = ["# Video library", "",
         "Every video across vk1311/staffkin-tutorials, staffkin, neatbookings, keegix, waypoint-site and Social-posts, grouped by product.",
         "Made by `tools/library.py` from `inventory.json`, the scripts, the build reports and the social folder. Run it again after a change.", "",
         "**How to read it**", "",
         "- **Voiceover:** `[x] file (size)` was voiced in this library: a `-vo.mp4` next to the silent original, which is kept. "
         "`[x] already voiced` was voiced before. `[x] voiced copy exists` is a silent original whose voiced version is named in the notes. "
         "`skipped` says why.",
         "- **Voice:** engine, voice and licence. Kokoro v1.0 (82M) is Apache 2.0; it was run with kokoro-onnx in a private Kaggle notebook "
         "(GPU, with a CPU fallback when the GPU queue stalled), and the notebook and its output were deleted after each batch.",
         "- **Captions:** each voiced file has `.srt` and `.vtt` next to it (copies in `<product>/captions/`). The burnt-in captions are unchanged.",
         "- **Loudness:** about −16 LUFS, true peak under −1 dBTP. Music, where there is any, is an original pad synthesized with ffmpeg for this library (no licence needed), ducked under the voice. Tutorials have no music.",
         "- **Branches:** some videos are only on a product branch that hasn't merged yet (shown next to the repo). Their voiced copies are on that repo's `voiceover` branch.",
         "- **Speech check:** every voiced file was transcribed back with faster-whisper and matched line by line to its script.",
         "- **Social:** cut-downs are drafts for Vatsal to approve. Nothing was posted or scheduled. Each caption draft reminds him to turn on Meta's AI label.",
         "- **Same voice:** Staffkin and NeatBookings use af_heart (see `neatbookings/VOICE.md`; the one French NeatBookings video uses ff_siwis), Waypoint af_bella in the third person, Keegix am_puck.", ""]
    counts = []
    for p in PRODUCTS:
        rs = sorted(rows[p], key=lambda r: (order.get(r["type"], 2), r["repo"], r["path"]))
        if not rs:
            continue
        new = sum(1 for r in rs if r["status"].startswith("[x] `"))
        social = sum(1 for r in rs if r["social"].startswith("draft"))
        counts.append(f"| {NAMES[p]} | {len(rs)} | {new} | {sum(1 for r in rs if r['status'].startswith('[x] a') or r['status'].startswith('[x] v'))} | "
                      f"{sum(1 for r in rs if r['status'] == 'skipped')} | {sum(1 for r in rs if r['status'] == '[ ]')} | {social} |")
    L += ["## Summary", "", "| Product | Videos (unique) | Voiced here | Already voiced / voiced copy exists | Skipped | Open | Social drafts |",
          "|---|---|---|---|---|---|---|"] + counts + [""]
    for p in PRODUCTS:
        rs = sorted(rows[p], key=lambda r: (order.get(r["type"], 2), r["repo"], r["path"]))
        if not rs:
            continue
        L += [f"## {NAMES[p]}", "", "| Title | Type | Length | File | Used on | Script | Voiceover | Voice | Social cut-down | Notes |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for r in rs:
            f = f"{r['repo']}: `{r['path']}`" + (f"<br>also at {', '.join('`' + a + '`' for a in r['also'])}" if r["also"] else "")
            cell = lambda x: str(x).replace("|", "\\|")
            L.append("| " + " | ".join(cell(x) for x in [r["title"], r["type"], r["len"], f, r["used"], r["script"], r["status"], r["voice"], r["social"], r["note"]]) + " |")
        L.append("")
    open(os.path.join(HERE, "VIDEO-LIBRARY.md"), "w").write("\n".join(L))
    print("\n".join(counts))


if __name__ == "__main__":
    main()
