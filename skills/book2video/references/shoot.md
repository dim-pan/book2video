# Shoot: one H3 Max reference-to-video job per shot

Quote first, always: `b2v quote` prices low (480P), standard (768P, default) and high (1080P). Show the table,
ask which, then `b2v quote --set <tier>`. Use that resolution in every job. Pilot one scene, show it (⛔), then
shoot the rest.

## The rule that matters most: the prompt is the frame

**The model draws everything you mention and everyone you give it a reference for.** Whatever is in the prompt or
the reference list will appear on screen, wherever the model decides. So each shot's prompt describes exactly what
that one frame shows, and nothing else:

- Keep the scene's geography (who stands where, where the target is) in your own notes. Never paste it into every
  shot. A close-up of an archer that mentions "the target in the middle, the Sheriff seated on the right" will
  grow a target and a Sheriff behind him, in new places, contradicting the wide shot.
- Before writing each prompt, list what the camera actually sees: which characters, which objects, where in frame,
  what is in the background and how sharp. Then write only that. If the target is not in this frame, the word
  "target" is not in this prompt.
- When something from the scene *is* in frame, place it precisely and consistently with the geography: "far behind
  him and to the left, small and out of focus", not just "the target".
- Never mention someone to say they're not there ("the Sheriff is not in this shot" puts the Sheriff in the shot).
  Leave them out of the words and out of the references.
- Give direction, not just positions. "Archers left, target middle, Sheriff right" lines everyone up facing the
  lens: the target ends up beside the archers, facing us, and pointing goes at the camera. Say where the camera
  stands and looks ("from behind the shooting line, looking down the range"), which way each person faces, where
  any aim, point or throw goes ("jabs his finger to the left at the stranger"), and how far things are ("small
  at the far end of the field").
- State the light, time of day and setting in every shot, even right after a shot that set them: a cut starts
  fresh and the model falls back to sunny daylight outdoors ("at night under the great oak, orange firelight";
  "indoors in the same small stone church, no trees, no sky").
- When a shot's point is one action (a stag falls, a cat lifts the hem, a cowl comes off), say "one continuous
  shot, no cuts" and say how it ends ("falls onto its side and lies still"). The model's own cuts drop people,
  duplicate them and skip the payoff.
- For crossings and climbs (a log bridge, a ford, a wall), put the camera at one end or on one side of the
  thing and say which side each person starts and ends on ("comes over from the far side and lands on our
  side"). Tested: "walks toward a log over a brook" had Robin wading down the stream bed; a side-on view laid
  the log along the bank; "the camera low at the near end of the log, which runs straight away from us across
  the water" worked. A wall climb with no sides named went up and back down the same face.
- When one person does the action, say what everyone else's hands do ("Little John holds him up, his hands
  empty") and how many props there are ("exactly one bow and one arrow"). Otherwise, after an internal cut, the
  people beside the hero copy the action: Little John drew a second bow at Robin's last shot.
- The speaker faces the camera; whoever's face we see may get the line. Tested: a jeer from a forester sitting
  with his back to us came out of Robin's mouth, the only face in frame. Shoot the speaker from the front (Robin
  as a blurred shoulder, back to us) and add "Only <speaker> speaks".
- Read every prompt once more as the model would: every noun is an instruction to draw it, and anything without
  a stated direction faces the camera.

## References: only what's visible

The reference list is per shot: the characters in frame (the shot's `in_frame`), the location plate only when the
shot shows that place in a way the plate matches (wide and medium shots; usually leave it out of close-ups and
inserts), and an extras group only when that crowd is visible. Each prompt names its own references, so numbering
can change between shots.

```json
{"endpoint": "minimax/h3-max/reference-to-video", "save": "clips/s02_02.mp4", "seq": "s02",
 "args": {
   "reference_image_urls": ["@refs/robin_disguised.png", "@refs/townsfolk.png"],
   "duration": 7, "resolution": "1080P", "aspect_ratio": "16:9",
   "prompt_expansion_mode": "balanced", "seed": 7203,
   "prompt": "<ROLES> <VOICES> <action> <SOUND> <style>"}}
```

- `image_url: "@last:clips/<previous shot>.mp4"` only when the shot continues the same action from the same setup
  (no `cut`). A cut to a new angle starts fresh; its prompt carries the state instead.
- Every shot needs at least one reference: a shot with nobody in it (a grave, a landscape) gets a location plate.
- `reference_audio_urls` only when the shot has speakers (their voice samples, ≤ 15 s in total).
- Seed: one per scene, +1 for each new take of a shot.
- All shots of a scene share one `seq` so they run in order; scenes run in parallel.

Build the prompt from these parts, in this order:

- **ROLES** (only what's in `reference_image_urls`): "Image 1 is the stranger in scarlet: <tag>. Image 2 shows how
  the townsfolk in the background look: <extras tag>. Keep every face, hairstyle and costume exactly as in the
  references."
- **VOICES** (if speakers): "Audio 1 is the Sheriff's voice: the Sheriff speaks in exactly this voice."
- **action**: camera first ("Close-up, new angle:", "Wide shot:", "Continuing from the last shot:"), then what
  happens, with spoken words in double quotes, then the background exactly as this frame shows it.
- **SOUND**: dialogue shots: "Native audio, lip-synced English dialogue of only the quoted lines, natural ambient
  sound and effects, no music." Every other shot: "No dialogue: nobody speaks a single word. Native ambient sound
  and effects only, no music." (Without this the model invents lines like "The test is complete.")
- **style**: the bible `style`.

Example, the same archer twice:
- Wide (in_frame: stranger, Gilbert, Sheriff; refs: those three + range plate + townsfolk): "Wide shot from
  behind and beside the shooting line, looking down the range: in the left foreground the stranger and Gilbert
  stand at the mark, half turned away from us, facing the straw target, small at the far end of the field. On
  the right the Sheriff sits side-on to us on his ribboned dais, turned toward the archers. The crowd lines the
  railing along the far side of the field."
- Close-up (in_frame: stranger; refs: stranger + townsfolk): "Close-up, new angle: the stranger draws the string
  to his cheek, aims with his one eye, holds, looses; slow push-in on his face. Behind him, out of focus: the
  castle wall and the hushed crowd." No target, no Sheriff, no Gilbert.

## Running

- Write one JSONL per scene (`jobs/s01.jsonl`) and run `b2v run --batch jobs/s01.jsonl`; several scene files can
  run at once. A clip takes ~20-60 s. The result JSON lists each job's `ok`, `usd` and `saved` path.
- Results are cached by exact input: re-running a batch only pays for jobs you changed.
- A job refused for budget stops there: tell the user the numbers before raising the budget.
- A content-filter error fails only that job: soften the action wording and re-run.

## Costs (fal, 2026-12)

H3 Max reference-to-video: $0.05/s at 480P, $0.08/s at 768P, $0.16/s at 1080P, billed on `duration`.
`b2v` charges the ledger with these estimates; fal bills the exact amount.
