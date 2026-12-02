"""ffmpeg/ffprobe helpers."""
import json
import re
import shutil
import subprocess
import tempfile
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


def cut_times(clip: Path, threshold: float = 0.3) -> list[float]:
    """Times of the model's own edits inside a clip (scene changes)."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(clip), "-vf", f"select='gt(scene,{threshold})',showinfo",
                        "-f", "null", "-"], capture_output=True, text=True)
    return [round(float(m), 3) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]


def sheet(clip: Path, out: Path, times: list[float], refs: list[Path] = (), cols: int = 4,
          tile_w: int = 480, tile_h: int = 270) -> Path:
    """A contact sheet: reference images first (letterboxed), then frames at the given times, `cols` per row."""
    tmp = Path(tempfile.mkdtemp(prefix="b2v-sheet-"))
    box = (f"scale={tile_w}:{tile_h}:force_original_aspect_ratio=decrease,"
           f"pad={tile_w}:{tile_h}:(ow-iw)/2:(oh-ih)/2:color=0x0D0A14")
    k = 0
    for r in refs:
        sh("-i", str(r), "-vf", box, "-frames:v", "1", "-q:v", "3", str(tmp / f"t{k:03d}.jpg"))
        k += 1
    dur = probe(clip)["duration"]
    for t in times:
        t = min(max(t, 0.0), max(dur - 0.05, 0.0))
        sh("-ss", f"{t:.3f}", "-i", str(clip), "-vf", box, "-frames:v", "1", "-q:v", "3", str(tmp / f"t{k:03d}.jpg"))
        k += 1
    cols = min(cols, k)
    rows = -(-k // cols)
    inputs, chains, cells = [], [], []
    for i in range(k):
        inputs += ["-i", str(tmp / f"t{i:03d}.jpg")]
        chains.append(f"[{i}:v]format=yuv420p,setsar=1[c{i}]")
        cells.append(f"[c{i}]")
    for i in range(k, rows * cols):  # blank cells to fill the last row
        chains.append(f"color=c=0x0D0A14:s={tile_w}x{tile_h}:d=1,format=yuv420p,setsar=1[c{i}]")
        cells.append(f"[c{i}]")
    row_out = []
    for r in range(rows):
        row = cells[r * cols:(r + 1) * cols]
        if len(row) == 1:
            chains.append(f"{row[0]}null[r{r}]")
        else:
            chains.append(f"{''.join(row)}hstack=inputs={len(row)}[r{r}]")
        row_out.append(f"[r{r}]")
    final = f"{row_out[0]}null[o]" if rows == 1 else f"{''.join(row_out)}vstack=inputs={rows}[o]"
    sh(*inputs, "-filter_complex", ";".join(chains + [final]), "-map", "[o]", "-frames:v", "1", "-q:v", "3", str(out))
    shutil.rmtree(tmp, ignore_errors=True)
    return out
