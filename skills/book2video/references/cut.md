# Cut

```bash
b2v cut                          # out/film.mp4 with captions burned in, out/film.srt, out/chapters.txt
b2v cut --hyperframes            # + out/hyperframes/: an editable HyperFrames project
b2v cut --hyperframes --render   # + out/film.hyperframes.mp4 (needs Node 22+ and Chrome)
```

What `cut` does, in script order:
- normalises every clip to the first clip's size, 24 fps, stereo AAC;
- lays `audio/<shot id>.mp3` over narration shots, 0.3 s in, with the clip's own sound at 35%;
- captions narration from the script text timed to the narration audio, and dialogue from the shot's `dialogue`
  (timed by `clips/<id>.transcript.json` when present). Captions always use the script's words;
- adds a chapter marker per scene (`title`), lists missing clips instead of failing.

The HyperFrames edit adds a 3 s title card (book title, author), a "Chapter N" card over each scene's first shot,
and styled captions; open it with `npx hyperframes preview` in `out/hyperframes/` to tweak before rendering.

Deliver: the film path, length, `b2v status` spend vs budget, and anything still imperfect.
