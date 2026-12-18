# Agent instructions: explainer-videos

This repo makes original vertical 3D explainer Shorts (Blender + real assets + cloud GPU render + independent AI judges).
The whole pipeline is the **`/viral-short` skill in `skills/viral-short/`**. Read `skills/viral-short/SKILL.md` first, then
`references/USER_TASTE.md` and `references/PLAYBOOK.md` in full before scripting, building, rendering, reviewing or shipping any video.
Then read [Absurd Reality](skills/viral-short/references/IDENTITY.md). Use the approved art for appearance and external references for craft. Render moving footage in Blender, preferably on Higgsfield GPUs. No AI video generation.

For Miss Ventures, use the [Shorts checklist](skills/viral-short/references/USER_TASTE.md#miss-ventures-shorts-checklist) from topic selection through final review. Include the relevant checks in each agent’s brief. Give fresh viewers a chance to describe what they saw before sharing earlier critiques.

Layout:
- `skills/viral-short/`: the pipeline (SKILL.md, references/, templates/, examples/). `skills/progress`, `skills/plain-eng`: helper skills.
- `assets/library/`: reusable 3D models (Git LFS) + vetted BlenderKit IDs. Reuse before paying for anything.
- `projects/<video>/`: text record of every video we made (summary, script, facts, judge reports, checkpoint log, links).
- `.context/<slug>/`: per-video working folder (renders, blends, audio). Gitignored; never commit it.

Non-negotiables (details in the playbook):
- Measure, never assume: every claim about a reference or our output comes from saved measurements (`skills/viral-short/templates/tools/`).
- Real assets first (BlenderKit via `templates/tools/measure/bk.py`, then `assets/library/`), recognisable in a still with sound off.
- One continuous world and one continuous camera; show every mechanism physically; hold consequences in focus.
- Independent judges grade against the reference, a first-time viewer and the user's past verdicts (`references/USER_TASTE.md`);
  fix root causes, never stack patch scripts.
- Checkpoint everything (CHECKPOINT.md, saved agent prompts, STATUS files, resumable renders); parallelise with multiple agents.
- **Never make the user wait for the judges**: the moment a cut is assembled, send its link and the side-by-side, THEN judge.
- **Capture every topic idea in Notion.** Find the inline `Idea Bank` database on the Miss Ventures Shorts Idea Bank page. Check for duplicates before adding each genre, premise or candidate, including rough and rejected ideas.
  Set `Title`, a plain description of the offer in `Description`, a spoken `Opening Hook` and today's date in `Generated`. Leave `Status` as `Not started` until work begins.
  Use `Notes` only for new information such as evidence, verification gaps, novelty risks or distinctions from similar ideas. Leave it blank when the other fields cover everything.
- Never commit secrets (`.env` holds the ElevenLabs key) or anything under `.context/`.

## Before publishing

Keep commits focused. Before any authorized push to the public repository, review the outgoing commits and the complete diff against the target branch. Run the affected tests, check links and inspect new media, provenance and LFS pointers. Exclude secrets, personal notes, generation job IDs, local paths and media without redistribution rights from all outgoing history. If a check fails, correct it and review again before pushing. Local asset intake continues independently.
