---
name: progress
description: Report project status as a 0-100% progress table. Columns are piece, progress (%), ETA and notes, with an overall % to the next deliverable and to the final. Use when the user runs /progress or asks "status", "progress", "how far along", "0 to 100%", "ETA" or "what's left" on a video or other multi-workstream project.
---

# /progress — workstream status table

Give the user one honest, measured snapshot of every workstream, as a table.

## 1. Gather state (measure, never guess)

Run these in parallel where you can.

1. **Find the active project and its checkpoints.**
   - Read `.context/RESUME.md` in the current workspace if it exists. It names the active project and its `CHECKPOINT.md`.
   - Read that `CHECKPOINT.md`: the step table and the log tail, about the last 30 lines.
   - If there is no RESUME, look for the newest `CHECKPOINT.md` under `.context/*/`.
2. **Read agent status.** For each workstream folder in the checkpoint, read `STATUS.md`.
   - Count `[x]` items against `[ ]` items.
   - Look for markers such as "FIRST PASS DONE" or "DONE".
   - Note the last line's timestamp.
   - Background agents still running also count as in progress.
3. **Check local processes.** Run `ps -Ao pid,etime,args | grep '/Applications/Blender.app/Contents/MacOS/Blender' | grep -v -E 'grep|zsh -c|/bin/sh'` and do the same for `ffmpeg`. Count only real processes, not the shell wrappers.
4. **Check cloud renders**, if the checkpoint lists Higgsfield GPU boxes.
   - For each box id, call `gpu_rental`: status and credits spent.
   - For each box that is `working`, call `gpu_rental_exec` with `grep -c RENDERED <log>` and `tail -1 <log>`.
   - Progress = frames rendered ÷ frames assigned, using the box split in the checkpoint or `cloud/RUNBOOK.md`.
   - The rendering rate comes from the seconds per frame in the log.
   - Do this read-only. Never rent or stop a box from inside this skill.
5. **Read the time.** Run `date +"%-I:%M%p"`.

## 2. Compute

- **Progress %**:
  - Use measured ratios where they exist: frames done ÷ total, checklist `[x]` ÷ all items, files present ÷ expected.
  - Otherwise use stage weights (not started 0, building 25–60, first pass done 80–90, reviewed or approved 100), and mark the number with `~`.
- **ETA**: always 12-hour clock with am/pm (for example `9:10p`); the user does not want 24-hour time.
  - Renders: remaining frames × measured seconds per frame, plus about 2 min transfer.
  - Agents: the time-box or deadline from the checkpoint, otherwise the last estimate. If the agent is already past it, say "overdue" in the notes.
- **Overall**: give two numbers. One is % to the next deliverable the user will see (for example a v1 cut). The other is % to the final, including any mandatory polish or judge rounds. Weight the rows by remaining effort, not row count.

## 3. Output format (exactly this)

One bold line first: `**Overall: ~X% to <next deliverable> (ETA <time>), ~Y% to final (ETA <time>).** As of <time>.`

Then a Markdown table with these four columns, in this order:

| Piece | Progress (%) | ETA | Notes |
|---|---|---|---|

- One row per workstream, done ones included (100%, ETA "done"), so the user sees the whole pipeline.
- Order the rows as the pipeline runs: research, then build, render, assemble, review, polish.
- Notes: blockers, measured numbers (for example "312/507 frames @1.9 s/f"), credits spent, anything overdue, and what the user is waiting on. Leave the cell blank if there is nothing useful to say.
- Bold the row for whatever lands next for the user.

After the table, add at most two short lines, and only if they matter: a risk, or a decision you need from the user. No other prose.

## Rules

- Never report a number you did not measure or derive. Use `~` for estimates and say "unknown" when you can't tell.
- Don't start or stop work, rent GPUs or change files while running this skill. It is a status read.
- If the checkpoint and reality disagree (for example a box ended, or an agent died), report reality and note the gap.
