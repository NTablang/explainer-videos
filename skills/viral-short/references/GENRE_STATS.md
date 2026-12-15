# Measured genre statistics

All values computed by tools/aggregate.py from data/*/metrics.json + measured.json.

## top30

| feature | n | median | p25 | p75 | min | max |
|---|---|---|---|---|---|---|
| duration_s | 30 | 30.19 | 26.76 | 32.5 | 23.48 | 45.53 |
| wpm | 30 | 166.35 | 154.77 | 174.32 | 144.2 | 211.1 |
| words | 30 | 80.5 | 72.0 | 89.25 | 67.0 | 123.0 |
| words_per_sentence | 30 | 16.4 | 14.38 | 17.8 | 12.0 | 23.6 |
| fk_grade | 30 | 7.25 | 6.17 | 8.43 | 3.6 | 8.9 |
| you_per_100w | 30 | 3.35 | 1.2 | 7.15 | 0.0 | 9.0 |
| speech_start_s | 30 | 0.0 | 0.0 | 0.24 | 0.0 | 0.32 |
| dead_air_end_s | 30 | -0.0 | -0.0 | 0.0 | 0.0 | 0.11 |
| hard_cuts | 30 | 0.0 | 0.0 | 2.0 | 0.0 | 11.0 |
| avg_shot_len_s | 30 | 25.75 | 10.16 | 30.46 | 2.77 | 39.5 |
| camera_still_pct | 30 | 30.3 | 10.35 | 40.97 | 2.3 | 65.8 |
| first_visual_change_s | 30 | 0.1 | 0.1 | 0.43 | 0.1 | 7.5 |
| visual_change_every_s | 30 | 3.73 | 2.55 | 8.22 | 1.66 | 38.96 |
| frame_diff_median | 30 | 0.04 | 0.02 | 0.06 | 0.01 | 0.09 |
| saturation | 30 | 0.45 | 0.29 | 0.55 | 0.15 | 0.8 |
| luma | 30 | 0.52 | 0.43 | 0.56 | 0.19 | 0.73 |
| colorfulness | 30 | 62.05 | 39.55 | 81.62 | 30.9 | 137.3 |
| voice_minus_bed_db | 30 | 16.75 | 13.48 | 20.97 | 7.3 | 24.8 |
| bed_active_pct | 30 | 94.55 | 83.9 | 97.48 | 48.5 | 100.0 |
| bed_onsets_per_10s | 30 | 7.4 | 5.3 | 10.75 | 0.6 | 14.88 |
| bed_tonal_persistence | 30 | 0.06 | 0.02 | 0.13 | 0.0 | 0.53 |
| narrator_f0_hz | 30 | 170.25 | 161.52 | 179.3 | 119.8 | 193.4 |
| caption_cards | 30 | 34.5 | 32.0 | 38.0 | 0.0 | 54.0 |
| words_per_card | 29 | 2.31 | 2.13 | 2.58 | 2.0 | 3.33 |
| caption_y | 29 | 0.78 | 0.76 | 0.78 | 0.68 | 0.8 |
| caption_h_frac | 29 | 0.04 | 0.04 | 0.04 | 0.04 | 0.07 |

## top10

| feature | n | median | p25 | p75 | min | max |
|---|---|---|---|---|---|---|
| duration_s | 10 | 30.07 | 28.67 | 33.76 | 23.48 | 39.5 |
| wpm | 10 | 165.9 | 150.1 | 179.85 | 145.3 | 211.1 |
| words | 10 | 79.0 | 73.5 | 105.0 | 71.0 | 118.0 |
| words_per_sentence | 10 | 17.3 | 15.25 | 19.62 | 14.6 | 23.6 |
| fk_grade | 10 | 7.5 | 7.07 | 8.57 | 4.9 | 8.9 |
| you_per_100w | 10 | 2.7 | 1.35 | 4.43 | 1.0 | 7.4 |
| speech_start_s | 10 | 0.0 | 0.0 | 0.24 | 0.0 | 0.24 |
| dead_air_end_s | 10 | 0.0 | 0.0 | -0.0 | 0.0 | 0.0 |
| hard_cuts | 10 | 0.0 | 0.0 | 1.0 | 0.0 | 11.0 |
| avg_shot_len_s | 10 | 29.38 | 19.37 | 30.59 | 2.77 | 39.5 |
| camera_still_pct | 10 | 22.0 | 6.55 | 42.12 | 3.3 | 61.9 |
| first_visual_change_s | 10 | 0.1 | 0.1 | 0.1 | 0.1 | 0.6 |
| visual_change_every_s | 10 | 3.44 | 2.21 | 14.66 | 1.66 | 31.09 |
| frame_diff_median | 10 | 0.04 | 0.02 | 0.06 | 0.01 | 0.08 |
| saturation | 10 | 0.43 | 0.27 | 0.57 | 0.19 | 0.67 |
| luma | 10 | 0.52 | 0.48 | 0.54 | 0.19 | 0.6 |
| colorfulness | 10 | 64.2 | 38.98 | 101.55 | 31.9 | 137.3 |
| voice_minus_bed_db | 10 | 14.9 | 13.48 | 21.22 | 8.1 | 21.5 |
| bed_active_pct | 10 | 96.3 | 88.58 | 100.0 | 48.5 | 100.0 |
| bed_onsets_per_10s | 10 | 9.52 | 6.53 | 12.21 | 0.6 | 12.79 |
| bed_tonal_persistence | 10 | 0.05 | 0.02 | 0.14 | 0.0 | 0.53 |
| narrator_f0_hz | 10 | 168.95 | 158.68 | 180.08 | 119.8 | 186.9 |
| caption_cards | 10 | 33.0 | 31.5 | 37.75 | 0.0 | 47.0 |
| words_per_card | 9 | 2.31 | 2.09 | 2.7 | 2.02 | 3.33 |
| caption_y | 9 | 0.78 | 0.74 | 0.78 | 0.73 | 0.8 |
| caption_h_frac | 9 | 0.04 | 0.04 | 0.04 | 0.04 | 0.06 |

## rank11_30

| feature | n | median | p25 | p75 | min | max |
|---|---|---|---|---|---|---|
| duration_s | 20 | 30.25 | 26.22 | 32.19 | 23.8 | 45.53 |
| wpm | 20 | 166.35 | 156.12 | 169.28 | 144.2 | 192.6 |
| words | 20 | 82.0 | 71.25 | 88.5 | 67.0 | 123.0 |
| words_per_sentence | 20 | 16.1 | 13.3 | 17.25 | 12.0 | 22.3 |
| fk_grade | 20 | 7.15 | 5.12 | 7.6 | 3.6 | 8.9 |
| you_per_100w | 20 | 4.1 | 0.3 | 7.9 | 0.0 | 9.0 |
| speech_start_s | 20 | 0.0 | 0.0 | 0.22 | 0.0 | 0.32 |
| dead_air_end_s | 20 | 0.0 | -0.0 | 0.0 | 0.0 | 0.11 |
| hard_cuts | 20 | 0.0 | 0.0 | 2.0 | 0.0 | 5.0 |
| avg_shot_len_s | 20 | 23.84 | 9.88 | 30.41 | 4.83 | 35.46 |
| camera_still_pct | 20 | 30.3 | 10.73 | 41.48 | 2.3 | 65.8 |
| first_visual_change_s | 20 | 0.1 | 0.1 | 0.57 | 0.1 | 7.5 |
| visual_change_every_s | 20 | 3.98 | 2.68 | 7.33 | 1.76 | 38.96 |
| frame_diff_median | 20 | 0.04 | 0.02 | 0.06 | 0.01 | 0.09 |
| saturation | 20 | 0.45 | 0.32 | 0.54 | 0.15 | 0.8 |
| luma | 20 | 0.51 | 0.4 | 0.58 | 0.24 | 0.73 |
| colorfulness | 20 | 61.55 | 43.98 | 77.67 | 30.9 | 129.7 |
| voice_minus_bed_db | 20 | 17.35 | 12.85 | 20.82 | 7.3 | 24.8 |
| bed_active_pct | 20 | 92.35 | 82.5 | 95.55 | 50.0 | 100.0 |
| bed_onsets_per_10s | 20 | 6.79 | 4.28 | 9.28 | 1.25 | 14.88 |
| bed_tonal_persistence | 20 | 0.06 | 0.03 | 0.13 | 0.0 | 0.15 |
| narrator_f0_hz | 20 | 175.05 | 163.32 | 182.3 | 147.0 | 193.4 |
| caption_cards | 20 | 35.5 | 34.0 | 38.0 | 22.0 | 54.0 |
| words_per_card | 20 | 2.31 | 2.15 | 2.5 | 2.0 | 3.09 |
| caption_y | 20 | 0.78 | 0.76 | 0.78 | 0.68 | 0.79 |
| caption_h_frac | 20 | 0.04 | 0.04 | 0.04 | 0.04 | 0.07 |

## niche

| feature | n | median | p25 | p75 | min | max |
|---|---|---|---|---|---|---|
| duration_s | 6 | 84.31 | 60.52 | 90.31 | 56.38 | 98.34 |
| wpm | 6 | 179.35 | 177.05 | 183.75 | 176.0 | 188.4 |
| words | 6 | 253.5 | 181.5 | 266.5 | 177.0 | 295.0 |
| words_per_sentence | 6 | 8.95 | 8.5 | 9.72 | 7.9 | 10.4 |
| fk_grade | 6 | 3.2 | 2.17 | 3.75 | 1.8 | 4.2 |
| you_per_100w | 6 | 2.1 | 0.0 | 4.92 | 0.0 | 6.8 |
| speech_start_s | 6 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| dead_air_end_s | 6 | 0.0 | 0.0 | 0.06 | 0.0 | 0.22 |
| hard_cuts | 4 | 0.0 | 0.0 | 21.0 | 0.0 | 28.0 |
| avg_shot_len_s | 4 | 84.31 | 23.38 | 87.05 | 3.39 | 87.63 |
| camera_still_pct | 4 | 27.4 | 19.07 | 47.88 | 16.5 | 54.5 |
| first_visual_change_s | 6 | 0.75 | 0.1 | 6.45 | 0.1 | 7.5 |
| visual_change_every_s | 6 | 4.83 | 2.04 | 25.05 | 1.79 | 56.38 |
| frame_diff_median | 6 | 0.02 | 0.02 | 0.03 | 0.01 | 0.04 |
| saturation | 6 | 0.33 | 0.28 | 0.44 | 0.27 | 0.45 |
| luma | 6 | 0.37 | 0.31 | 0.43 | 0.24 | 0.43 |
| colorfulness | 6 | 33.25 | 22.02 | 44.88 | 21.5 | 49.9 |
| voice_minus_bed_db | 6 | 12.05 | 7.93 | 23.33 | 5.3 | 24.9 |
| bed_active_pct | 6 | 64.45 | 44.68 | 93.1 | 31.4 | 97.0 |
| bed_onsets_per_10s | 6 | 4.83 | 3.26 | 6.66 | 2.4 | 7.27 |
| bed_tonal_persistence | 6 | 0.32 | 0.03 | 0.53 | 0.01 | 0.58 |
| narrator_f0_hz | 6 | 130.6 | 123.55 | 139.15 | 122.5 | 143.2 |
| caption_cards | 6 | 100.5 | 84.25 | 115.0 | 79.0 | 142.0 |
| words_per_card | 6 | 2.37 | 1.31 | 3.04 | 1.25 | 3.07 |
| caption_y | 6 | 0.77 | 0.74 | 0.77 | 0.73 | 0.79 |
| caption_h_frac | 6 | 0.05 | 0.04 | 0.06 | 0.04 | 0.06 |

## counts
```
{
 "top30": {
  "n_measured": 30,
  "music_class": {
   "drone/ambience/sfx-bed": 29,
   "music": 1
  },
  "with_burned_captions": 29,
  "zero_hard_cuts": 19,
  "opening_words": {
   "if you": 12,
   "have you": 4,
   "when a": 4,
   "when you": 2,
   "if everyone": 1,
   "they opened": 1,
   "a red": 1,
   "imagine waking": 1,
   "a tiny": 1,
   "the soldier": 1,
   "his teeth": 1,
   "the cow": 1
  },
  "turn_words_total": {
   "but": 29,
   "so": 10,
   "then": 7,
   "and": 75,
   "until": 1,
   "because": 6,
   "now": 4,
   "instead": 6
  }
 },
 "niche": {
  "n_measured": 6,
  "music_class": {
   "music": 2,
   "drone/ambience/sfx-bed": 4
  },
  "with_burned_captions": 6,
  "zero_hard_cuts": 5,
  "opening_words": {
   "if you": 3,
   "this gun": 1,
   "there is": 1,
   "eject from": 1
  },
  "turn_words_total": {
   "but": 22,
   "so": 24,
   "then": 1,
   "and": 36,
   "until": 5,
   "because": 1,
   "now": 4,
   "instead": 0
  }
 }
}
```

> Correction: `dead_air_end_s` above comes from Parakeet word end-times, which stretch the last word to the clip end. Measured from the demucs vocal stem, the real tail after the last word is median 0.33 s [0.18-0.41], max 0.72 s; voice onset median 0.08 s (max 0.22 s).
