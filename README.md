<p align="center">
  <img src="media/banner.png" alt="explainer-videos: a personal project by Nathan Tablang" width="100%">
</p>

<p align="center">
  <b>A personal project by <a href="https://github.com/NTablang">Nathan Tablang</a>.</b><br>
  I started by studying the craft of fast 3D explainers. My direction now is <a href="skills/viral-short/references/IDENTITY.md">Absurd Reality</a>.
  I tell surprising true stories with a straight face, characters that look carved by hand and saturated miniature worlds in Blender.
  The <a href="projects/villain-hitting/carved-remake.md">Hong Kong remake</a> shows how the style developed.
</p>

<p align="center">
  <a href="#-what-ive-made">What I've made</a> ·
  <a href="#-how-i-make-them">How I make them</a> ·
  <a href="#-iterating-until-its-good">Iterating</a> ·
  <a href="#-what-ive-learned">What I've learned</a> ·
  <a href="#-running-it-yourself">Running it</a>
</p>

---

## 🎬 What I've made

Five examples, each on a topic nobody had already covered. Click a clip to watch the full video.

<table>
  <tr>
    <td align="center" width="33%">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/cdfe3440-b558-439c-b9c4-5d298274996c.mp4"><img src="media/villain.gif" width="200" alt="Villain hitting"></a><br>
      <b>Villain hitting</b><br><sub>Hong Kong grandmas beat your enemy with a shoe, for $6</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/5c9d6132-eaf7-48ba-85ce-cde9437af23a.mp4"><img src="media/fakeparis.gif" width="200" alt="Fake Paris"></a><br>
      <b>Fake Paris</b><br><sub>The decoy city built to fool WWI bombers</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/28cc17f1-415f-4573-956c-3961a4bbb176.mp4"><img src="media/gas.gif" width="200" alt="Gas station canopy"></a><br>
      <b>Gas-station canopy</b><br><sub>The roof is for your spilled fuel, not for you</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="media/rivet.gif" width="200" alt="Rivets"><br>
      <b>Rivets</b><br><sub>Why a plane is held together by squashed nails. My favourite.</sub>
    </td>
    <td align="center">
      <a href="https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/f20e3e78-4b00-4756-bf8a-2fce943bb611.mp4"><img src="media/husband.gif" width="200" alt="Husband daycare"></a><br>
      <b>Husband daycare</b><br><sub>Hamburg's bar that babysat husbands for €10 (still in progress)</sub>
    </td>
    <td align="center" valign="middle">
      <sub>Every cut also gets a side-by-side against a top Short on a different subject, so I can compare pacing, captions and
      sound at a glance (left: the reference, right: mine).</sub><br><br>
      <img src="media/sbs.gif" width="260" alt="Side-by-side: reference left, mine right">
    </td>
  </tr>
</table>

[The Alibi Network production notes](projects/alibi-network/SUMMARY.md) follow a Short from the reported story through three rounds of review.
[CareerExcuse](projects/career-excuse/SUMMARY.md) shows how a new hook changed the rest of the story and why two lines from the same narrator sounded like different people. See the [Miss Ventures checklist](skills/viral-short/references/USER_TASTE.md#miss-ventures-shorts-checklist) for the checks we now use.

---

## 🧭 How I make them

I start with `/viral-short <topic>`. I compare five scripts sentence by sentence, open the matching storyboards and choose a voice. Only the selected story goes into full production. The agents reuse characters from my [3D library](assets/library/LIBRARY.md), animate in Blender and check the finished cut against the brief.

One tricky part is telling when a foot actually hits a scale while the camera is moving. The [Foley workflow](skills/foley/SKILL.md) checks physical sound separately from speech and keeps the original automatic result alongside any frame-by-frame correction. [See the nine-cue hotel case study](projects/hotel-ostfriesland/production.md).

```mermaid
flowchart LR
    A["💡 Topic<br/>novelty check"] --> B["🔎 Research<br/>sourced facts"]
    B --> C["✍️ Five scripts +<br/>storyboards"]
    C --> H{{"👤 I approve<br/>board + voice"}}
    H --> D["🎙️ Voice"]
    D --> E["🧱 Agents build<br/>world · people · camera<br/>captions · sound"]
    E --> P["☁️ Preview render"]
    P --> J["⚖️ 3 AI judges"]
    J -- "not good enough" --> F["🔁 Fix + re-render"]
    F --> P
    J -- "good" --> R["🎞️ Final render"]
    R --> M{{"👤 My verdict"}}
```

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>📝 The storyboard I review before anything is built</h4>
      <img src="media/storyboard.png" width="100%" alt="Low-fi storyboard review page">
      <sub>One rough panel per line of narration. I comment on panels and approve it here before any 3D work starts.</sub>
    </td>
    <td width="50%" valign="top">
      <h4>🔍 Hunting for "broken video" moments</h4>
      <img src="media/audit.jpg" width="100%" alt="Frame audit: before and after">
      <sub>Each pair: top row before, bottom row after. I told the agents I want at most one quiet, almost-accidental 3D glitch per video,
      not a gag reel. So a director agent now checks every frame for anything that looks broken rather than deadpan, fixes the scene
      and re-renders only those frames.</sub>
    </td>
  </tr>
</table>

---

## 🔁 Iterating until it's good

The first version is never good. Here is the same frame from the villain-hitting Short across four rounds of fixes, and how the AI
judges scored each round.

<p align="center"><img src="media/evolution.png" width="100%" alt="The same frame across four versions of the villain-hitting short"></p>

<p align="center"><img src="media/scores.png" width="720" alt="Judge scores per round for the villain-hitting short"></p>

<p align="center"><sub>Sound reached my "ship" bar of 8. Picture and motion stalled around 7, which is the main thing I'm working on.</sub></p>

---

## 💡 What I've learned

The full list (66 lessons and counting) is in [`PLAYBOOK.md`](skills/viral-short/references/PLAYBOOK.md). The ones that surprised me most:

- **AI judges can't stand in for my taste.** On my rivet video the judges passed a version I thought was terrible. Twice since then, the
  judges scored a new version higher while I liked it less. Now every judge reads my past verdicts first
  ([`USER_TASTE.md`](skills/viral-short/references/USER_TASTE.md)).
- **Real assets beat clever modelling.** My first three rivet videos were built from primitives and got rejected. The fourth used a real
  aircraft model in one continuous world, and it's the one I love.
- **Subtle beats loud.** Three deliberate glitch gags felt tacky. Now I allow one quiet one, played straight.
- **Hands are the hardest part.** Generated characters have no finger bones, so most of the "broken" moments came from people touching
  each other. Now I write scripts that don't depend on it.
- **Measure everything.** I measured the genre's top 30 Shorts (97-255M views each) for pacing, cuts, captions and sound, and every
  script works from those numbers.
- **Checkpoint obsessively.** My laptop died and the internet dropped several times mid-render. Because every agent writes its progress
  to files, nothing was lost.

<p align="center"><img src="media/library.png" width="100%" alt="My 3D model library"></p>
<p align="center"><sub>Every 3D model I've paid to generate, kept and reused across videos.</sub></p>

---

## 🛠️ Running it yourself

This is a personal setup, built and tested only on my own Mac. If you'd like to try it:

```bash
git clone https://github.com/NTablang/explainer-videos.git && cd explainer-videos
git lfs pull                                   # 3D models in assets/library
git config core.hooksPath .githooks            # blocks commits containing keys or .env files
git lfs install --local                         # add the LFS hooks alongside the secret check
python3 assets/library/tools/catalog.py check  # verify the actual models and previews
mkdir -p ~/.claude/skills
for s in viral-short foley progress plain-eng; do ln -s "$PWD/skills/$s" ~/.claude/skills/$s; done
bash skills/viral-short/setup.sh               # Python venv, ffmpeg/Blender checks, OCR helper
```

Then `/viral-short <a topic>` in Claude Code. You'll need macOS, Blender 5.1, ffmpeg and a Higgsfield account (voice, generated models,
cloud GPUs). The villain-hitting Short cost me about 220 Higgsfield credits end to end.

To check the audio workflow offline after setup, run `skills/viral-short/.venv/bin/python -m unittest discover -s skills/foley/tests`. The tests generate their own video and audio with FFmpeg.

<details>
<summary><b>What's where in this repo</b></summary>

```text
skills/viral-short/   the pipeline: SKILL.md, references/ (playbook, measurements, lessons), templates/, examples/
skills/foley/         contact planning, physical sound design and sync checks
skills/progress/      /progress: a % status table for long multi-agent runs
skills/plain-eng/     /plain-eng: short plain-English replies
assets/library/       my reusable 3D models (Git LFS) + vetted free BlenderKit IDs
projects/<video>/     the record of each video: summary, script, facts, judge reports, work log
media/                images and clips for this README
.context/             per-video working files (renders, scenes, audio), kept out of git
```
</details>

<details>
<summary><b>Scores so far</b></summary>

| Video | Status | AI judges (visual / motion / audio) |
|---|---|---|
| Villain hitting | shipped | 7.2 / 7.25 / **8.33** |
| Gas-station canopy | shipped | 6 / 6 / 7.5 |
| Fake Paris | shipped | 6.5 visual (up from 4) |
| Rivets | shipped | my verdict: *"I really really love it"* |
| Husband daycare | in progress | ~6.6 / ~7 / 7.7 (preview) |
| Sprinkler | dropped: someone had already made it | |
</details>

<p align="center"><sub>Made by Nathan Tablang, with Claude Code as my crew.</sub></p>
