# Review: look at every shot

The model's own `retention_analysis` (in `clips/<id>.mp4.json`) is written before generation and says
"fully_preserved" even when faces drifted. Never use it as a verdict. Look.

## Per shot

```bash
# the review sheet: the cast's references first, then the first frame, both sides of every cut the model made
# inside the clip, and the last frame
b2v frames clips/s01_02.mp4 --strip frames/s01_02.jpg --cuts --with refs/odysseus.png,refs/penelope.png
b2v frames clips/s01_02.mp4 --strip frames/s01_02_moment.jpg --at 2.4,2.8   # zoom in on a moment you doubt
b2v frames clips/s01_01.mp4 --last frames/s01_01_last.jpg                    # to compare with the next shot's start
b2v run fal-ai/whisper --args '{"audio_url": "@clips/s01_02.mp4", "task": "transcribe", "language": "en", "chunk_level": "segment"}' --save clips/s01_02.transcript.json
```

Open the sheet: references and frames are side by side, so compare faces, hair and costume colours directly.
The frames around each internal cut are where things break (a reset, a swapped costume, someone who shouldn't
be there). Screenshot more moments with `--at` whenever something looks off. Check:
- **Identity**: each lead has the reference's face, hair and costume colours.
- **Presence**: only the shot's `in_frame` appear; no extra objects or people the prompt didn't ask for; nobody
  appears where the book says they're gone or elsewhere. Anything extra means the prompt or references named it: fix the wording.
- **Crowd**: background people match the extras group, not the leads.
- **Action**: the frames show the `action`, nothing broken (extra limbs, melted props, two shields), nothing
  anachronistic, impacts that look physical rather than floaty.
- **Dialogue**: the transcript matches the quoted words (small drift is fine; no invented lines in silent shots).
- **Reference burn-in**: a reference image itself shows up as a shot (a character standing on the grey studio
  backdrop). It usually sits right after an internal cut, so `--cuts` catches it. Reshoot with a new seed.
- **Continuity**: the first frame matches the previous shot's last frame; characters keep their side of the frame
  and their state (wet, wounded, holding the bow); nothing resets inside the clip's own cuts.
- **Sense**: watch the scene's strips in order as a viewer. Does each shot follow from the one before? Would a
  stranger understand what happened? Anything that wouldn't happen in the book or in the world gets fixed.

- **Light and place**: the time of day and setting match the shot before (a night scene stays night, an
  interior stays inside).
- **Sides and crossings**: anyone crossing water, a wall or a bridge ends up on the other side, on the path, not in the water.
- **The right mouth**: in dialogue shots, the person moving their lips is the one the line belongs to.
- **Invented speech under narration**: transcribe narrated and silent shots too; bury chatter with `clip_volume`.

Several reviewers can split the scenes between them (sub-agents), each writing pass/fail with a concrete
prompt fix per failure.

## Fixing

- **Wrong action, invented dialogue, wrong people in frame**: fix the shot's `action` / `in_frame` in the script,
  bump the seed, re-run that job. The old clip is kept as `.take1.mp4`.
- **Reshooting a shot inside a scene**: every later shot of that scene opened on the old last frame, so reshoot
  them too, in order, or the cut after the reshoot jumps.
- **Continuity check**: compare each shot's first frame with the previous shot's last frame
  (`b2v frames <clip> --last ...`); they should match. A jump means the shot wasn't chained.
- **Only a face drifted, motion is good** (clip ≥ 5 s): re-cast the faces keeping motion and sound:

```json
{"endpoint": "minimax/h3-max/recast", "save": "clips/s01_02.mp4",
 "args": {"video_url": "@clips/s01_02.mp4", "reference_image_urls": ["@refs/odysseus.png"], "resolution": "768P"}}
```

Stop when every shot passes or the redo allowance in the budget is used; then list what's still imperfect for
the user instead of spending past the budget.
