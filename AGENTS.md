# book2video, for agents

This repo turns a book into a film with consistent characters. It is built for you, the agent, to install and run.

- **The skill**: [skills/book2video/SKILL.md](skills/book2video/SKILL.md). Read it first; it holds the whole flow
  and links a reference file per stage. Everything creative (what to film, every prompt, every judgement) is yours.
- **The CLI** (`b2v`, in [cli/](cli/)): the mechanical half. It calls fal with caching and a hard budget, uploads
  files, grabs frames and cuts the film. Install: `uv tool install "git+https://github.com/dim-pan/book2video#subdirectory=cli"`.
- **Styles**: photoreal by default; presets in [skills/book2video/references/styles.md](skills/book2video/references/styles.md).
- **An example project**: [examples/art-of-war/](examples/art-of-war/) (bible, script, thesis for one scene).

Install the skill into your agent:

| Agent | How |
|---|---|
| Any agent with Agent Skills support | `npx skills add dim-pan/book2video` |
| Claude Code | `/plugin install book2video --marketplace dim-pan/book2video` |
| Anything else | clone the repo and read `skills/book2video/SKILL.md` |

Needs: `uv` (or `pipx`), `ffmpeg`, a fal API key (`FAL_KEY`). Optional: Node 22+ for the HyperFrames edit.

Working on this repo itself: the CLI is stdlib-only Python in `cli/b2v/`; run it with `uv run --project cli b2v`.
Keep creative logic in the skill, not the CLI.
