# LAYOUT CONTRACT (metres, Z up, ground z=0). Compressed geography: the real decoy was ~20 km from Paris; we place it ~7 km away
# (unreadable at night anyway). North = +Y.
- REAL PARIS (owner: paris agent): district centred at (0,0,0), radius <= 1500 m. A Seine LOOP (the bend pilots looked for) runs
  through it; Eiffel Tower at (-450,-250,0) on the Seine's left bank. Collection "PARIS", control empty "PARIS_CTRL" at (0,0,0).
- DECOY SITE (owner: decoy agent): centred at (6000,4000,0) (NE of Paris), within x 4800..7300, y 3000..5000. Collection "DECOY",
  control empty "DECOY_CTRL" at (6000,4000,0). The 2 km dummy track runs along +X from (5000,3550,0) to (7000,3550,0).
  The decoy's light pattern must, from 1000-2000 m altitude, read as "a dim city district with a rail station and factories".
- GOTHA (owner: gotha agent): collection "GOTHA", root empty "GOTHA_ROOT" at origin of its own file; nose along +Y, up +Z,
  wingspan along X; the director parents/animates GOTHA_ROOT. Real dims: span 23.7 m, length 12.4 m, height 4.3 m.
- GROUND / SKY / FIELDS / ROADS / VILLAGES between sites / MOON / CLOUDS / HAZE / CAMERA (owner: director). Flight altitude for the
  bomber ~1200-2000 m (compress as needed for readability).
