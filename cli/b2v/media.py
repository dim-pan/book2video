"""ffmpeg/ffprobe helpers."""
import json
import subprocess
from pathlib import Path


def sh(*args: str) -> None:
    Path(args[-1]).parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"ffmpeg failed: {r.stderr[-1500:]}")


def probe(path: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                          "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), {})
    return {"duration": float(d["format"]["duration"]), "width": v.get("width"), "height": v.get("height"),
            "audio": any(s.get("codec_type") == "audio" for s in d.get("streams", []))}


def last_frame(clip: Path, out: Path) -> Path:
    sh("-sseof", "-0.1", "-i", str(clip), "-frames:v", "1", "-q:v", "2", str(out))
    return out


def contact(clip: Path, out: Path, n: int = 4, width: int = 480) -> Path:
    dur = probe(clip)["duration"]
    times = [dur * (i + 0.5) / n for i in range(n)]
    inputs = []
    for t in times:
        inputs += ["-ss", f"{t:.2f}", "-i", str(clip)]
    chains = ";".join(f"[{i}:v]trim=end_frame=1,scale={width}:-2[f{i}]" for i in range(n))
    sh(*inputs, "-filter_complex", f"{chains};{''.join(f'[f{i}]' for i in range(n))}hstack=inputs={n}",
       "-frames:v", "1", "-q:v", "3", str(out))
    return out
