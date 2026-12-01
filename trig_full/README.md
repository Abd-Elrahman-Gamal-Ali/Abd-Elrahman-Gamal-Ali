# Trig functions — full lesson with worked problems

**`TrigFull_youtube_1440p60.mp4` — the YouTube upload**: 2560×1440, 60 fps, H.264 CRF 16 (slow, tune=animation),
AAC 320 kbps, voice at −14 LUFS. Not stored in git (180 MB > GitHub's 100 MB limit); rebuild it as described below.
Thumbnail and description with chapters: `youtube/`.

`TrigFull_with_intro.mp4` — earlier 1080p30 version, ~15:26: channel intro
("Abdelrahman Gamal — Exploring the Beauty of Mathematics") + the full lesson.
`TrigFull.mp4` is the lesson alone. Black background (3Blue1Brown style), the teacher's own voice
(volume-levelled only), ending with the name card "Abdelrahman Gamal — Exploring the Beauty of Mathematics".

Contents (synced to the narration):
1. Introduction — trig functions are periodic; sin, cos, tan.
2. sin x — original period, Domain ℝ, Range [−1, 1], Period 2π, Zeros {kπ, k ∈ ℤ}.
3. cos x — Domain ℝ, Range [−1, 1], Period 2π, Zeros {kπ/2, k odd}.
4. tan x = sin x / cos x — asymptotes at the zeros of cos; Domain ℝ \ {kπ/2, k odd}, Range ℝ, Period π.
5. Sketching — vertical scaling k·trig(x) (range), horizontal scaling trig(kx) (new period = standard/k).
6. Problem 6 — (a) sin(x + π/2): shift left by π/2, equals cos x; (b) cos(3x) + 1: period 2π/3, shift up 1, range [0, 2].
7. |sin x| (range [0, 1], period π) and −|tan x| (range (−∞, 0]).
8. Problem 7 — (a) x = −1, 2, nπ; (b) zeros kπ/3; (c) period π/2; (d) range [−3, 3].

Edits from the teacher's review notes:
- removed the slip at 2:43 (recording 153.8–162.7 s); `scene.py` maps all later cue times across the cut
- silenced a breath/rustle noise around 5:23 (recording 313.8–317.5 s, pauses only)
- tan domain text wrapped so "denominator" fits; "these points are excluded" no longer overlaps (red ✕ on the axis)
- horizontal scaling rule written as f(x) = trig(kx); Problem 7(b) answer written as nπ/3, n ∈ ℤ
- end card matches the intro

Files: `scene.py`, `make_audio.py` (builds `audio/voice.wav` with the cut and the noise fix), `audio/voice.wav`, `audio/transcript_ar.json` (timestamped transcript used for syncing).
Render: `python make_audio.py && manim -qp scene.py TrigFull` (1440p60; `manim.cfg` sets CRF 12 for the intermediate render),
then join with `../channel_intro` (rendered with `-qp`, sound `intro_sfx_yt.wav`) and encode with libx264 CRF 16.
