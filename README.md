<p align="center">
  <img src=".github/assets/banner.png" alt="book2video: turn any book into a film with your agent" width="100%">
</p>

<p align="center">
  <b>Turn any book<sup>*</sup> into a film with your agent.</b><br>
  Reads it, picks the scenes that matter, casts the characters once, and shoots them with the same faces and voices in every shot.<br>
  <sub>* public-domain books (see <a href="#books">Books</a>)</sub>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-7C5CFF" alt="MIT license"></a>
  <a href="skills/book2video/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skills-ready-7C5CFF" alt="Agent Skills"></a>
  <a href="https://fal.ai"><img src="https://img.shields.io/badge/runs%20on-fal-EC0648" alt="runs on fal"></a>
  <img src="https://img.shields.io/badge/status-experimental-8E86A3" alt="experimental">
</p>

<p align="center">
  <a href="AGENTS.md">For agents</a> ·
  <a href="#example-robin-hood-the-whole-book-in-11-minutes">Example</a> ·
  <a href="#install">Install</a> ·
  <a href="#books">Books</a> ·
  <a href="#models">Models</a> ·
  <a href="#styles">Styles</a> ·
  <a href="#cost">Cost</a>
</p>

https://github.com/user-attachments/assets/b2eab079-dad8-4b8c-b72d-966f75206b6c

## Example: Robin Hood, the whole book in 11 minutes

[![Robin Hood, made with book2video](https://github.com/dim-pan/book2video/releases/download/example-robin-hood/robin-hood-poster.jpg)](https://github.com/dim-pan/book2video/releases/download/example-robin-hood/robin-hood-480p.mp4)

**[Watch the film](https://github.com/dim-pan/book2video/releases/download/example-robin-hood/robin-hood-480p.mp4)** (480p draft, 74 shots): Howard Pyle's *The Merry Adventures of Robin Hood*, every chapter seen and named. Cost **$45.36** including retakes; a clean run of the same script is about $38 at 480p, $115 at 1080p. Script, bible and the full cost breakdown: [examples/robin-hood](examples/robin-hood/).

## Install

**Point your agent at this repo.** Everything it needs is in [AGENTS.md](AGENTS.md).

```bash
npx skills add dim-pan/book2video                                              # the skill, for any agent
uv tool install "git+https://github.com/dim-pan/book2video#subdirectory=cli"   # the b2v CLI
```

Claude Code: `/plugin install book2video --marketplace dim-pan/book2video`

Needs `ffmpeg` and a fal API key (`FAL_KEY`). Then ask your agent: *"Turn The Odyssey into a 10 minute film."*

## Books

Any public-domain book: in the US, anything published in 1930 or earlier, and for translations the translation
must be that old too (Samuel Butler's Homer, Lionel Giles' Sun Tzu). Your agent pulls the full text from
[Project Gutenberg](https://www.gutenberg.org) and the film uses the author's own words. So far: The Odyssey, The
Iliad, Moby-Dick, Frankenstein, Robin Hood and The Art of War.

## Models

<img src=".github/assets/fal.svg" alt="fal" width="18" align="center"> All on [fal](https://fal.ai):

| Job | Model |
|---|---|
| Character, crowd and location references | FLUX 3 |
| Every shot, from the references | H3 Max reference-to-video |
| Character voices and narration | ElevenLabs v4 |

## Styles

Pick a look per film, or describe your own. The same Robin Hood moment in each preset:

<table>
<tr><td align="center" width="33%"><img src=".github/assets/style-photoreal.jpg" alt="Photoreal"><br><sub><b>Photoreal</b></sub></td><td align="center" width="33%"><img src=".github/assets/style-3d-animated.jpg" alt="3D animated"><br><sub><b>3D animated</b></sub></td><td align="center" width="33%"><img src=".github/assets/style-2d-animated.jpg" alt="2D animated"><br><sub><b>2D animated</b></sub></td></tr>
<tr><td align="center" width="33%"><img src=".github/assets/style-anime.jpg" alt="Anime"><br><sub><b>Anime</b></sub></td><td align="center" width="33%"><img src=".github/assets/style-cartoon.jpg" alt="Cartoon"><br><sub><b>Cartoon</b></sub></td><td align="center" width="33%"><img src=".github/assets/style-storybook.jpg" alt="Storybook"><br><sub><b>Storybook</b></sub></td></tr>
<tr><td align="center" width="33%"><img src=".github/assets/style-stop-motion.jpg" alt="Stop-motion"><br><sub><b>Stop-motion</b></sub></td><td align="center" width="33%"><img src=".github/assets/style-graphic-novel.jpg" alt="Graphic novel"><br><sub><b>Graphic novel</b></sub></td><td align="center" width="33%"><img src=".github/assets/style-oil-painting.jpg" alt="Oil painting"><br><sub><b>Oil painting</b></sub></td></tr>
</table>

Presets and their exact prompts: [styles.md](skills/book2video/references/styles.md).

## Cost

Your agent quotes three tiers before generating anything and never goes past the budget you pick.
A 10-minute summary is about $40 at 480p, $65 at 768p, $125 at 1080p. Films up to ~30 minutes, budget allowing.

## How it works

The [skill](skills/book2video/SKILL.md) holds all the judgment: choosing scenes, locking every look in a bible,
writing every prompt, reviewing every shot. The [`b2v` CLI](cli/) is only the mechanics: fal calls with caching
and a hard budget, uploads, frame grabs and the final cut (optionally as an editable
[HyperFrames](https://hyperframes.heygen.com) project).

Experimental: expect the odd drifting face or a shot worth reshooting.

MIT licensed.
