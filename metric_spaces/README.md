# Metric Spaces — the distance function and its four axioms

`MetricSpaces.mp4` — 1080p, ~4:47, black background (3Blue1Brown style), narrated with the
teacher's own recorded voice (lecture 0:00–4:36, stopping before the pseudo-metric part),
ending with a name card.

Contents (synced to the narration):
- What a metric space is: a non-empty set X with a distance function d, written (X, d).
- [m1] d(x,y) ≥ 0 (non-negativity) — two people, distance can't be negative.
- [m2] d(x,y) = 0 ⇔ x = y — "move a distance of 0 m" and you stay at the same point.
- [m3] d(x,y) = d(y,x) (symmetry) — Mohamed → Fahd = Fahd → Mohamed = 20 m.
- [m4] d(x,y) ≤ d(x,z) + d(z,y) (triangle inequality) — the straight line is the shortest path.
- Definition: d : X × X → ℝ satisfying [m1]–[m4] ⇒ (X, d) is a metric space.

Files: `scene.py` (Manim scene; `self.at(t)` syncs to second t of the voice),
`audio/voice.wav` (cleaned voice track, cut at 4:36.9 at the end of the sentence),
`audio/transcript_ar.json` (rough timestamped transcript used for syncing).

Render: `manim -qh --fps 30 scene.py MetricSpaces`
