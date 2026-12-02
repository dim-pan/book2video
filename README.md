# book2video

Turn any book into a film with your agent. Give it a public-domain book and it reads it, picks the scenes that
matter, casts the characters once, and shoots a film with the same faces and voices in every shot.

**Point your agent at this repo.** Everything it needs is in [AGENTS.md](AGENTS.md).

```bash
npx skills add dim-pan/book2video                                              # the skill, for any agent
uv tool install "git+https://github.com/dim-pan/book2video#subdirectory=cli"   # the b2v CLI
```

Then ask: *"Turn The Odyssey into a 10 minute film."*

## Models (all on fal)

| Job | Model |
|---|---|
| Character, crowd and location references | FLUX 3 |
| Every shot, from the references | H3 Max reference-to-video |
| Character voices and narration | ElevenLabs v4 |

## Cost

Your agent quotes three tiers before generating anything, and never goes past the budget you pick.
A 10-minute summary is about $40 at 480p, $65 at 768p, $125 at 1080p. Films up to ~30 minutes, budget allowing.

Status: experimental. Expect the odd drifting face or a shot worth reshooting.

MIT licensed.
