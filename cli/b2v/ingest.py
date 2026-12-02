"""Fetch a public-domain text (Gutenberg id or local file), strip boilerplate, split into chapters."""
import json
import re
import urllib.request
from pathlib import Path

from .project import Project

MIRRORS = ["https://www.gutenberg.org/cache/epub/{id}/pg{id}.txt",
           "https://gutenberg.pglaf.org/cache/epub/{id}/pg{id}.txt",
           "https://www.gutenberg.org/ebooks/{id}.txt.utf-8"]
START = re.compile(r"\*\*\* ?START OF (THE|THIS) PROJECT GUTENBERG.*?\*\*\*", re.I)
END = re.compile(r"\*\*\* ?END OF (THE|THIS) PROJECT GUTENBERG", re.I)
HEADING = re.compile(
    r"^(?:(?i:chapter|book|part|canto|act)\s+[\dIVXLCDM]+\b.{0,70}|[IVXLC]{1,7}\.\s+[A-Z][A-Za-z ,'-]{2,60})$")


def fetch(gid: int) -> str:
    errors = []
    for url in MIRRORS:
        try:
            req = urllib.request.Request(url.format(id=gid), headers={"User-Agent": "b2v/0.1"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception as e:  # the main site rate-limits; fall through to mirrors
            errors.append(f"{url.format(id=gid)}: {e}")
    raise RuntimeError("could not fetch Gutenberg text:\n" + "\n".join(errors))


def clean(text: str) -> str:
    text = text.replace("\r\n", "\n")
    m = START.search(text)
    if m:
        text = text[m.end():]
    m = END.search(text)
    if m:
        text = text[:m.start()]
    return text.strip()


def split(text: str) -> list[dict]:
    lines = text.split("\n")
    marks = [i for i, ln in enumerate(lines) if HEADING.match(ln.strip())]
    # drop table-of-contents hits: headings with almost no text before the next heading
    marks = [m for k, m in enumerate(marks)
             if len("".join(lines[m + 1:(marks[k + 1] if k + 1 < len(marks) else len(lines))]).strip()) > 400]
    # a heading that appears again later was a cross-reference or contents line: keep the last occurrence
    last = {lines[m].strip().lower(): m for m in marks}
    marks = [m for m in marks if last[lines[m].strip().lower()] == m]
    if not marks:
        return [{"n": 1, "title": "Full text", "text": text}]
    chapters = []
    front = "\n".join(lines[:marks[0]]).strip()
    if len(front) > 400:
        chapters.append({"n": 0, "title": "Front matter", "text": front})
    for k, m in enumerate(marks):
        end = marks[k + 1] if k + 1 < len(marks) else len(lines)
        body = "\n".join(lines[m + 1:end]).strip()
        chapters.append({"n": k + 1, "title": lines[m].strip(), "text": body})
    return chapters


def chunk(text: str, words: int = 5000) -> list[dict]:
    """Fallback when headings can't be found: even chunks of about `words` words, cut at paragraph breaks."""
    out, cur, n = [], [], 0
    for para in text.split("\n\n"):
        cur.append(para)
        n += len(para.split())
        if n >= words:
            out.append({"n": len(out) + 1, "title": f"Part {len(out) + 1}", "text": "\n\n".join(cur)})
            cur, n = [], 0
    if cur:
        out.append({"n": len(out) + 1, "title": f"Part {len(out) + 1}", "text": "\n\n".join(cur)})
    return out


def run(p: Project, gutenberg: int | None = None, file: str | None = None) -> dict:
    src = p.cfg.get("source", {})
    gid, path = gutenberg or src.get("gutenberg_id"), file or src.get("file")
    if gid:
        raw = fetch(int(gid))
    elif path:
        raw = Path(path).expanduser().read_text()
    else:
        raise SystemExit("give --gutenberg ID or --file PATH (public-domain texts only)")
    raw = raw.replace("\r\n", "\n")
    p.path("source.txt").write_text(raw)
    text = clean(raw)
    chapters = split(text)
    if len(chapters) < 3 or max(len(c["text"].split()) for c in chapters) > 25000:
        chapters = chunk(text)  # headings missing or useless: fall back to even parts
    book = {"title": p.cfg.get("title", ""), "author": p.cfg.get("author", ""), "chapters": chapters,
            "words": sum(len(c["text"].split()) for c in chapters)}
    p.path("book.json").write_text(json.dumps(book, indent=1, ensure_ascii=False))
    return {"chapters": len(chapters), "words": book["words"],
            "titles": [c["title"] for c in chapters][:60]}
