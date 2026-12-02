# Adapt: thesis, scenes, bible, script

## The text

- `b2v ingest --gutenberg <id>` writes `source.txt` (full text) and `book.json` (chapters, or even ~5k-word parts
  when headings can't be found). Find the id on gutenberg.org; check the title line in `source.txt`.
- Translations must themselves be public domain (pre-1931 in the US): e.g. Samuel Butler's Homer, Giles' Sun Tzu.
- To verify a quote: normalise whitespace first (`tr -s '\n\r ' ' ' < source.txt | grep -o "..."`), lines wrap.

## 1. Thesis (`thesis.md`)

Before choosing anything, write what the book is *for*: theme and arc for a story, the core ideas for a treatise,
then one bullet per thing the film must land. Every scene you keep serves a bullet.

## 2. Census

List every filmable scene: chapter, 2-line summary, characters, place, which thesis bullet it carries, whether the
story breaks without it (`spine`), dialogue 0-5, action 0-5, and 1-3 exact best lines. For a long book split the
chapters across sub-agents if you have them. Keep it in `census.json` (any shape you like; it's your notes).

## 3. Select (summary mode)

Runtime = `runtime_min` x 60 s.

1. Keep every spine scene (inciting incident, turns, climax, ending).
2. Give each thesis bullet its strongest scene. Between two that make the same point, prefer more dialogue and
   action: they play better.
3. Book order. Bridge gaps with one or two narrator sentences (author's words when public domain).
4. Land it: the last scene shows the point plainly.
5. Trim to the strongest exchanges until shot seconds fit. 10 min is roughly 5-8 scenes, 60-80 shots, narration
   under a quarter of the runtime.

A trailer or teaser (30-90 s) is different: 5-8 of the most famous, most visual moments, building to the one line
everybody knows, with no plot bridging.

Treatises have no plot: dramatise. Invent a small recurring cast that acts the ideas out, and prefer real stories
around the book (Sun Tzu drilling the King's consorts) because they make a point through events.

Full mode: no selection; every passage in order, dialogue performed, other prose narrated over matching shots.

## 4. Bible (`bible.json`)

Every look is locked here once. See [formats.md](formats.md) for fields. `style` and `ref_backdrop` come from the
user's chosen preset in [styles.md](styles.md). What we learned the hard way:

- **Leads must look different from each other**: colour, silhouette, age, hair. Say "adult" and give an age for
  young characters, or the image model draws children ("petite, round soft face" produced a 10-year-old).
- **`era` must not name weapons, vehicles or props generically.** Whatever it names shows up in every portrait
  and plate (halberds in every hand, a dog sledge pictured in a laboratory). Put props in the `look` of the one
  character who carries them. Do say what to avoid: "no Roman armour, no iron, not Viking longships".
- **Describe ships, armour and buildings precisely** or you get the genre default (Viking ships for Greek galleys).
- **Every crowd is an `extras` group** (palace women, sailors, suitors). Without one, crowds copy the leads.
- **Creatures are characters** (a whale, a cyclops, a six-headed monster): give them a `look` written like a
  wildlife or creature-design photo ("photographed like a living animal, mouth closed"), no voice unless they talk.
- **Same person in another state** (disguised, aged, wounded): a separate character with `derived_from` the
  original and a `change`; its reference is an edit of the original's portrait so the face carries over.
- **Voices**: each speaker gets a distinct ElevenLabs voice and a 5-6 s `sample` in character. Keep samples mild:
  the content filter rejects violence and insults ("I will eat your comrades", "you are a fool" were refused).
  Tested voice names: George, Brian, Daniel, Bill, Callum, Adam, Charlotte, Alice, Matilda, Lily, Rachel, Jessica,
  Sarah. Use a different one for the narrator.

## 5. Script (`script.json`)

One shot = one 3-15 s clip; the model makes its own cuts inside a clip, so a shot can be a mini-sequence.
Dialogue runs about 2.5 words a second; leave room for the action around it.

For each shot write:
- `action`: what happens and the camera ("slow push-in", "handheld medium", "wide"). Name characters; never
  re-describe their looks. Put spoken words in double quotes. For fights and action ask for weight: "full-weight
  blows with real impact, no slow motion, no posing, no dance-like moves". For impacts: "real-time, a hard thud,
  the shaft shudders" (otherwise you get slow-motion fluff).
- `dialogue`: the exact spoken words (used for captions), `speakers`: who talks (max 3).
- `narration`: narrator text for shots where nobody on screen speaks. A shot is narration or dialogue, not both.
  No "..." (ElevenLabs pauses for seconds) and nothing violent in wording (it's filtered too).
- `absent`: cast who must NOT appear. The model puts every referenced character in every shot unless told.
- `chain: true`: open on the previous shot's last frame (continuous action). Never chain into a shot whose
  `absent` list contains someone visible at the end of the previous shot.
