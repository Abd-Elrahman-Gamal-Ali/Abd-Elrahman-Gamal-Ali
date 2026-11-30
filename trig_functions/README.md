# Trig functions — sin, cos, tan and sketching

`TrigFunctions.mp4` — 1080p, ~7:26, black background (3Blue1Brown style), narrated with the
teacher's recorded voice (voice note + written script), ending with a name card.

Contents (synced to the narration):
1. sin x — periodic wave, original period [0, 2π]; Domain ℝ, Range [−1, 1], Period 2π, Zeros {kπ, k ∈ ℤ}.
2. cos x — Domain ℝ, Range [−1, 1], Period 2π, Zeros {kπ/2, k odd}.
3. tan x = sin x / cos x — asymptotes at the zeros of cos; Domain ℝ \ {kπ/2, k odd}, Range ℝ, Period π.
4. Sketching: k·trig(x) stretches on the y-axis (2 sin x: −2..2, 3 sin x: −3..3);
   sin(kx) changes the period: new period = standard period / k (sin 2x → π).

`TrigFunctions_with_intro.mp4` — the same lesson with the channel intro (`../channel_intro/ChannelIntro.mp4`) in front, ~7:33, ready for YouTube.

Files: `scene.py`, `audio/voice.wav` (original voice, volume-levelled only — the teacher preferred it unprocessed), `audio/transcript_ar.json` (timestamped transcript used for syncing).
Render: `manim -qh --fps 30 scene.py TrigFunctions`
