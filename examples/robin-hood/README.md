# Example: The Merry Adventures of Robin Hood (Howard Pyle, 1883)

The whole book in 11 minutes 31 seconds: 74 shots in 13 chapters, at 480p. This is the working draft (the
1080p pass is still to do).

[![Watch the film](https://github.com/dim-pan/book2video/releases/download/example-robin-hood/robin-hood-poster.jpg)](https://github.com/dim-pan/book2video/releases/download/example-robin-hood/robin-hood-480p.mp4)

**[Watch / download the film (mp4)](https://github.com/dim-pan/book2video/releases/download/example-robin-hood/robin-hood-480p.mp4)**

Made with one prompt to the agent and six rounds of notes from a viewer ("I'm lost", "Robin says the forester's
line", "he walks in the river"). Each note became a rule in the skill.

## Cost

| What | Calls | Spent |
|---|---:|---:|
| Video shots, MiniMax H3 Max reference-to-video at 480p (68 kept + 24 retakes) | 92 | $42.15 |
| Character and location references, FLUX 3 | 34 | $1.70 |
| Voices and narration, ElevenLabs v4 (narration rewritten 4 times) | 103 | $1.02 |
| Transcripts for review, Whisper | 49 | $0.49 |
| **Total for this project** | | **$45.36** |

Six of the 74 shots (the log-bridge fight and the golden-arrow shot, 47 s) were reused from an earlier 1080p pilot,
about $7.50 more.

Shooting this script again from scratch, with no retakes: about **$38 at 480p**, **$115 at 1080p**.

## Files

- [thesis.md](thesis.md): what the film must land.
- [bible.json](bible.json): every character, crowd and place, locked once (29 characters incl. disguised and aged
  versions).
- [script.json](script.json): all 74 shots with `in_frame`, narration and dialogue.
- [make_script.py](make_script.py), [make_jobs.py](make_jobs.py): how the agent wrote the script and the fal jobs,
  including every review fix.

## Structure

Seven performed scenes (the wager, the log bridge, the golden arrow, the butcher, Friar Tuck, King Richard, the
last arrow) and six narrated montages carrying the chapters in between, so every chapter of the book is at least
seen and named. Characters speak Pyle's own words; the narrator tells the story in plain modern English.
