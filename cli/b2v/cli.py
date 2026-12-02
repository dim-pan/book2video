"""b2v: the mechanical half of book2video. The agent (following the book2video skill) decides everything creative;
this CLI only calls fal with caching and a hard budget, moves files, and cuts the film. Every command prints JSON.
"""
import argparse
import json
import math
import sys
from pathlib import Path

from . import cut, fal, ingest, run
from .media import cut_times, last_frame, probe, sheet
from .project import H3_PER_S, Project

TIERS = {"low": "480P", "standard": "768P", "high": "1080P"}


def _out(obj) -> None:
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def cmd_init(a):
    root = Path(a.dir).expanduser()
    root.mkdir(parents=True, exist_ok=True)
    f = root / "project.json"
    if f.exists():
        raise SystemExit(f"{f} already exists")
    cfg = {"title": a.title, "author": a.author or "", "mode": a.mode, "runtime_min": a.runtime, "style": a.style,
           "resolution": "768P", "aspect_ratio": "16:9", "budget_usd": None,
           "source": {"gutenberg_id": a.gutenberg, "file": a.file}}
    f.write_text(json.dumps(cfg, indent=2))
    _out({"project": str(root.resolve()), **cfg})


def _quote(p: Project) -> dict:
    script = p.read("script.json", default={})
    bible = p.read("bible.json", default={})
    shots = [s for sc in script.get("scenes", []) for s in sc.get("shots", [])]
    secs = sum(float(s.get("duration", 0)) for s in shots) or p.cfg.get("runtime_min", 10) * 60
    refs = sum(len(bible.get(k, [])) for k in ("characters", "extras", "locations")) or 8
    chars = sum(len(s.get("narration") or "") for s in shots) + 600
    other = refs * 0.05 + chars / 1000 * 0.08
    redo = p.cfg.get("redo_allowance", 0.25)
    tiers = {}
    for name, res in TIERS.items():
        video = secs * H3_PER_S[res]
        total = video * (1 + redo) + other
        tiers[name] = {"resolution": res, "video_usd": round(video, 2), "redo_usd": round(video * redo, 2),
                       "other_usd": round(other, 2), "total_usd": round(total, 2)}
    return {"seconds_of_video": round(secs, 1), "from": "script.json" if shots else "target runtime",
            "tiers": tiers, "spent_usd": p.spent, "budget_usd": p.budget, "resolution": p.cfg.get("resolution")}


def cmd_quote(a):
    p = Project.find(a.project)
    q = _quote(p)
    if a.set or a.budget is not None:
        kv = {}
        if a.set:
            kv["resolution"] = TIERS[a.set]
            t = q["tiers"][a.set]
            kv["budget_usd"] = math.ceil((t["total_usd"] - t["other_usd"] + max(t["other_usd"], p.spent)) / 5) * 5
        if a.budget is not None:
            kv["budget_usd"] = a.budget
        p.set(**kv)
        q.update({"set": kv})
    _out(q)


def cmd_run(a):
    p = Project.find(a.project)
    if a.batch:
        res = run.batch(p, run.load_jobs(Path(a.batch)), workers=a.workers)
        _out(res)
        sys.exit(1 if res["failed"] else 0)
    args = json.loads(Path(a.args).read_text()) if a.args and Path(a.args).exists() else json.loads(a.args or "{}")
    res = run.one(p, {"endpoint": a.endpoint, "args": args, "save": a.save})
    _out(res)
    sys.exit(0 if res["ok"] else 1)


def cmd_upload(a):
    p = Project.find(a.project)
    _out({"url": fal.upload(p.path(a.file), p.cache)})


def cmd_frames(a):
    p = Project.find(a.project)
    clip = p.path(a.clip)
    out = {}
    if a.last:
        out["last"] = str(last_frame(clip, p.path(a.last)))
    if a.strip:
        dur = probe(clip)["duration"]
        times = [float(x) for x in a.at.split(",")] if a.at else []
        cuts = cut_times(clip) if a.cuts else []
        if a.cuts:
            out["cuts"] = cuts
            times += [0.05] + [t for c in cuts for t in (c - 0.1, c + 0.05)] + [dur - 0.1]
        if not times:
            times = [dur * (i + 0.5) / a.n for i in range(a.n)]
        refs = [p.path(r) for r in a.with_refs.split(",")] if a.with_refs else []
        out["sheet"] = str(sheet(clip, p.path(a.strip), sorted(set(round(t, 3) for t in times)), refs))
        out["times"] = sorted(set(round(t, 3) for t in times))
    _out(out or {"error": "give --last and/or --strip"})


def cmd_cut(a):
    p = Project.find(a.project)
    _out(cut.run(p, a.name, burn=not a.no_captions, hyperframes=a.hyperframes, render=a.render,
                    animatic=a.animatic, cards=not a.no_cards))


def cmd_status(a):
    p = Project.find(a.project)
    script = p.read("script.json", default={})
    shots = [s["id"] for sc in script.get("scenes", []) for s in sc.get("shots", [])]
    have = [s for s in shots if p.path(f"clips/{s}.mp4").exists()]
    _out({"project": str(p.root), "title": p.cfg.get("title"), "resolution": p.cfg.get("resolution"),
          "spent_usd": p.spent, "budget_usd": p.budget, "shots": len(shots), "clips": len(have),
          "missing": [s for s in shots if s not in have],
          "film": str(p.path("out/film.mp4")) if p.path("out/film.mp4").exists() else None})


def main(argv=None):
    ap = argparse.ArgumentParser(prog="b2v", description=__doc__)
    ap.add_argument("--project", "-p", help="project folder (default: nearest project.json at or above cwd)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="create a project folder with project.json")
    s.add_argument("dir")
    s.add_argument("--title", required=True)
    s.add_argument("--author")
    s.add_argument("--mode", choices=["summary", "full"], default="summary")
    s.add_argument("--runtime", type=float, default=10, help="target minutes (summary mode)")
    s.add_argument("--gutenberg", type=int)
    s.add_argument("--file")
    s.add_argument("--style", default="photoreal", help="look of the film; presets in the skill's references/styles.md")
    s.set_defaults(fn=cmd_init)

    s = sub.add_parser("ingest", help="fetch a public-domain text into source.txt and book.json")
    s.add_argument("--gutenberg", type=int)
    s.add_argument("--file")
    s.set_defaults(fn=lambda a: _out(ingest.run(Project.find(a.project), a.gutenberg, a.file)))

    s = sub.add_parser("quote", help="price low/standard/high; --set <tier> locks resolution and budget")
    s.add_argument("--set", choices=list(TIERS))
    s.add_argument("--budget", type=float, help="set the budget cap in USD (only with the user's OK)")
    s.set_defaults(fn=cmd_quote)

    s = sub.add_parser("run", help="call a fal endpoint (cached, budgeted); @file and @last:clip args upload")
    s.add_argument("endpoint", nargs="?")
    s.add_argument("--args", help="JSON string or path to a JSON file")
    s.add_argument("--save", help="project-relative path for the output (.mp4/.png/.mp3, or .json for raw result)")
    s.add_argument("--batch", help="JSONL of {endpoint, args, save, seq}; same seq runs in order")
    s.add_argument("--workers", type=int, default=4)
    s.set_defaults(fn=cmd_run)

    s = sub.add_parser("upload", help="upload a local file to fal storage, print its URL")
    s.add_argument("file")
    s.set_defaults(fn=cmd_upload)

    s = sub.add_parser("frames", help="grab the last frame and/or a frame strip from a clip")
    s.add_argument("clip")
    s.add_argument("--last")
    s.add_argument("--strip", help="write a contact sheet here")
    s.add_argument("--n", type=int, default=4, help="evenly spaced frames (when no --at/--cuts)")
    s.add_argument("--at", help="comma-separated seconds to grab, e.g. 0.5,2.1,4")
    s.add_argument("--cuts", action="store_true", help="grab the first/last frame and both sides of every internal cut")
    s.add_argument("--with", dest="with_refs", help="comma-separated reference images to put first on the sheet")
    s.set_defaults(fn=cmd_frames)

    s = sub.add_parser("cut", help="join clips into out/film.mp4 with narration, captions and chapters")
    s.add_argument("--name", default="film")
    s.add_argument("--no-captions", action="store_true")
    s.add_argument("--hyperframes", action="store_true", help="also write an editable HyperFrames edit to out/hyperframes/")
    s.add_argument("--no-cards", action="store_true", help="no scene-title card over each scene's first shot")
    s.add_argument("--animatic", action="store_true", help="stand a labelled still in for every shot not shot yet")
    s.add_argument("--render", action="store_true", help="render the HyperFrames edit (needs Node 22+)")
    s.set_defaults(fn=cmd_cut)

    sub.add_parser("status", help="spend, budget, shots and clips").set_defaults(fn=cmd_status)

    a = ap.parse_args(argv)
    try:
        a.fn(a)
    except RuntimeError as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
