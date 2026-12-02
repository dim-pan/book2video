"""Writes jobs/shots.jsonl from script.json + bible.json for every shot without a clip. Run from the project."""
import json
import os
import sys

b = json.load(open("bible.json"))
script = json.load(open("script.json"))
res = json.load(open("project.json"))["resolution"]
chars = {c["id"]: c for c in b["characters"]}
extras = {e["id"]: e for e in b["extras"]}
places = {l["id"]: l for l in b["locations"]}
VOICE = {"robin": "robin", "young_robin": "robin", "little_john": "little_john", "sheriff": "sheriff",
         "friar_tuck": "friar_tuck", "king_richard": "king_richard"}
NAMES = {"robin": "Robin Hood", "young_robin": "young Robin", "little_john": "Little John", "sheriff": "the Sheriff",
         "friar_tuck": "the friar", "king_richard": "King Richard", "forester": "the biggest forester"}
only = set(sys.argv[1:])
jobs = []
for k, sc in enumerate(script["scenes"], 1):
    prev = None
    for s in sc["shots"]:
        sid = s["id"]
        if s["action"] == "(reused)" or (os.path.exists(f"clips/{sid}.mp4") and sid not in only) or (only and sid not in only):
            prev = sid
            continue
        refs, roles = [], []
        for r in s["in_frame"] + s.get("plates", []):
            n = len(refs) + 1
            if r in chars:
                roles.append(f"Image {n} is {chars[r]['name']}: {chars[r]['tag']}.")
            elif r in extras:
                roles.append(f"Image {n} shows how {extras[r]['name']} look: {extras[r]['tag']}; they are ordinary extras, none of them resembles a named character.")
            else:
                roles.append(f"Image {n} is {places[r]['name']}.")
            refs.append(f"@refs/{r}.png")
        parts = []
        if roles:
            parts.append(" ".join(roles) + " Keep every face, hairstyle and costume exactly as in the references.")
        args = {"duration": s["duration"], "resolution": res, "aspect_ratio": "16:9",
                "prompt_expansion_mode": "balanced", "seed": 8000 + k * 10}
        if refs:
            args["reference_image_urls"] = refs
        audio = [f"@audio/voice_{VOICE[sp]}.mp3" for sp in s.get("speakers") or [] if sp in VOICE]
        audio = list(dict.fromkeys(audio))
        if audio:
            spk = [sp for sp in s["speakers"] if sp in VOICE]
            parts.append(" ".join(f"Audio {i} is {NAMES[sp]}'s voice: {NAMES[sp]} speaks in exactly this voice."
                                  for i, sp in enumerate(dict.fromkeys(spk), 1)))
            args["reference_audio_urls"] = audio
        parts.append(s["action"])
        if s.get("dialogue"):
            parts.append("Native audio, lip-synced English dialogue of only the quoted lines, natural ambient sound and effects, no music.")
        else:
            parts.append("No dialogue: nobody speaks a single word. Native ambient sound and effects only, no music.")
        parts.append(b["style"])
        args["prompt"] = " ".join(parts)
        if not s.get("cut") and prev:
            args["image_url"] = f"@last:clips/{prev}.mp4"
        jobs.append({"endpoint": "minimax/h3-max/reference-to-video", "save": f"clips/{sid}.mp4", "seq": sc["id"], "args": args})
        prev = sid
open("jobs/shots.jsonl", "w").write("".join(json.dumps(j) + "\n" for j in jobs))
print(len(jobs), "jobs", sum(j["args"]["duration"] for j in jobs), "s")
