# Project files

```
<project>/
  project.json      b2v init; you may edit: runtime_min, narrator, redo_allowance
  source.txt        b2v ingest (public domain only)
  book.json         b2v ingest: {chapters: [{n, title, text}]}
  thesis.md         you
  census.json       you (notes)
  bible.json        you: the locked looks
  script.json       you: the film; b2v cut and b2v quote read it
  jobs/*.jsonl      you: the fal calls (b2v run --batch)
  refs/             reference images (saved by b2v run)
  audio/            voice samples and narration (audio/<shot id>.mp3 for narration shots)
  clips/            clips/<shot id>.mp4, plus <id>.mp4.json (fal result) and optional <id>.transcript.json
  frames/           your review strips
  ledger.json       b2v: every paid call and its estimated cost
  out/              b2v cut: film.mp4, film.srt, chapters.txt, hyperframes/
  .cache/           b2v: results by exact input, uploads; delete to force fresh calls
```

## bible.json

```json
{
  "era": "Late Bronze Age Mycenaean Greece, c. 1200 BC. Wool and linen tunics ... Not Roman armour, no iron.",
  "style": "Photoreal epic live-action film, 35mm anamorphic lens, natural light, fine film grain.",
  "ref_backdrop": "Plain mid-grey seamless studio backdrop, soft even key light, sharp focus, photoreal.",
  "characters": [
    {"id": "odysseus", "name": "Odysseus",
     "tag": "a weathered Greek warrior about 40, short dark curly beard, scar through left eyebrow, dark red tunic, blue cloak",
     "look": "Full locked description: age, build, face, hair, costume, colours, the props he carries.",
     "voice": {"voice": "Daniel", "sample": "5-6 s of mild in-character text"}},
    {"id": "odysseus_beggar", "name": "the old beggar", "derived_from": "odysseus",
     "change": "aged twenty years and disguised as a ragged old beggar, eyes still sharp",
     "tag": "a ragged old beggar with a grey-streaked beard and the same scar", "look": "Torn brown rags, a staff."}
  ],
  "extras": [
    {"id": "suitors", "name": "arrogant young noblemen", "tag": "rich saffron, crimson and blue tunics, gold arm rings",
     "look": "rich dyed wool tunics, gold arm rings, oiled hair, wine cups"}
  ],
  "locations": [
    {"id": "great_hall", "name": "the great hall on Ithaca", "look": "A Mycenaean megaron at night ... No windows."}
  ]
}
```

`id`: lowercase snake_case, unique. `tag`: one line that tells the character apart, used in every shot prompt.
`look`: the full description used for the reference image.

## script.json

```json
{"scenes": [
  {"id": "s01", "title": "The bow", "location": "great_hall", "cast": ["odysseus_beggar", "penelope", "odysseus"],
   "extras": ["suitors"],
   "shots": [
     {"id": "s01_01", "duration": 7, "in_frame": ["odysseus_beggar", "penelope", "suitors"],
      "action": "The suitors jeer at the old beggar on the threshold. Penelope lays the great bow on the table. Slow push-in."},
     {"id": "s01_02", "duration": 8, "in_frame": ["odysseus", "suitors"], "speakers": ["odysseus"],
      "dialogue": "Dogs, did you think that I should not come back from Troy?",
      "action": "The beggar tears off his rags and is Odysseus, bow drawn: \"Dogs, did you think that I should not come back from Troy?\" Low-angle push-in."},
     {"id": "s01_03", "duration": 8, "cut": true, "in_frame": ["penelope"], "narration": "That night, plain modern English: who, why, what is at stake.", "action": "..."}
   ]}
]}
```

Scene `cast`/`extras`: everyone who appears anywhere in the scene (for your continuity notes). Shot `in_frame`:
who this shot shows; only their references go in that shot's job. At most 9 images per shot.

## Jobs (b2v run --batch jobs/s01.jsonl)

One JSON object per line: `{"endpoint": "...", "args": {...}, "save": "clips/s01_02.mp4", "seq": "s01"}`.
Use the scene id as `seq`: a scene's shots run in order (each opens on the last frame of the one before),
scenes run in parallel. Args can use
`"@refs/odysseus.png"` (uploads a local file) and `"@last:clips/s01_01.mp4"` (uploads that clip's last frame).
Saving over an existing file keeps the old one as `<name>.take1.mp4`.
