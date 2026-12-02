---
name: book2video
description: Turn a book into a film with consistent characters, in any style (photoreal, 3D animated, anime, cartoon, storybook...), using fal models (FLUX 3 for references, H3 Max reference-to-video for shots, ElevenLabs v4 for voices). Use when asked to make a video, film, trailer, teaser or "watchable audiobook" from a book, novel, play, epic or treatise, e.g. "turn The Odyssey into a 10 minute film", "make a 1 minute teaser of Moby-Dick".
---

# book2video

You are the director. You read the book, choose what to film, write every prompt, and judge every shot. The `b2v`
CLI is your crew: it calls fal with caching and a hard budget, uploads files and cuts the film. It never decides
anything creative.

## Setup (once)

```bash
uv tool install "git+https://github.com/dim-pan/book2video#subdirectory=cli"   # puts `b2v` on PATH
```

No `uv`? `pipx install` the same URL. Also needs `ffmpeg`, and a fal key: `FAL_KEY` in the environment or a
`.env.local` with `FAL_KEY=...` in or above the project folder. Never print the key. Ask the user where it is if
neither exists.

Every `b2v` command prints JSON. Run them from inside the project folder (or pass `-p <folder>`).

## The flow

Read the reference for each stage before doing it.

| # | Stage | You do | CLI | Read |
|---|---|---|---|---|
| 1 | Start | `b2v init <dir> --title ... --author ... [--gutenberg ID] [--runtime 10]` | init | |
| 2 | Text | Public domain: `b2v ingest`. Otherwise work from what you know. | ingest | [adapt.md](references/adapt.md) |
| 3 | Adapt | Ask the style (photoreal, 3D animated, anime, cartoon...), write `thesis.md`, `bible.json`, `script.json` | | [adapt.md](references/adapt.md), [styles.md](references/styles.md), [formats.md](references/formats.md) |
| 4 | Cast | Render references and voice samples, look at every one | run | [cast.md](references/cast.md) |
| 5 | ⛔ Approve | Show the user the cast, voices, thesis and scene list | | |
| 6 | ⛔ Quote | `b2v quote`, show the three tiers, ask which; `b2v quote --set <tier>` | quote | |
| 7 | Shoot | Write a job per shot, run them, pilot one scene first ⛔ | run | [shoot.md](references/shoot.md) |
| 8 | Review | Look at frames, check dialogue, reshoot what fails | frames, run | [review.md](references/review.md) |
| 9 | Cut | `b2v cut` (add `--hyperframes --render` for title and chapter cards) | cut | [cut.md](references/cut.md) |

⛔ = stop and wait for the user. Never generate video before step 6 is answered.

## Modes

- **summary** (default): any book, 10 minutes or whatever the user asks (up to ~30), the scenes that carry the
  book's point.
- **full**: public-domain books only, every passage in order.

## Rules

- **Text.** Characters speak the author's own words, quoted exactly from `source.txt` (public domain; otherwise
  tell the user and do what they choose). The narrator speaks plain modern English (adapt.md).
- **Money.** Every paid call goes through `b2v run`, which refuses to pass the budget. If it refuses, tell the user
  spent + needed vs budget and ask before `b2v quote --budget N`. Report spend at every ⛔.
- **Continuity and logic come first.** Continuous action chains from the previous shot's last frame; a new angle
  is a cut that keeps the scene's state. Every shot starts from the state the last one ended in, and the story must make sense to a stranger (adapt.md section 6).
- **Consistency comes from references, not words.** Describe each character once in the bible; in shots, name
  them and point at their reference image.
- **Say when you're unsure** a scene really happens in the book, and let the user decide.
- **Parallel work.** If you can run sub-agents, give each a batch of chapters (census) or scenes (review);
  otherwise work through them in order.
