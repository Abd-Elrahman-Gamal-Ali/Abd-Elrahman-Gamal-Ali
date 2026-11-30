# Channel intro — عبد الرحمن جمال (Abd-Elrahman Gamal)

`ChannelIntro.mp4` — 1080p, ~8 s, black background (3Blue1Brown style), Arabic text.

- Functional-analysis theme: the unit ball of ℓᵖ morphs from p = 1 (diamond) to p = 2 (circle) to p → ∞ (square),
  with faint symbols in the background (⟨f,g⟩, ‖T‖, Lᵖ(μ), ℓ², X*, ℋ, σ(T), T: X → Y, …).
- The unit ball flattens into a green underline while the name **عبد الرحمن جمال** rises in (Noto Kufi Arabic).
- Sound (v2): natural noise-based effects only — soft wind bed, light sparkles at each morph, a rising breath
  and a deep soft impact as the name appears. No musical instruments, no melody, no pitched tones.

Files: `intro.py` (Manim scene), `make_sfx.py` (generates `intro_sfx.wav`).
Render: `python make_sfx.py && manim -qh --fps 30 intro.py ChannelIntro`
Fonts: `apt-get install fonts-noto-core` (provides Noto Kufi/Naskh Arabic).
