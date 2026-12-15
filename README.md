<p align="center">
  <img src="media/banner.png" alt="explainer-videos: topic in, an original judged 30-second 3D Short out" width="100%">
</p>

<p align="center">
  <b>An agent pipeline that turns one line of text into an original, fact-checked, independently judged 30-second vertical 3D Short.</b><br>
  Claude Code agents · Blender + real 3D assets · Higgsfield voice, models &amp; cloud GPUs · AI judges calibrated to a human's taste
</p>

<p align="center">
  <a href="#-watch">Watch</a> ·
  <a href="#-how-it-works">How it works</a> ·
  <a href="#-the-fix-loop">The fix loop</a> ·
  <a href="#-quick-start">Quick start</a> ·
  <a href="#-repo-layout">Layout</a>
</p>

---

## 🎬 Watch

Click any clip for the full video.

<table>
  <tr>
    <td align="center" width="20%">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/cdfe3440-b558-439c-b9c4-5d298274996c.mp4"><img src="media/villain.gif" width="170" alt="Villain hitting"></a><br>
      <b>Villain hitting</b><br><sub>Hong Kong grandmas beat your enemy with a shoe, for $6</sub><br><sub>✅ shipped · audio <b>8.33</b></sub>
    </td>
    <td align="center" width="20%">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/5c9d6132-eaf7-48ba-85ce-cde9437af23a.mp4"><img src="media/fakeparis.gif" width="170" alt="Fake Paris"></a><br>
      <b>Fake Paris</b><br><sub>The decoy city built to fool WWI bombers</sub><br><sub>✅ shipped · visual 6.5</sub>
    </td>
    <td align="center" width="20%">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/28cc17f1-415f-4573-956c-3961a4bbb176.mp4"><img src="media/gas.gif" width="170" alt="Gas station canopy"></a><br>
      <b>Gas-station canopy</b><br><sub>The roof is for your spilled fuel, not for you</sub><br><sub>✅ shipped · mean 6.5</sub>
    </td>
    <td align="center" width="20%">
      <img src="media/rivet.gif" width="170" alt="Rivets"><br>
      <b>Rivets</b><br><sub>Why a plane is held together by squashed nails</sub><br><sub>✅ shipped · <i>"I really really love it"</i></sub>
    </td>
    <td align="center" width="20%">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/f20e3e78-4b00-4756-bf8a-2fce943bb611.mp4"><img src="media/husband.gif" width="170" alt="Husband daycare"></a><br>
      <b>Husband daycare</b><br><sub>Hamburg's bar that babysat husbands for €10</sub><br><sub>🛠️ v3 in progress · audio 7.7</sub>
    </td>
  </tr>
</table>

### Reference ↔ ours

Every cut is delivered next to a measured craft reference (a top Short on a different subject), so pacing, captions, camera energy and
sound can be compared at a glance. Left: the reference. Right: ours.

<p align="center"><img src="media/sbs.gif" width="480" alt="Side-by-side: reference left, ours right"></p>

---

## 🧭 How it works

One command, `/viral-short <topic | genre | nothing>`, runs the whole pipeline. It stops once for a human to approve the storyboard and
voice, then runs unattended until the video ships or a stop rule fires.

```mermaid
flowchart LR
    A["💡 Topic<br/>online novelty check"] --> B["🔎 Research<br/>sourced facts +<br/>measured references"]
    B --> C["✍️ Script + storyboard<br/>blind judges ≥ 8"]
    C --> H{{"👤 Human approves<br/>board + voice"}}
    H --> D["🎙️ Voice<br/>word timings"]
    D --> E["🧱 Parallel build<br/>world · people · camera<br/>captions · sound"]
    E --> G["🚦 Gates<br/>LINE-TRUTH · collisions<br/>motion · grade"]
    G --> P["☁️ 720p preview<br/>sent to the human at once"]
    P --> J["⚖️ 3 judges<br/>visual · motion · audio"]
    J -- "any lens < 8" --> F["🔁 Root-cause fix<br/>partial re-render"]
    F --> P
    J -- "all ≥ 8" --> R["🎞️ 1080p final<br/>rented L40S GPUs"]
    R --> S["✅ Ship + side-by-side<br/>lessons written back"]
```

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>📝 Storyboard, judged blind before anything is built</h4>
      <img src="media/storyboard.png" width="100%" alt="Low-fi storyboard review page">
      <sub>One low-fi panel per line. A judge who has never seen the script must be able to follow the story from the panels alone.
      The human approves it on this review page.</sub>
    </td>
    <td width="50%" valign="top">
      <h4>🔍 Every frame audited for "loud" uncanny moments</h4>
      <img src="media/audit.jpg" width="100%" alt="Director audit: build 18 vs build 20 frames">
      <sub>Top row of each pair: before. Bottom: after. The director agent tiles all 992 frames, finds anything that reads as a broken
      video rather than deadpan humour (a raised arm in the background, a flailing extra), fixes the scene and re-renders only those frames.</sub>
    </td>
  </tr>
</table>

---

## 🔁 The fix loop

Three independent judges grade every cut against the reference, a first-time viewer, and the human's own past verdicts
([`USER_TASTE.md`](skills/viral-short/references/USER_TASTE.md)). Each REWORK becomes a root-cause plan, a partial re-render and a
fresh judgement, with no patch-stacking.

<p align="center"><img src="media/evolution.png" width="100%" alt="The same frame across four versions of the villain-hitting short"></p>

<p align="center"><img src="media/scores.png" width="720" alt="Judge scores per round for the villain-hitting short"></p>

---

## 🧰 What's inside

<table>
  <tr>
    <td width="33%" valign="top">
      <b>📏 Measured, not assumed</b><br>
      <sub>The genre's top 30 Shorts (97-255M views) measured for words per minute, cut rate, caption cards, sound-effect density and
      hook timing. Every script and judge works from those numbers (<a href="skills/viral-short/references/PLAYBOOK.md">PLAYBOOK.md</a>).</sub>
    </td>
    <td width="33%" valign="top">
      <b>🧑‍🤝‍🧑 Parallel agents</b><br>
      <sub>Builders, director, captions, sound and judges run as separate agents with their own folders, briefs and STATUS files, so a
      power cut never loses work (<a href="skills/viral-short/references/PIPELINE.md">PIPELINE.md</a>).</sub>
    </td>
    <td width="33%" valign="top">
      <b>☁️ Cheap cloud renders</b><br>
      <sub>Rented L40S boxes, 3 Blender processes each. Fix passes upload a ~400 KB zstd patch instead of a 200 MB scene and re-render
      only changed frames (<a href="skills/viral-short/templates/cloud/patch/README.md">cloud/patch</a>).</sub>
    </td>
  </tr>
</table>

<p align="center"><img src="media/library.png" width="100%" alt="The shared 3D model library"></p>
<p align="center"><sub>Every model we pay for is saved here with a preview, stats and a catalogue row, then reused. Free BlenderKit assets are
kept as vetted IDs plus a re-download script (their licence forbids hosting the files).</sub></p>

---

## 🚀 Quick start

```bash
git clone https://github.com/NTablang/explainer-videos.git && cd explainer-videos
git lfs pull                                   # 3D models in assets/library
git config core.hooksPath .githooks            # blocks commits containing keys or .env files
for s in viral-short progress plain-eng; do ln -s "$PWD/skills/$s" ~/.claude/skills/$s; done
bash skills/viral-short/setup.sh               # Python venv, ffmpeg/Blender checks, OCR helper
echo 'ELEVENLABS_API_KEY=...' > .env           # optional; gitignored, never committed
```

Then, in Claude Code:

```text
/viral-short why do bridges have expansion joints     # a topic: build it
/viral-short odd business ideas                       # a genre: pick from a top-10 list
/viral-short                                          # nothing: invent the most viral original idea
```

**Needs:** macOS, Blender 5.1, ffmpeg, Claude Code, and a Higgsfield account (MCP connector) for voice, generated models and cloud GPUs.
Cost so far: ~220 Higgsfield credits for the villain-hitting Short end to end; under the current cost rules a Short budgets ~300.

---

## 🗂️ Repo layout

```text
skills/viral-short/   the pipeline: SKILL.md, references/ (playbook, measurements, lessons), templates/ (agent briefs,
                      gates, cloud, sound, captions, review page), examples/
skills/progress/      /progress: a % status table for long multi-agent runs
skills/plain-eng/     /plain-eng: short plain-English replies
assets/library/       reusable 3D models (Git LFS) + vetted BlenderKit IDs
projects/<video>/     text record of every video: summary, script, facts, judge reports, checkpoint log
media/                images and clips for this README
.githooks/            pre-commit guard against keys and secret files
.context/             per-video working files (renders, blends, audio; 6-13 GB each), gitignored
```

## 📊 Where it stands

| | Status | Judges (visual / motion / audio) |
|---|---|---|
| Villain hitting | v4 shipped | 7.2 / 7.25 / **8.33** |
| Gas-station canopy | v3 shipped | 6 / 6 / 7.5 |
| Fake Paris | v2 shipped | 6.5 visual (from 4) |
| Rivets | v4 shipped | the human's verdict: *"I really really love it"* |
| Husband daycare | v3 fix round in progress | ~6.6 / ~7 / 7.7 (preview) |
| Sprinkler | dropped at the novelty check: already covered | |

**Honest read** ([PLAYBOOK lesson 66](skills/viral-short/references/PLAYBOOK.md)): story, facts and sound are reliable, and sound is the
only lens to ship at 8+. Visual and motion plateau around 7. The next levers are the LINE-TRUTH gate before every render, scripts that
avoid stressing body contact, and judges calibrated to the human's verdicts.
