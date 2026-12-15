You are the REFERENCE ANALYST for an original 3D explainer Short about the WWI decoy "fake Paris" (1918).
ROOT=<REPO>/.context/fakeparis (write only in ROOT/refs/).
Read <REPO>/skills/viral-short/references/PLAYBOOK.md first (genre DNA, measurement tools in templates/tools/measure/).
Goal: CRAFT references (pacing, structure, camera, sound, captions) — NOT videos on the same subject (we must not copy anyone's topic).
1. From the Zack D. Films catalogue (<REPO>/.context/shorts-study/lists/zackdfilms.tsv,
   views<TAB>id<TAB>title) and references/TOP30.md, pick the 4-6 best-performing WAR/HISTORY DECEPTION or history-oddity Shorts
   (e.g. "Soldiers Hide In Massive Horse", "Soldiers Used Giant Cones To Hear Planes", top-30 #5/#7/#10/#25 — choose by views + fit:
   a trick/deception or clever wartime invention with a reveal). Download with the yt-dlp at .context/tools/ytdlp-venv/bin/yt-dlp into ROOT/refs/videos/.
2. MEASURE each with templates/tools/measure (measure.sh, measure2.py, ocr.swift): duration, words, wpm, sentence length, hook first sentence, when the
   twist/answer lands (% of runtime), hard cuts, camera still %, caption cards, SFX density, bed, loudness, colour (sat/luma), night scenes
   (how they light/grade night — important: our story is a night city), ending type.
3. Write ROOT/refs/REFS.md: a measured table + the recommended length/pace/structure for OUR video, plus how they make NIGHT scenes readable.
Every number must come from a saved measurement. Keep local work light (one ffmpeg at a time, no Blender). Keep ROOT/refs/STATUS.md.
Final message <= 200 words.
