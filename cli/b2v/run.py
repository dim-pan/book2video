"""`b2v run`: call any fal model with caching, local-file refs, saving, and a hard budget.

Args may point at local files: "@refs/odysseus.png" uploads the file; "@last:clips/s01_01.mp4" uploads that clip's
last frame (for chaining shots). Paths are relative to the project folder.
A batch is a JSONL file of {"endpoint", "args", "save", "seq"}: jobs with the same seq run in order (a scene with
chained shots), different seqs run in parallel.
"""
import json
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import fal
from .media import last_frame
from .project import Project, estimate

MEDIA_KEYS = ("video", "image", "audio", "audio_file", "images")


def resolve(p: Project, value):
    """Replace @file and @last:clip references with uploaded URLs, recursively."""
    if isinstance(value, dict):
        return {k: resolve(p, v) for k, v in value.items()}
    if isinstance(value, list):
        return [resolve(p, v) for v in value]
    if isinstance(value, str) and value.startswith("@"):
        if value.startswith("@last:"):
            clip = p.path(value[6:])
            if not clip.exists():
                raise SystemExit(f"{value}: clip not found (shoot the previous shot first)")
            frame = last_frame(clip, p.path(".cache/frames") / f"{clip.stem}.last.jpg")
            return fal.upload(frame, p.cache)
        f = p.path(value[1:])
        if not f.exists():
            raise SystemExit(f"{value}: file not found")
        return fal.upload(f, p.cache)
    return value


def media_url(result: dict) -> str | None:
    for k in MEDIA_KEYS:
        v = result.get(k)
        if isinstance(v, list) and v:
            v = v[0]
        if isinstance(v, dict) and v.get("url"):
            return v["url"]
    return None


def _save(p: Project, rel: str, result: dict) -> str:
    dest = p.path(rel)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.suffix == ".json":
        dest.write_text(json.dumps(result, indent=2, ensure_ascii=False))
        return rel
    url = media_url(result)
    if not url:
        raise RuntimeError(f"no media in result to save to {rel}: {json.dumps(result)[:400]}")
    tag = dest.with_name(f".{dest.name}.src")
    if dest.exists() and not (tag.exists() and tag.read_text() == url):
        n = 1
        while dest.with_name(f"{dest.stem}.take{n}{dest.suffix}").exists():
            n += 1
        shutil.move(dest, dest.with_name(f"{dest.stem}.take{n}{dest.suffix}"))  # keep earlier takes
    fal.download(url, dest)
    meta = {k: v for k, v in result.items() if k not in MEDIA_KEYS}
    meta["url"] = url
    dest.with_suffix(dest.suffix + ".json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    return rel


def _log(*a):
    print(*a, file=sys.stderr)


def one(p: Project, job: dict, log=_log) -> dict:
    endpoint, save = job["endpoint"], job.get("save")
    try:
        args = resolve(p, job.get("args", {}))
        cached = fal.is_cached(endpoint, args, p.cache)
        cost = 0.0 if cached else estimate(endpoint, args)
        if not cached:
            p.check_budget(cost)
        result = fal.run(endpoint, args, p.cache, log=log)
        if not cached:
            p.spend(f"{endpoint} -> {save or '-'}", cost)
        out = {"endpoint": endpoint, "ok": True, "cached": cached, "usd": round(cost, 4)}
        if save:
            out["saved"] = _save(p, save, result)
        else:
            out["result"] = result
        return out
    except SystemExit as e:
        return {"endpoint": endpoint, "save": save, "ok": False, "error": str(e)}
    except RuntimeError as e:
        return {"endpoint": endpoint, "save": save, "ok": False, "error": str(e)[:1500]}


def batch(p: Project, jobs: list[dict], workers: int = 4) -> dict:
    # price the whole batch up front so a budget overrun stops it before anything is spent
    todo = 0.0
    for j in jobs:
        try:
            todo += estimate(j["endpoint"], j.get("args", {}))
        except Exception:
            pass
    if p.budget is not None and p.spent + todo > p.budget:
        _log(json.dumps({"warning": f"batch could cost up to ${todo:.2f} uncached; spent ${p.spent:.2f} of "
                          f"${p.budget}. Cached jobs are free, over-budget jobs will be refused one by one."}))
    groups: dict[str, list[dict]] = {}
    for j in jobs:
        groups.setdefault(str(j.get("seq", id(j))), []).append(j)

    def run_group(group):
        return [one(p, j) for j in group]

    with ThreadPoolExecutor(workers) as ex:
        results = [r for g in ex.map(run_group, groups.values()) for r in g]
    failed = [r for r in results if not r["ok"]]
    return {"jobs": len(results), "failed": len(failed), "spent_usd": p.spent, "budget_usd": p.budget,
            "results": results}


def load_jobs(path: Path) -> list[dict]:
    lines = [ln for ln in path.read_text().splitlines() if ln.strip() and not ln.lstrip().startswith("//")]
    return [json.loads(ln) for ln in lines]
