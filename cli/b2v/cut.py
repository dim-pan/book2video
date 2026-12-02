"""`b2v cut`: join the shots into the film.

Reads script.json for the order, scene titles, narration and dialogue. Expects clips/<shot>.mp4, narration audio at
audio/<shot>.mp3 for narration shots, and optionally clips/<shot>.transcript.json (a fal-ai/whisper result) to time
dialogue captions. Captions always use the script's words, never the transcript's.
"""
import re

from .media import probe, sh
from .project import Project

NARRATION_DELAY = 0.3   # s before the narrator starts
DUCK = 0.35             # clip audio level under narration
CAPTION_WORDS = 12      # max words per caption card
CAPTION_STYLE = ("FontName=Helvetica,FontSize=15,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
                 "BackColour=&H80000000,BorderStyle=1,Outline=0.8,Shadow=0.3,MarginV=28,Alignment=2")


def _cards(start: float, end: float, text: str) -> list[tuple[float, float, str]]:
    """Split a line into caption cards of <= CAPTION_WORDS words, never across a sentence, timed by word share."""
    words = text.split()
    if not words or end <= start:
        return []
    chunks = []
    for sent in re.split(r"(?<=[.!?])\s+", text.strip()):
        w = sent.split()
        if not w:
            continue
        size = -(-len(w) // -(-len(w) // CAPTION_WORDS))
        chunks += [w[i:i + size] for i in range(0, len(w), size)]
    out, t, per = [], start, (end - start) / len(words)
    for ch in chunks:
        out.append((t, t + per * len(ch), " ".join(ch)))
        t += per * len(ch)
    return out


def _ts(t: float, srt: bool = True) -> str:
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    if srt:
        return f"{int(h):02}:{int(m):02}:{int(s):02},{int((s % 1) * 1000):03}"
    return f"{int(h)}:{int(m):02}:{int(s):02}" if h else f"{int(m):02}:{int(s):02}"


def _dialogue_window(p: Project, shot_id: str, dur: float) -> tuple[float, float]:
    tr = p.path(f"clips/{shot_id}.transcript.json")
    if tr.exists():
        chunks = [c for c in p.read(f"clips/{shot_id}.transcript.json").get("chunks", []) if c.get("timestamp")]
        if chunks:
            return chunks[0]["timestamp"][0], chunks[-1]["timestamp"][1] or dur - 0.3
    return 0.5, dur - 0.3


FONT = "/System/Library/Fonts/Helvetica.ttc"
CARD_FONTS = ["/System/Library/Fonts/Supplemental/Georgia.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", FONT]


def _card(p: Project, sc: dict, h: int) -> str:
    """drawtext filter: the scene title, faded in and out over the first seconds of its first shot."""
    from pathlib import Path
    txt = p.path(f"out/cards/{sc['id']}.txt")
    txt.parent.mkdir(parents=True, exist_ok=True)
    txt.write_text(sc.get("card") or sc["title"])
    font = next((f for f in CARD_FONTS if Path(f).exists()), None)
    alpha = "if(lt(t,0.3),0,if(lt(t,0.9),(t-0.3)/0.6,if(lt(t,3.4),1,if(lt(t,4),(4-t)/0.6,0))))"
    return (f"drawtext={'fontfile=' + font + ':' if font else ''}textfile='{txt}':x=(w-tw)/2:y=h*0.12:"
            f"fontsize={h // 16}:fontcolor=white:alpha='{alpha}':shadowcolor=black@0.7:shadowx=2:shadowy=2")


def _placeholder(p: Project, s: dict, w: int, h: int):
    """A still for a shot not shot yet: its first reference (or plate), labelled, for the shot's duration."""
    out = p.path(f"out/placeholders/{s['id']}.mp4")
    out.parent.mkdir(parents=True, exist_ok=True)
    refs = [p.path(f"refs/{r}.png") for r in s.get("in_frame", []) + s.get("plates", [])]
    img = next((r for r in refs if r.exists()), None)
    src = ["-loop", "1", "-i", str(img)] if img else ["-f", "lavfi", "-i", f"color=c=black:s={w}x{h}"]
    label = f"{s['id']}  not shot yet".replace(":", "\\:")
    vf = (f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,"
          f"drawtext=fontfile={FONT}:text='{label}':x=24:y=24:fontsize={h // 30}:fontcolor=white:box=1:boxcolor=black@0.55")
    sh(*src, "-t", f"{s.get('duration', 5)}", "-vf", vf, "-r", "24", "-pix_fmt", "yuv420p", "-an", str(out))
    return out


def run(p: Project, name: str = "film", burn: bool = True, hyperframes: bool = False, render: bool = False,
        animatic: bool = False, cards: bool = True) -> dict:
    script = p.read("script.json")
    order = [(sc, sh_) for sc in script["scenes"] for sh_ in sc["shots"]]
    shot = {s["id"]: p.path(f"clips/{s['id']}.mp4") for _, s in order}
    have = order if animatic else [(sc, s) for sc, s in order if shot[s["id"]].exists()]
    if not have:
        raise SystemExit("no clips yet: shoot first (clips/<shot id>.mp4)")
    missing = [s["id"] for _, s in order if not p.path(f"clips/{s['id']}.mp4").exists()]
    real = [shot[s["id"]] for _, s in order if shot[s["id"]].exists()]
    first = probe(real[0]) if real else {"width": 1280, "height": 720}
    w, h = first["width"], first["height"]
    if animatic:
        for _, s in order:
            if not shot[s["id"]].exists():
                shot[s["id"]] = _placeholder(p, s, w, h)
    seg_dir = p.path("out/segments")
    seg_dir.mkdir(parents=True, exist_ok=True)

    # Narration lives on the film's timeline: a line may run on over the next shots (montages).
    infos = [probe(shot[s["id"]]) for _, s in have]
    starts, acc = [], 0.0
    for info in infos:
        starts.append(acc)
        acc += info["duration"]
    events, overlaps = [], []
    for (sc, s), t0 in zip(have, starts):
        nar = p.path(f"audio/{s['id']}.mp3")
        if s.get("narration") and nar.exists():
            a = t0 + NARRATION_DELAY
            if events and a < events[-1][1] + events[-1][2]:
                overlaps.append(s["id"])
            events.append((nar, a, probe(nar)["duration"]))
    track = p.path("out/narration.wav")
    if events:
        ins = [x for nar, _, _ in events for x in ("-i", str(nar))]
        fc = "".join(f"[{k}:a]aresample=48000,adelay={int(a * 1000)}|{int(a * 1000)}[n{k}];"
                     for k, (_, a, _) in enumerate(events))
        fc += "".join(f"[n{k}]" for k in range(len(events)))
        fc += f"amix=inputs={len(events)}:duration=longest:normalize=0,apad=whole_dur={acc:.3f}[a]"
        sh(*ins, "-filter_complex", fc, "-map", "[a]", "-ac", "2", "-t", f"{acc:.3f}", str(track))

    t, srt, chapters, segs, timing, last_scene = 0.0, [], [], [], [], None
    for (sc, s), info, t0 in zip(have, infos, starts):
        clip = shot[s["id"]]
        seg = seg_dir / f"{s['id']}.mp4"
        d = info["duration"]
        vf = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,fps=24,format=yuv420p"
        if cards and sc["id"] != last_scene and sc.get("title"):
            vf += "," + _card(p, sc, h)
        silence = ["-f", "lavfi", "-t", f"{d:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        enc = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-ar", "48000", "-ac", "2",
               "-t", f"{d:.3f}", str(seg)]
        # narration spans that fall inside this shot, relative to its start
        spans = [(max(a, t0) - t0, min(a + nd, t0 + d) - t0) for _, a, nd in events if a < t0 + d and a + nd > t0]
        if spans:
            bg = "[0:a]" if info["audio"] else "[2:a]"
            duck = "+".join(f"between(t,{x:.2f},{y + 0.2:.2f})" for x, y in spans)
            cv = s.get("clip_volume", 1.0)
            fc = (f"[0:v]{vf}[v];{bg}aresample=48000,volume={cv}[cv];[cv]volume={DUCK}:enable='{duck}'[bg];"
                  f"[1:a]aresample=48000[nar];"
                  f"[bg][nar]amix=inputs=2:duration=first:normalize=0[a]")
            sh("-i", str(clip), "-ss", f"{t0:.3f}", "-t", f"{d:.3f}", "-i", str(track),
               *([] if info["audio"] else silence), "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *enc)
        else:
            sh("-i", str(clip), *([] if info["audio"] else silence), "-vf", vf, "-af", f"volume={s.get('clip_volume', 1.0)}",
               "-map", "0:v", "-map", "0:a" if info["audio"] else "1:a", *enc)
        nar = p.path(f"audio/{s['id']}.mp3")
        if s.get("narration") and nar.exists():
            srt += _cards(t0 + NARRATION_DELAY, t0 + NARRATION_DELAY + probe(nar)["duration"], s["narration"])
        if s.get("dialogue"):
            a, b = _dialogue_window(p, s["id"], d)
            srt += _cards(t0 + a, t0 + b, s["dialogue"])
        if sc["id"] != last_scene:
            chapters.append((t0, sc.get("title", sc["id"])))
            last_scene = sc["id"]
        segs.append(seg)
        timing.append((seg, t0, d))
    t = acc

    listing = p.path("out/segments.txt")
    listing.write_text("".join(f"file '{x}'\n" for x in segs))
    meta = p.path("out/chapters.ffmeta")
    body = [";FFMETADATA1", f"title={p.cfg.get('title', '')}"]
    for k, (start, title) in enumerate(chapters):
        end = chapters[k + 1][0] if k + 1 < len(chapters) else t
        body += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(start * 1000)}", f"END={int(end * 1000)}", f"title={title}"]
    meta.write_text("\n".join(body) + "\n")
    film = p.path(f"out/{name}.mp4")
    raw = p.path(f"out/{name}.nocaptions.mp4")
    sh("-f", "concat", "-safe", "0", "-i", str(listing), "-i", str(meta), "-map_metadata", "1", "-map_chapters", "1",
       "-c", "copy", "-movflags", "+faststart", str(raw))

    srt_file = p.path(f"out/{name}.srt")
    srt_file.write_text("".join(f"{i}\n{_ts(a)} --> {_ts(b)}\n{txt}\n\n" for i, (a, b, txt) in enumerate(sorted(srt), 1)))
    if burn and srt:
        sub = str(srt_file).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
        sh("-i", str(raw), "-vf", f"subtitles='{sub}':force_style='{CAPTION_STYLE}'", "-map", "0:v", "-map", "0:a",
           "-map_metadata", "0", "-map_chapters", "0", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
           "-c:a", "copy", "-movflags", "+faststart", str(film))
    else:
        raw.replace(film)
    p.path("out/chapters.txt").write_text("".join(f"{_ts(a, srt=False)} {title}\n" for a, title in chapters))
    out = {"film": str(film), "minutes": round(t / 60, 2), "shots": len(segs), "missing_shots": missing,
           "captions": "burned in" if burn and srt else "none", "narration_overlaps": overlaps, "subtitles": str(srt_file),
           "chapters": str(p.path("out/chapters.txt"))}
    if hyperframes:
        from . import hyperframes as hf
        out.update(hf.build(p, name, timing, chapters, srt, w, h, render=render))
    return out
