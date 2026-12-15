# Higgsfield recipes (all measured in use, 2026-12)
The user pre-approved all Higgsfield spend (GPU, TTS, generations): "Assume that all Higgsfield charges are approved now and
in the future." Still spend efficiently and report the credits spent at each delivery. Check `balance` at the start.
Load tool schemas with ToolSearch (`select:mcp__claude_ai_Higgsfield__<name>`) before the first call.

## Narration via the user's OWN ElevenLabs account (preferred since 2026-12-14: the user asked for "non-free but amazing voices")
- Key: ELEVENLABS_API_KEY in the repo .env (never print it). Plan was Starter (30k chars/month); a full ~90-word take costs ~500 chars.
- Library voices work directly in /v1/text-to-speech/<voice_id> (no need to add them). Search GET /v1/shared-voices
  (gender, language=en, accent, use_cases, search, sort=usage_character_count_1y).
- MEASURED (husband-daycare, 99 calls): the genre narrator (8 top Zack Shorts) = F0 178.8 Hz, pitch movement 6.18 st (std), 159 wpm.
  Best match: **Alex `yl2ZDV1MzN4HbQJbMihG`, model eleven_turbo_v2_5, voice_settings.speed 0.85** (169 Hz, 6.35 st, 162 wpm). #2 Larry (v2).
  - eleven_v3 IGNORES speed; on v2 slowing also drops pitch 2.4-4.3 st; turbo + speed keeps pitch. Stability/style didn't move liveliness.
  - The model changes a voice's pitch (Larry 168 Hz on v2, 128 Hz on v3); library previews don't predict v3.
  - Single takes vary up to 7.5 st: render 4-8 full takes and pick by measurement (STT word errors first, then F0/wpm).
  - "ten-euro" was heard as "10-year" in 5 of 8 takes: STT-check every number/unit phrase and pick a clean take.
- Tools: templates/audio/elevenlabs/ (tts.py, tts_final.sh <name> <text> <out.wav> --measure, meas.py: F0 median/std, wpm, pauses, WER, LUFS).

## Narration (TTS) via Higgsfield (fallback)
- Model: `generate_audio` with `{"model":"text2speech_v2","variant":"elevenlabs","voice_type":"preset","voice_id":…,"prompt":<full script>}`.
  Audition with `generate_audio_batch` (one request per voice) on 1-2 script lines, then the full script with the pick.
- Voices used:
  - **Archie** `bd072316-f77c-588b-b6e5-e46b9b03d008`: the v2 pick; F0 141 Hz, natural ~185 wpm, few pauses.
  - **Fraser** `6705e465-7b52-5915-a1d8-b1222885e01d`: deep (118-131 Hz), slow, many pauses.
  - Browse others with `list_voices` (size 100).
- Targets: genre narrator F0 ~170 Hz (Zack-style, 162-179) or ~131 Hz (engineering niche). Total pause 0.2-1.0 s,
  ~165-175 wpm including pauses.
- Download each result with curl from its URL (mp3), then convert:
  `ffmpeg -i take.mp3 -ar 48000 -ac 1 -c:a pcm_s24le take.wav`.
- Measure every take:
  ```
  SKILL/.venv/bin/python SKILL/templates/audio/meas_vo.py script.txt take*.wav
  ```
- Tighten long silences instead of using atempo:
  ```
  SKILL/.venv/bin/python SKILL/templates/audio/tighten_vo.py in.wav out.wav 0.16
  ```
- Word timings (Parakeet):
  ```
  ~/claude-animation-skills/kit/.venv/bin/python ~/claude-animation-skills/kit/words.py vo.wav vo.txt
  ```
  This writes vo.words.json. The last word's end is stretched to the clip end, so measure speech end on the waveform.
- STT-check key nouns: the transcript must contain them spelled right.

## Images (concept art and asset sources)
- `generate_image` / `generate_image_batch` with `model:"auto"`. For 3D conversion, prompt:
  - "Full-body 3D character render of <period, job, clothes>, standing in a relaxed A-pose with arms slightly away from
    the body, facing camera, whole body visible head to feet, plain light grey studio background, soft even lighting,
    stylised realistic game-asset look, no props, no text"
  - aspect 2:3 for people
  - for vehicles and props: "Museum-accurate 3D render of <thing>, three-quarter view, isolated on plain light grey background,
    whole object in frame"
- LOOK at every image before converting.

## Image to 3D (the last rung of the asset ladder: check free BlenderKit and LIB first; SKILL.md cost rules 1-2)
- Every model you generate goes into LIB right away (model.glb, source.jpg, `lib_preview.py` stats+preview, LIBRARY.md row
  with the job ids and credits).
- People: generate the rigged version DIRECTLY (one job, 38 cr). Fake Paris wasted 38 cr making a static engineer first.
  Make crowds from one base with LIB/tools/variants.py, not with more generations.
- Props and vehicles:
  ```
  generate_3d {"model":"meshy_v7_image_to_3d","medias":[{"value":<image job/media id>,"role":"image_references"}],
               "should_texture":true,"enable_pbr":true,"target_polycount":60000-100000}
  ```
  Scale to real size after import (the fake Paris Gotha imported at 1.9 m; the real span was 23.7 m).
- Rigged, animated people:
  ```
  generate_3d {"model":"image_to_3d","medias":[{"value":<id>,"role":"image"}],"should_texture":true,"enable_pbr":true,
               "enable_rigging":true,"enable_animation":true,"animation_action_id":<id>,"pose_mode":"a-pose",
               "rigging_height_meters":1.75,"target_polycount":30000}
  ```
  This gives a 24-joint skin with 1 baked clip.
  - Find clips with `animation_actions` (query "point", or group "DailyActions"). Used: 37 Discuss_While_Moving,
    276 Male_Bend_Over_Pick_Up.
  - No finger bones: keep hands out of close-ups.
  - generate_3d needs the FULL image UUID (short ids are rejected).
- Open-source alternative (tested 2026-12-11, engineer image): **Hunyuan3D-2 on a rented L40S**.
  - Cost: ~2 cr/model warm (~100 s each), plus ~6.5 min setup (~8 cr), so it only pays off in a batch of 4+ models on one box.
  - Result: silhouette, pose and clothes OK. **Faces broken** (head twisted, features lost), mitten hands, one colour texture
    (no normal or roughness maps), no rig, and it keeps the image's pose (not an A-pose).
  - Verdict: use it for PROPS and far background extras only. Characters stay on Meshy rigged.
  - Box setup that worked (Ubuntu 24.04, no compiler):
    - apt build-essential + cuda-nvcc 12.6
    - uv venv py3.11 with torch 2.6 cu126
    - HF weights tencent/Hunyuan3D-2 (17 GB, ~2 min)
    - build custom_rasterizer + mesh_processor
    - shape DiT v2-0, then reduce to 60k faces, then paint v2-0-turbo at 2048
  - Evidence: <repo>/.context/fakeparis/assets/oss3d_test/ (STATUS.md, compare.jpg).
- Wait with `jobs_wait` (timeout <= 15 s per call, repeat). Download the GLB/FBX from the result URL; preview the still in
  Blender and LOOK.

## Sound effects
- `search_sound_effects` (Epidemic Sound), then `download_sound_effect` (quality high). One download per track per video.
  Log id, title and use in sound/sfx/SOURCES.json.
- Use real recordings, never synthetic sines. Mid-band content (150-2000 Hz) so it carries on phone speakers.

## Uploads (any file to the CDN)
1. `media_upload` with filename(s). Use a .zip extension for archives (type file), .mp4 for video.
2. PUT the bytes from where they live:
   ```
   curl -X PUT -H "Content-Type: <type>" -H "If-None-Match: *" --data-binary @file '<upload_url>'
   ```
   Expect HTTP 200. Use parts of <= 140 MB: a single PUT over ~700 MB returns HTTP 413. Split with `split -b 140m` and name
   the parts .zip.
3. `media_confirm` with type file|video|image|audio.
4. The public URL is the "url" field: `https://d2ol7oe51mr4n9.cloudfront.net/<user folder>/<media_id>.<ext>`. These are the
   links you give the user.
Never print secrets (.env holds an ElevenLabs key; never cat or echo it).
