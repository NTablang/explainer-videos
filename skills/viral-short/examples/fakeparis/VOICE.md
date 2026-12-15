# Voice pick (measured 10:20PM 2026-12-09)
Test line 18 words. Method = measure2.py autocorrelation F0 (40 ms voiced frames, median).
| voice | F0 med Hz | IQR | natural wpm |
|---|---|---|---|
| Arthur | 134.5 | 116-167 | 125 |
| Cillian | 129.7 | 105-158 | 137 |
| Desmond | 111.4 | 98-125 | 156 |
| Emmett | 137.0 | 112-155 | 122 |
| **Fraser** | **131.2** | 92-162 (widest = most expressive) | **147** |
| Grady | 102.1 | 88-124 | 108 |
| Holden | 101.1 | 79-127 | 156 |
| Reid | 147.0 | 125-172 | 120 |
Target: niche narrator F0 131 Hz (GENRE_STATS), pace 166-179 wpm after atempo.
PICK: Fraser (6705e465-7b52-5915-a1d8-b1222885e01d) - F0 matches niche median exactly, widest pitch range, fastest natural pace among on-pitch voices (needs only ~1.15x atempo). Backup: Cillian.
