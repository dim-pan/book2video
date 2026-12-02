"""Optional HyperFrames edit of the film: opening title card, chapter cards, styled captions.

Writes a HyperFrames project to out/hyperframes/ (open it in HyperFrames Studio to tweak) and can render it with
`npx hyperframes render`. Needs Node 22+ and Chrome; the plain ffmpeg assemble stays the default.
"""
import html
import json
import shutil
import subprocess
from pathlib import Path

from .project import Project

HF_VERSION = "0.10.8"   # pinned so a project re-renders identically
INTRO = 3.0             # seconds of opening title card before the film
CHAPTER_HOLD = 2.6      # seconds a chapter card stays over the first shot of a scene

STYLE = """
      :root { --ground: #0D0A14; --ink: #F5F3FA; --muted: #8E86A3; --accent: #A78BFA; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: __W__px; height: __H__px; overflow: hidden; background: var(--ground); }
      #root { position: relative; width: __W__px; height: __H__px; overflow: hidden; background: var(--ground); }
      .shot { position: absolute; left: 0; top: 0; width: __W__px; height: __H__px; object-fit: cover; z-index: 1; }
      #intro { z-index: 6; } #chapters { z-index: 4; } #captions { z-index: 5; }
"""

INTRO_TPL = """<template>
  <style>
    #root { position: absolute; inset: 0; background: #0D0A14; overflow: hidden; }
    #in-title { position: absolute; left: 8%; bottom: 47%; width: 84%; margin: 0; font: 600 __TSIZE__px/1.04 Outfit, sans-serif;
                letter-spacing: -0.035em; color: #F5F3FA; }
    #in-title .w { display: inline-block; }
    #in-by { position: absolute; left: 8.3%; top: 57%; margin: 0; font: 500 calc(__H__px * 0.034)/1 Inter, sans-serif; color: #A78BFA; }
  </style>
  <div id="root" data-composition-id="intro" data-width="__W__" data-height="__H__">
    <h1 id="in-title">__TITLE__</h1>
    <p id="in-by">__BY__</p>
  </div>
  <script>
    (function () {
      const tl = gsap.timeline({ paused: true });
      tl.fromTo("#in-title .w", { opacity: 0.25, filter: "blur(4px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2, stagger: 0.08, ease: "power4.out" }, 0);
      tl.fromTo("#in-by", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, 0.75);
      tl.to(["#in-title .w", "#in-by"], { opacity: 0, filter: "blur(8px)", duration: 0.2, ease: "power3.in" }, __OUT__);
      window.__timelines["intro"] = tl;
    })();
  </script>
</template>
"""

CAPTIONS_TPL = """<template>
  <style>
    #root { position: absolute; inset: 0; }
    .cap { position: absolute; left: 0; right: 0; bottom: 7%; display: flex; justify-content: center; }
    .cap span { max-width: 78%; padding: 10px 22px 12px; border-radius: 12px; background: rgba(13,10,20,0.62);
                font: 600 calc(__H__px * 0.036)/1.3 Inter, sans-serif; color: #F5F3FA; text-align: center; }
  </style>
  <div id="root" data-composition-id="captions" data-width="__W__" data-height="__H__">
__CAPS__
  </div>
  <script>
    (function () {
      const tl = gsap.timeline({ paused: true });
      document.querySelectorAll(".cap").forEach((el) => {
        const at = parseFloat(el.dataset.start);
        tl.fromTo(el.querySelector("span"), { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "power2.out" }, at);
      });
      window.__timelines["captions"] = tl;
    })();
  </script>
</template>
"""

CHAPTERS_TPL = """<template>
  <style>
    #root { position: absolute; inset: 0; }
    .chap { position: absolute; inset: 0; }
    .chap .bar { position: absolute; left: 6%; bottom: 17%; display: flex; flex-direction: column; gap: 10px; }
    .chap .no { font: 600 calc(__H__px * 0.026)/1 Inter, sans-serif; color: #A78BFA; letter-spacing: 0.04em; }
    .chap .nm { font: 600 calc(__H__px * 0.075)/1.02 Outfit, sans-serif; letter-spacing: -0.03em; color: #F5F3FA;
                text-shadow: 0 4px 30px rgba(0,0,0,0.6); white-space: nowrap; }
  </style>
  <div id="root" data-composition-id="chapters" data-width="__W__" data-height="__H__">
__CHAPS__
  </div>
  <script>
    (function () {
      const tl = gsap.timeline({ paused: true });
__CHAPTWEENS__
      window.__timelines["chapters"] = tl;
    })();
  </script>
</template>
"""

INDEX_TPL = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=__W__, height=__H__" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>__STYLE__    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="__W__" data-height="__H__">
      <div id="intro" data-composition-id="intro" data-composition-src="compositions/intro.html" data-start="0" data-duration="__INTRO__" data-track-index="1" data-track-kind="graphics" data-width="__W__" data-height="__H__"></div>
__SHOTS__
      <div id="chapters" data-composition-id="chapters" data-composition-src="compositions/chapters.html" data-start="__INTRO__" data-duration="__FILM__" data-track-index="2" data-track-kind="graphics" data-width="__W__" data-height="__H__"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="__INTRO__" data-duration="__FILM__" data-track-index="3" data-track-kind="captions" data-width="__W__" data-height="__H__"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
"""


def _fill(tpl: str, **kw) -> str:
    for k, v in kw.items():
        tpl = tpl.replace(f"__{k}__", str(v))
    return tpl


def _words(text: str) -> str:
    return " ".join(f'<span class="w">{html.escape(w)}</span>' for w in text.split())


def build(p: Project, name: str, segs: list[tuple[Path, float, float]], chapters: list[tuple[float, str]],
          srt: list[tuple[float, float, str]], width: int, height: int, render: bool = False) -> dict:
    root = p.path("out/hyperframes")
    (root / "compositions").mkdir(parents=True, exist_ok=True)
    (root / "assets").mkdir(parents=True, exist_ok=True)
    film_len = segs[-1][1] + segs[-1][2]
    total = INTRO + film_len

    shots = []
    for i, (seg, start, dur) in enumerate(segs):
        dst = root / "assets" / seg.name
        if not dst.exists() or dst.stat().st_mtime < seg.stat().st_mtime:
            shutil.copy2(seg, dst)
        shots.append(f'      <video id="s{i:03d}" class="clip shot" src="assets/{seg.name}" data-start="{INTRO + start:.3f}" '
                     f'data-duration="{dur:.3f}" data-track-index="{i % 2}" data-has-audio="true" playsinline></video>')

    chaps, tweens = [], []
    for k, (start, title) in enumerate(chapters):
        cid = f"ch{k:02d}"
        chaps.append(f'    <div id="{cid}" class="clip chap" data-start="{start:.3f}" data-duration="{CHAPTER_HOLD}" '
                     f'data-track-index="2"><div class="bar"><span class="no">Chapter {k + 1}</span>'
                     f'<span class="nm">{html.escape(title)}</span></div></div>')
        at = start
        tweens.append(f'      tl.fromTo("#{cid} .bar", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }}, {at + 0.15:.3f});')
        tweens.append(f'      tl.to("#{cid} .bar", {{ opacity: 0, duration: 0.25, ease: "power3.in" }}, {at + CHAPTER_HOLD - 0.35:.3f});')

    caps = "\n".join(
        f'    <div id="cp{i:04d}" class="clip cap" data-start="{a:.3f}" data-duration="{max(0.3, b - a):.3f}" '
        f'data-track-index="0"><span>{html.escape(txt)}</span></div>'
        for i, (a, b, txt) in enumerate(sorted(srt)))

    wh = {"W": width, "H": height}
    by = " · ".join(x for x in [p.cfg.get("author"), "book2video"] if x)
    (root / "compositions" / "intro.html").write_text(
        _fill(INTRO_TPL, TITLE=_words(p.cfg["title"]), TSIZE=int(min(0.12 * height, 2.1 * width / max(8, len(p.cfg["title"])))), BY=html.escape(by), OUT=f"{INTRO - 0.3:.2f}", **wh))
    (root / "compositions" / "captions.html").write_text(_fill(CAPTIONS_TPL, CAPS=caps, **wh))
    (root / "compositions" / "chapters.html").write_text(
        _fill(CHAPTERS_TPL, CHAPS="\n".join(chaps), CHAPTWEENS="\n".join(tweens), **wh))
    (root / "index.html").write_text(_fill(
        INDEX_TPL, STYLE=_fill(STYLE, **wh), TOTAL=f"{total:.3f}", INTRO=f"{INTRO:.3f}", FILM=f"{film_len:.3f}",
        SHOTS="\n".join(shots), **wh))
    (root / "meta.json").write_text(json.dumps({"id": f"b2v-{p.root.name}", "name": p.cfg["title"]}, indent=2))
    (root / "hyperframes.json").write_text(json.dumps({
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))

    out = {"hyperframes_project": str(root), "hyperframes_seconds": round(total, 2),
           "edit": f"cd {root} && npx --yes hyperframes@{HF_VERSION} preview"}
    if render:
        if not shutil.which("npx"):
            raise SystemExit("--render needs Node 22+ (npx not found); the HyperFrames project is written, render it later")
        target = p.path(f"out/{name}.hyperframes.mp4")
        r = subprocess.run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "render", "--fps", "24", "--quality", "high",
                            "-o", str(target)], cwd=root, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(f"hyperframes render failed: {(r.stderr or r.stdout)[-1500:]}")
        out["hyperframes_film"] = str(target)
    return out
