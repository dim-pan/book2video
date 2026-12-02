# Cast: references and voices

All tested on fal (2026-12). Run each as a job; save into `refs/` and `audio/`.

## Characters: one portrait each (not a turnaround sheet)

Multi-view sheets made the video model fill crowds with copies of the character. One head-to-toe portrait works.

```json
{"endpoint": "blackforestlabs/flux-3/text-to-image", "save": "refs/odysseus.png",
 "args": {"aspect_ratio": "1:1", "resolution": "1k", "output_format": "png",
          "prompt": "Character reference portrait of <name>, head to toe, facing the camera, natural expression. <look> Holds only the props named here and nothing else, no weapons unless named. Setting: <era> <ref_backdrop>"}}
```

## Derived characters (disguise, aged, wounded): edit the original's portrait

```json
{"endpoint": "blackforestlabs/flux-3/edit-image", "save": "refs/odysseus_beggar.png",
 "args": {"image_urls": ["@refs/odysseus.png"], "aspect_ratio": "1:1", "resolution": "1k", "output_format": "png",
          "prompt": "The same person as in image 1: keep the same bone structure, eyes, nose and identity so they are recognisable, but <change>. <look> Head to toe, facing the camera. <ref_backdrop>"}}
```

## Extras: one group image of five varied people

A single extra cloned one face across the crowd; text alone failed 2 of 3 times. Five varied people works.

```json
{"endpoint": "blackforestlabs/flux-3/text-to-image", "save": "refs/suitors.png",
 "args": {"aspect_ratio": "1:1", "resolution": "1k", "output_format": "png",
          "prompt": "Reference photo of five <name> standing in a row, head to toe, facing the camera, each a different age, height, build and face, all dressed alike: <look> Setting: <era> <ref_backdrop>"}}
```

## Locations: an empty establishing plate

```json
{"endpoint": "blackforestlabs/flux-3/text-to-image", "save": "refs/great_hall.png",
 "args": {"aspect_ratio": "16:9", "resolution": "1k", "output_format": "png",
          "prompt": "Empty establishing wide shot, no people. <look> <era> <style>"}}
```

## Voices: one sample per speaker, plus narration

```json
{"endpoint": "elevenlabs/tts/eleven-v4", "save": "audio/voice_odysseus.mp3",
 "args": {"text": "<sample>", "voice": "Daniel", "stability": 0.55, "seed": 7}}
{"endpoint": "elevenlabs/tts/eleven-v4", "save": "audio/s01_03.mp3",
 "args": {"text": "<narration>", "voice": "George", "stability": 0.6, "seed": 7}}
```

Samples 5-6 s: a shot's voice references must total 15 s or less. After recording narration, check each file's
length (`ffprobe`) and make the shot at least that + 0.8 s; never shorten an action shot to fit narration.

## Check every image yourself

Open each PNG. Reject and re-render (change the prompt, or add `"seed": N` for a new take) when:
- it doesn't match the `look`, the era is wrong, or there are props nobody asked for;
- two leads look alike, or a young adult reads as a child;
- an extras group contains anyone resembling a lead;
- a plate has buildings, ships or people it shouldn't.

Then show the user (⛔): the portraits side by side, the voice samples, the thesis and scene list with timings.
Cost: ~$0.05 an image, ~$0.08 per 1000 characters of voice.
