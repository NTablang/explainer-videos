#!/usr/bin/env python3
"""Aggregate measured features across the study set -> synthesis/STATS.md + synthesis/stats.json (all numbers measured)."""
import json, os, glob, statistics as st, re, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
top = [l.split("\t") for l in open(os.path.join(ROOT, "top30.tsv")).read().strip().split("\n")]
rank = {r[1]: (i + 1, int(r[0]), r[2]) for i, r in enumerate(top)}
niche = [x for x in open(os.path.join(ROOT, "ids.txt")).read().split() if x not in rank]
rows = {}
for d in glob.glob(os.path.join(ROOT, "data", "*")):
    i = os.path.basename(d); m = {}
    for f in ("metrics.json", "measured.json"):
        p = os.path.join(d, f)
        if os.path.exists(p): m[f] = json.load(open(p))
    if m: rows[i] = m

def g(m, *path):
    for f in ("measured.json", "metrics.json"):
        x = m.get(f, {})
        for k in path:
            x = x.get(k) if isinstance(x, dict) else None
        if x is not None: return x
    return None

FEATS = [("duration_s", ("duration_s",)), ("wpm", ("script", "wpm")), ("words", ("script", "words")),
         ("words_per_sentence", ("script", "words_per_sentence")), ("fk_grade", ("script", "flesch_kincaid_grade")),
         ("you_per_100w", ("script", "you_your_per_100w")), ("speech_start_s", ("script", "speech_start_s")),
         ("dead_air_end_s", ("script", "dead_air_after_last_word_s")), ("hard_cuts", ("hard_cuts_scene>0.3",)),
         ("avg_shot_len_s", ("avg_shot_len_s",)), ("camera_still_pct", ("camera_still_pct(<0.05%/f)",)),
         ("first_visual_change_s", ("visual", "first_visual_change_s")), ("visual_change_every_s", ("visual", "visual_change_every_s")),
         ("frame_diff_median", ("visual", "frame_diff_median")), ("saturation", ("visual", "mean_saturation")),
         ("luma", ("visual", "mean_luma")), ("colorfulness", ("visual", "colorfulness_hasler")),
         ("voice_minus_bed_db", ("audio", "voice_minus_bed_db")), ("bed_active_pct", ("audio", "bed_active_pct")),
         ("bed_onsets_per_10s", ("audio", "bed_onsets_per_10s")), ("bed_tonal_persistence", ("audio", "bed_tonal_persistence")),
         ("narrator_f0_hz", ("audio", "narrator_f0_median_hz")), ("caption_cards", ("captions", "cards")),
         ("words_per_card", ("captions", "words_per_card_mean")), ("caption_y", ("captions", "text_center_y_mean")),
         ("caption_h_frac", ("captions", "text_height_frac_mean"))]

def summary(ids):
    out = {}
    for name, path in FEATS:
        v = [g(rows[i], *path) for i in ids if i in rows]
        v = [float(x) for x in v if isinstance(x, (int, float))]
        if v:
            q = st.quantiles(v, n=4) if len(v) >= 4 else [min(v), st.median(v), max(v)]
            out[name] = {"n": len(v), "median": round(st.median(v), 2), "p25": round(q[0], 2), "p75": round(q[-1], 2),
                         "min": round(min(v), 2), "max": round(max(v), 2)}
    return out

def music_class(m):
    a, p = g(m, "audio", "bed_active_pct"), g(m, "audio", "bed_tonal_persistence")
    if a is None: return "UNMEASURED"
    return "music" if a > 70 and p > 0.35 else ("none" if a < 30 else "drone/ambience/sfx-bed")

top_ids = [r[1] for r in top]
res = {"top30": summary(top_ids), "niche": summary(niche), "top10": summary(top_ids[:10]), "rank11_30": summary(top_ids[10:])}
res["counts"] = {}
for label, ids in (("top30", top_ids), ("niche", niche)):
    ids = [i for i in ids if i in rows]
    c = collections.Counter(music_class(rows[i]) for i in ids)
    caps = sum(1 for i in ids if (g(rows[i], "captions", "cards") or 0) > 3)
    cuts0 = sum(1 for i in ids if (g(rows[i], "hard_cuts_scene>0.3") or 0) == 0)
    first = collections.Counter(re.findall(r"^\w+(?:\s\w+)?", (g(rows[i], "script", "first_sentence") or "").lower())[0]
                                if g(rows[i], "script", "first_sentence") else "?" for i in ids)
    turns = collections.Counter()
    for i in ids: turns.update(g(rows[i], "script", "turn_words") or {})
    res["counts"][label] = {"n_measured": len(ids), "music_class": dict(c), "with_burned_captions": caps,
                            "zero_hard_cuts": cuts0, "opening_words": dict(first.most_common(12)), "turn_words_total": dict(turns)}
os.makedirs(os.path.join(ROOT, "synthesis"), exist_ok=True)
json.dump(res, open(os.path.join(ROOT, "synthesis", "stats.json"), "w"), indent=1)
L = ["# Measured genre statistics", "", "All values computed by tools/aggregate.py from data/*/metrics.json + measured.json.", ""]
for grp in ("top30", "top10", "rank11_30", "niche"):
    L += [f"## {grp}", "", "| feature | n | median | p25 | p75 | min | max |", "|---|---|---|---|---|---|---|"]
    for k, v in res[grp].items():
        L.append(f"| {k} | {v['n']} | {v['median']} | {v['p25']} | {v['p75']} | {v['min']} | {v['max']} |")
    L.append("")
L += ["## counts", "```", json.dumps(res["counts"], indent=1), "```"]
open(os.path.join(ROOT, "synthesis", "STATS.md"), "w").write("\n".join(L))
print("aggregated", len(rows), "videos")
