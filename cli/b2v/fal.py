"""Thin fal queue client: submit, poll, download, content-hash cache. Stdlib only."""
import hashlib
import json
import os
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

QUEUE = "https://queue.fal.run"
PRICING = "https://api.fal.ai/v1/models/pricing"


def _key() -> str:
    key = os.environ.get("FAL_KEY")
    if not key:
        raise SystemExit("FAL_KEY not set (load the project's .env.local)")
    return key


def _req(url: str, data: dict | None = None, method: str | None = None) -> dict:
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, method=method or ("POST" if body else "GET"))
    req.add_header("Authorization", f"Key {_key()}")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {url}: {e.read().decode()[:2000]}") from None


def cache_key(endpoint: str, args: dict) -> str:
    blob = json.dumps({"endpoint": endpoint, "args": args}, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


def is_cached(endpoint: str, args: dict, cache_dir: Path) -> bool:
    return (cache_dir / f"{cache_key(endpoint, args)}.json").exists()


def data_uri(path: Path) -> str:
    mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".mp3": "audio/mpeg"}[path.suffix.lower()]
    import base64
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def run(endpoint: str, args: dict, cache_dir: Path, poll: float = 3.0, log=print) -> dict:
    """Run an endpoint through the queue; returns the result JSON (cached on disk by input hash)."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    key = cache_key(endpoint, args)
    hit = cache_dir / f"{key}.json"
    if hit.exists():
        return json.loads(hit.read_text())["result"]
    sub = _req(f"{QUEUE}/{endpoint}", args)
    rid = sub["request_id"]
    status_url, response_url = sub["status_url"], sub["response_url"]
    log(f"[fal] {endpoint} queued {rid}")
    t0 = time.time()
    while True:
        st = _req(status_url)
        if st.get("status") == "COMPLETED":
            break
        time.sleep(poll)
    result = _req(response_url)
    if "detail" in result and not any(k in result for k in ("video", "images", "audio", "image")):
        raise RuntimeError(f"{endpoint} failed: {json.dumps(result)[:2000]}")
    hit.write_text(json.dumps({"endpoint": endpoint, "args": args, "request_id": rid,
                               "seconds": round(time.time() - t0, 1), "result": result}, indent=2))
    log(f"[fal] {endpoint} done in {time.time() - t0:.0f}s")
    return result


def download(url: str, dest: Path) -> Path:
    """Download unless dest already holds this exact url (tracked in a sidecar)."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    tag = dest.with_name(f".{dest.name}.src")
    if not (dest.exists() and tag.exists() and tag.read_text() == url):
        urllib.request.urlretrieve(url, dest)
        tag.write_text(url)
    return dest


STORAGE = "https://rest.alpha.fal.ai/storage/upload/initiate?storage_type=fal-cdn-v3"
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp",
        ".mp3": "audio/mpeg", ".wav": "audio/wav", ".mp4": "video/mp4", ".mov": "video/quicktime"}


_UPLOAD_LOCK = threading.Lock()


def upload(path: Path, cache_dir: Path) -> str:
    """Upload a local file to fal storage and return its URL (cached by file content).

    One lock for the whole lookup-upload-record: parallel jobs share references, and a racy index re-uploads
    the same file under a new URL, which changes every cache key that uses it.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    index = cache_dir / "uploads.json"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with _UPLOAD_LOCK:
        seen = json.loads(index.read_text()) if index.exists() else {}
        if digest in seen:
            return seen[digest]
        mime = MIME.get(path.suffix.lower(), "application/octet-stream")
        init = _req(STORAGE, {"content_type": mime, "file_name": path.name})
        put = urllib.request.Request(init["upload_url"], data=path.read_bytes(), method="PUT")
        put.add_header("Content-Type", mime)
        with urllib.request.urlopen(put, timeout=300):
            pass
        seen[digest] = init["file_url"]
        index.write_text(json.dumps(seen, indent=2))
        return init["file_url"]
