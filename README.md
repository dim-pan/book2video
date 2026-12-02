<p align="center">
  <img src=".github/assets/banner.png" alt="book2video: turn any book into a film with your agent" width="100%">
</p>

<p align="center">
  <b>Turn any book into a film with your agent.</b><br>
  Reads it, picks the scenes that matter, casts the characters once, and shoots them with the same faces and voices in every shot.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-7C5CFF" alt="MIT license"></a>
  <a href="skills/book2video/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skills-ready-7C5CFF" alt="Agent Skills"></a>
  <a href="https://fal.ai"><img src="https://img.shields.io/badge/runs%20on-fal-EC0648" alt="runs on fal"></a>
  <img src="https://img.shields.io/badge/status-experimental-8E86A3" alt="experimental">
</p>

<p align="center">
  <a href="AGENTS.md">For agents</a> ·
  <a href="#install">Install</a> ·
  <a href="#models">Models</a> ·
  <a href="#styles">Styles</a> ·
  <a href="#cost">Cost</a>
</p>

https://github.com/user-attachments/assets/b2eab079-dad8-4b8c-b72d-966f75206b6c

## Install

**Point your agent at this repo.** Everything it needs is in [AGENTS.md](AGENTS.md).

```bash
npx skills add dim-pan/book2video                                              # the skill, for any agent
uv tool install "git+https://github.com/dim-pan/book2video#subdirectory=cli"   # the b2v CLI
```

Claude Code: `/plugin install book2video --marketplace dim-pan/book2video`

Needs `ffmpeg` and a fal API key (`FAL_KEY`). Then ask your agent: *"Turn The Odyssey into a 10 minute film."*

## Models

<img src=".github/assets/fal.svg" alt="fal" width="18" align="center"> All on [fal](https://fal.ai):

| Job | Model |
|---|---|
| Character, crowd and location references | FLUX 3 |
| Every shot, from the references | H3 Max reference-to-video |
| Character voices and narration | ElevenLabs v4 |

## Styles

Photoreal (tested), 3D animated, 2D animated, anime, cartoon, storybook watercolour, stop-motion, graphic novel or
oil painting, or describe your own. One look per film, applied to every reference and every shot.

## Cost

Your agent quotes three tiers before generating anything and never goes past the budget you pick.
A 10-minute summary is about $40 at 480p, $65 at 768p, $125 at 1080p. Films up to ~30 minutes, budget allowing.
Public-domain books get the author's own words; anything else is adapted in the agent's own words, for private use.

## How it works

The [skill](skills/book2video/SKILL.md) holds all the judgment: choosing scenes, locking every look in a bible,
writing every prompt, reviewing every shot. The [`b2v` CLI](cli/) is only the mechanics: fal calls with caching
and a hard budget, uploads, frame grabs and the final cut (optionally as an editable
[HyperFrames](https://hyperframes.heygen.com) project).

Experimental: expect the odd drifting face or a shot worth reshooting.

MIT licensed.
