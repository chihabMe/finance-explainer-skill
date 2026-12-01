"""Find ElevenLabs Voice Library voices close to the niche narrator, for free (no credits are used).

    python3 -I tools/el_voice_scan.py OUT_DIR [gender] [age]   list voices + download free preview clips
    ~/.venvs/voiceid/bin/python -I tools/voice_match.py OUT_DIR/previews/*.mp3 > OUT_DIR/scores.txt

Lists shared (community) voices with GET /v1/shared-voices for several style searches, keeps English voices of the given gender and age,
and downloads each voice's public preview clip. Writes OUT_DIR/voices.json (id, name, owner, use case, preview URL).
Key: SOUND_KEY from the environment or ~/.env (never printed).
"""
import json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://api.elevenlabs.io"


def key():
    if os.environ.get("SOUND_KEY"):
        return os.environ["SOUND_KEY"]
    for line in (pathlib.Path.home() / ".env").read_text().splitlines():
        if line.startswith("SOUND_KEY="):
            return line.split("=", 1)[1].strip().strip("\"'")
    sys.exit("SOUND_KEY is not set")


def get(path, params):
    url = API + path + "?" + urllib.parse.urlencode(params)
    try:
        return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"xi-api-key": key()}), timeout=60))
    except urllib.error.HTTPError as e:
        sys.exit(f"{path}: HTTP {e.code} {e.read().decode()[:300]}")


SEARCHES = [
    {"use_cases": "narrative_story"}, {"use_cases": "informative_educational"}, {"use_cases": "social_media"},
    {"search": "narrator"}, {"search": "documentary"}, {"search": "calm"}, {"search": "explainer"},
    {"search": "storyteller"}, {"search": "confident"}, {"search": "smooth"}, {"search": "professional"},
]
GENDER = sys.argv[2] if len(sys.argv) > 2 else "female"
AGE = sys.argv[3] if len(sys.argv) > 3 else "young"


def main():
    out = pathlib.Path(sys.argv[1])
    (out / "previews").mkdir(parents=True, exist_ok=True)
    found = {}
    for s in SEARCHES:
        for page in range(3):
            r = get("/v1/shared-voices", {"page_size": 100, "page": page, "gender": GENDER, "age": AGE,
                                          "language": "en", **s})
            for v in r.get("voices", []):
                if v.get("preview_url") and v["voice_id"] not in found:
                    found[v["voice_id"]] = {k: v.get(k) for k in ("voice_id", "public_owner_id", "name", "accent",
                                                                  "use_case", "descriptive", "cloned_by_count",
                                                                  "free_users_allowed", "preview_url", "description")}
            if not r.get("has_more"):
                break
        print(f"{s}: {len(found)} voices so far", flush=True)
    (out / "voices.json").write_text(json.dumps(found, indent=1))
    n = 0
    for vid, v in found.items():
        dst = out / "previews" / f"{vid}.mp3"
        if dst.exists():
            continue
        try:
            dst.write_bytes(urllib.request.urlopen(v["preview_url"], timeout=60).read())
            n += 1
        except Exception as e:  # a broken preview link is skipped
            print("skip", vid, e)
        time.sleep(0.05)
    print(f"{len(found)} voices listed, {n} previews downloaded to {out / 'previews'}")


if __name__ == "__main__":
    main()
