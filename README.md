# explainer-videos

An agent pipeline that turns a topic into an **original, judged, 30-second vertical 3D explainer Short** (Zack D. Films-style genre),
using Claude Code + Blender + real 3D assets + Higgsfield (voice, models, cloud GPUs). Private repo; for invited collaborators and their agents.

## Quick start
```bash
git clone https://github.com/NTablang/explainer-videos.git && cd explainer-videos
git lfs pull                                    # 3D models in assets/library
ln -s "$PWD/skills/viral-short" ~/.claude/skills/viral-short   # + progress, plain-eng the same way
bash skills/viral-short/setup.sh                # venv, ffmpeg/Blender checks, OCR helper
echo 'ELEVENLABS_API_KEY=...' > .env            # optional; gitignored
```
Then in Claude Code: `/viral-short <topic | genre | nothing>`. Needs macOS, Blender 5.1, ffmpeg, and a Higgsfield account (MCP connector)
for voice, generated models and cloud renders.

## How it works (`skills/viral-short/SKILL.md`)
| Phase | What happens | Gate |
|---|---|---|
| Topic | brainstorm, online novelty check (never remake an existing Short) | CLEAR |
| Research | sourced facts + measured craft references | every number sourced |
| Script + storyboard | written to a measured retention engine; blind judges | all >= 8, then the user approves |
| Voice | Higgsfield TTS, word timings | pacing ~165-170 wpm |
| Build | parallel agents: world, people, director/camera, captions, sound | automatic gates incl. LINE-TRUTH |
| Preview | 720p cloud render, link to the user at once | 3 judges, each lens >= 8 |
| Final | 1080p on rented L40S boxes (zstd-patch uploads), assembly, side-by-side vs reference | frames + sync verified |
| Fix loop | root-cause plan -> partial re-render -> re-judge | ship at 8 or stop rule |

Key references: `references/PLAYBOOK.md` (the law: genre measurements + every lesson), `references/USER_TASTE.md` (the user's real
verdicts; judges calibrate to it), `references/PIPELINE.md` (phase gates), `references/CLOUD.md`, `templates/cloud/patch/`.

## Repo layout
```
skills/viral-short/   the pipeline: SKILL.md, references/, templates/ (agent briefs, tools, cloud, sound, captions), examples/
skills/progress/      /progress status-table skill
skills/plain-eng/     /plain-eng reply-style skill
assets/library/       reusable 3D models (Git LFS) + vetted BlenderKit IDs (re-download, never committed: licence)
projects/<video>/     text record of each video: summary, script, facts, judge reports, checkpoint log
.context/             per-video working files (renders, blends, audio; 6-13 GB each), gitignored
```

## Results so far
| Video | Status | Judges (visual / motion / audio) | Link |
|---|---|---|---|
| Rivet (how aircraft rivets work) | v4 shipped; user: "I really really love it" | n/a (pre-rubric) | local only |
| Fake Paris (WWI decoy city) | v2 shipped | ~6.5-7 | [v2](https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/5c9d6132-eaf7-48ba-85ce-cde9437af23a.mp4) |
| Gas-station canopy | v3 shipped | see projects/gas-station | [final](https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/28cc17f1-415f-4573-956c-3961a4bbb176.mp4) |
| Villain hitting (Hong Kong) | v4 shipped | 7.2 / 7.25 / 8.33 | [final](https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/cdfe3440-b558-439c-b9c4-5d298274996c.mp4) |
| Husband daycare (Hamburg) | v3 in progress | ~6.6 / ~7 / 7.7 (preview) | [v3b preview](https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/f20e3e78-4b00-4756-bf8a-2fce943bb611.mp4) |
| Sprinkler | dropped (not original) | | |

Honest state (PLAYBOOK lesson 66): story, facts and sound are reliable; visual/motion plateau around 7. Biggest levers: the LINE-TRUTH
gate before renders, writing around body contact, and judges calibrated to USER_TASTE.md.
