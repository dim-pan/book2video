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


def run(p: Project, name: str = "film", burn: bool = True, hyperframes: bool = False, render: bool = False) -> dict:
    script = p.read("script.json")
    order = [(sc, sh_) for sc in script["scenes"] for sh_ in sc["shots"]]
    have = [(sc, s) for sc, s in order if p.path(f"clips/{s['id']}.mp4").exists()]
    if not have:
        raise SystemExit("no clips yet: shoot first (clips/<shot id>.mp4)")
    missing = [s["id"] for _, s in order if not p.path(f"clips/{s['id']}.mp4").exists()]
    first = probe(p.path(f"clips/{have[0][1]['id']}.mp4"))
    w, h = first["width"], first["height"]
    seg_dir = p.path("out/segments")
    seg_dir.mkdir(parents=True, exist_ok=True)

    t, srt, chapters, segs, timing, last_scene = 0.0, [], [], [], [], None
    for sc, s in have:
        clip = p.path(f"clips/{s['id']}.mp4")
        info = probe(clip)
        seg = seg_dir / f"{s['id']}.mp4"
        vf = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,fps=24,format=yuv420p"
        silence = ["-f", "lavfi", "-t", f"{info['duration']:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        enc = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-ar", "48000", "-ac", "2",
               "-t", f"{info['duration']:.3f}", str(seg)]
        nar = p.path(f"audio/{s['id']}.mp3")
        if s.get("narration") and nar.exists():
            ms = int(NARRATION_DELAY * 1000)
            bg = "[0:a]" if info["audio"] else "[2:a]"
            fc = (f"[0:v]{vf}[v];{bg}aresample=48000,volume={DUCK}[bg];[1:a]adelay={ms}|{ms},aresample=48000[nar];"
                  f"[bg][nar]amix=inputs=2:duration=first:normalize=0[a]")
            sh("-i", str(clip), "-i", str(nar), *([] if info["audio"] else silence), "-filter_complex", fc,
               "-map", "[v]", "-map", "[a]", *enc)
            nd = probe(nar)["duration"]
            srt += _cards(t + NARRATION_DELAY, t + NARRATION_DELAY + nd, s["narration"])
        else:
            sh("-i", str(clip), *([] if info["audio"] else silence), "-vf", vf, "-map", "0:v",
               "-map", "0:a" if info["audio"] else "1:a", *enc)
            if s.get("dialogue"):
                a, b = _dialogue_window(p, s["id"], info["duration"])
                srt += _cards(t + a, t + b, s["dialogue"])
        if sc["id"] != last_scene:
            chapters.append((t, sc.get("title", sc["id"])))
            last_scene = sc["id"]
        d = probe(seg)["duration"]
        segs.append(seg)
        timing.append((seg, t, d))
        t += d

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
           "captions": "burned in" if burn and srt else "none", "subtitles": str(srt_file),
           "chapters": str(p.path("out/chapters.txt"))}
    if hyperframes:
        from . import hyperframes as hf
        out.update(hf.build(p, name, timing, chapters, srt, w, h, render=render))
    return out
