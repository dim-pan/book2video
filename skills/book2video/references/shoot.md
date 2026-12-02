# Shoot: one H3 Max reference-to-video job per shot

Quote first, always: `b2v quote` prices low (480P), standard (768P, default) and high (1080P). Show the table,
ask which, then `b2v quote --set <tier>`. Use that resolution in every job. Pilot one scene, show it (⛔), then
shoot the rest.

## The job

Per scene the reference list is fixed: scene `cast` in order, then the location plate, then each extras group.
Every shot of the scene uses the same list, so "Image 1" is always the same person. Voice samples of the shot's
`speakers` go in as reference audio.

```json
{"endpoint": "minimax/h3-max/reference-to-video", "save": "clips/s01_02.mp4", "seq": "s01",
 "args": {
   "reference_image_urls": ["@refs/odysseus_beggar.png", "@refs/penelope.png", "@refs/odysseus.png",
                            "@refs/great_hall.png", "@refs/suitors.png"],
   "reference_audio_urls": ["@audio/voice_odysseus.mp3"],
   "image_url": "@last:clips/s01_01.mp4",
   "duration": 8, "resolution": "768P", "aspect_ratio": "16:9",
   "prompt_expansion_mode": "balanced", "seed": 4242,
   "prompt": "<ROLES> <ABSENT> <VOICES> <action> <SOUND> <style>"}}
```

- `image_url`: `"@last:clips/<previous shot>.mp4"` for shots that continue the same action from the same setup;
  leave it out for `cut: true` shots (new angle, close-up, insert, cutaway). All shots of a scene share one `seq`
  so they run in order; scenes run in parallel. Put the camera direction early in `action` ("Close-up, new angle:").
- `reference_audio_urls` only when the shot has speakers.
- Seed: one per scene (any number), +1 for each new take of a shot.

Build the prompt from these parts, in this order:

- **ROLES**: "Image 1 is the old beggar: <tag>. Image 2 is Penelope: <tag>. Image 3 is Odysseus: <tag>. Image 4 is
  the great hall on Ithaca. Image 5 shows how every one of the arrogant young noblemen looks: <extras tag>. Only
  the named characters wear their own costumes; nobody else resembles them. Keep every face, hairstyle and costume
  exactly as in the references."
- **ABSENT** (if any): "Not in this shot at all: Penelope. They must not appear anywhere in frame."
- **VOICES** (if speakers): "Audio 1 is Odysseus's voice: Odysseus speaks in exactly this voice."
- **action**: from the script, with the spoken words in double quotes.
- **SOUND**: dialogue shots: "Native audio, lip-synced English dialogue of only the quoted lines, natural ambient
  sound and effects, no music." Every other shot: "No dialogue: nobody speaks a single word. Native ambient sound
  and effects only, no music." (Without this the model invents lines like "The test is complete.")
- **style**: the bible `style`.

## Running

- Write one JSONL per scene (`jobs/s01.jsonl`) and run `b2v run --batch jobs/s01.jsonl`; several scene files can
  run at once. A clip takes ~20-60 s. The result JSON lists each job's `ok`, `usd` and `saved` path.
- Results are cached by exact input: re-running a batch only pays for jobs you changed.
- A job refused for budget stops there: tell the user the numbers before raising the budget.
- A content-filter error fails only that job: soften the action wording and re-run.

## Costs (fal, 2026-12)

H3 Max reference-to-video: $0.05/s at 480P, $0.08/s at 768P, $0.16/s at 1080P, billed on `duration`.
`b2v` charges the ledger with these estimates; fal bills the exact amount.
