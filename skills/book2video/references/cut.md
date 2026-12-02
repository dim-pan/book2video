# Cut

```bash
b2v cut                          # out/film.mp4 with captions burned in, out/film.srt, out/chapters.txt
b2v cut --animatic --name animatic   # a full-length preview: a labelled still stands in for every shot not shot yet
b2v cut --hyperframes            # + out/hyperframes/: an editable HyperFrames project
b2v cut --hyperframes --render   # + out/film.hyperframes.mp4 (needs Node 22+ and Chrome)
```

What `cut` does, in script order:
- normalises every clip to the first clip's size, 24 fps, stereo AAC;
- lays `audio/<shot id>.mp3` on the film timeline 0.3 s into its shot, the clips under it at 35%; a long line runs on over the following shots (montages); `narration_overlaps` lists lines that start before the previous one ended;
- captions narration from the script text timed to the narration audio, and dialogue from the shot's `dialogue`
  (timed by `clips/<id>.transcript.json` when present). Captions always use the script's words;
- `clip_volume` on a shot (0-1) turns its own sound down, e.g. to bury invented chatter under narration;
- puts each scene's `title` (or `card`, if set) on screen over its first shot for ~3.5 s, and as a chapter marker
  (`--no-cards` to skip the on-screen card). Titles are for the viewer: a place or what happens, not a label;
- lists missing clips instead of failing.

The HyperFrames edit adds a 3 s title card (book title, author), a "Chapter N" card over each scene's first shot,
and styled captions; open it with `npx hyperframes preview` in `out/hyperframes/` to tweak before rendering.

Deliver: the film path, length, `b2v status` spend vs budget, and anything still imperfect.
