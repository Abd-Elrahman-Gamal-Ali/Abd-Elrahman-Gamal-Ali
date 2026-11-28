# Continuity & Differentiability — geometric meaning of the derivative

`ContinuityDifferentiability.mp4` — 1080p, ~5:52, black background (3Blue1Brown style),
narrated with the teacher's own recorded voice, ending with a name card.

Contents (synced to the narration):
1. Geometric meaning: f'(a) = slope of the tangent line y = mx + c at x = a.
2. When f is **not** differentiable at a point a:
   1. Discontinuity (jump: left limit ≠ right limit, no tangent).
   2. Sharp points (continuous but no unique tangent) → Continuous ⇏ Differentiable, Differentiable ⇒ Continuous.
   3. Vertical tangent (f(x) = √x at 0: f'(a) = 1/(2√a) → ∞, tangent becomes the y-axis, slope undefined).

Files: `scene.py` (Manim scene; `self.at(t)` syncs to second t of the voice),
`audio/voice.wav` (cleaned voice track), `audio/transcript_ar.json` (rough timestamped transcript used for syncing).

Render: `manim -qh --fps 30 scene.py ContinuityDifferentiability`
