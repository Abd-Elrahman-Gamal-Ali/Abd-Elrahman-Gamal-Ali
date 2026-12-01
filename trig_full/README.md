# Trig functions — full lesson with worked problems

`TrigFull_with_intro.mp4` — 1080p, ~15:35, ready for YouTube: channel intro
("Abdelrahman Gamal — Exploring the Beauty of Mathematics") + the full lesson.
`TrigFull.mp4` is the lesson alone. Black background (3Blue1Brown style), the teacher's own voice
(volume-levelled only), ending with the name card.

Contents (synced to the narration):
1. Introduction — trig functions are periodic; sin, cos, tan.
2. sin x — original period, Domain ℝ, Range [−1, 1], Period 2π, Zeros {kπ, k ∈ ℤ}.
3. cos x — Domain ℝ, Range [−1, 1], Period 2π, Zeros {kπ/2, k odd}.
4. tan x = sin x / cos x — asymptotes at the zeros of cos; Domain ℝ \ {kπ/2, k odd}, Range ℝ, Period π.
5. Sketching — vertical scaling k·trig(x) (range), horizontal scaling trig(kx) (new period = standard/k).
6. Problem 6 — (a) sin(x + π/2): shift left by π/2, equals cos x; (b) cos(3x) + 1: period 2π/3, shift up 1, range [0, 2].
7. |sin x| (range [0, 1], period π) and −|tan x| (range (−∞, 0]).
8. Problem 7 — (a) x = −1, 2, nπ; (b) zeros kπ/3; (c) period π/2; (d) range [−3, 3].

Files: `scene.py`, `audio/voice.wav`, `audio/transcript_ar.json` (timestamped transcript used for syncing).
Render: `manim -qh --fps 30 scene.py TrigFull`
