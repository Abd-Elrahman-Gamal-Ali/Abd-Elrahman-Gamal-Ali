# Channel intro — عبد الرحمن جمال (Abd-Elrahman Gamal)

`ChannelIntro.mp4` — 1080p, ~7 s, black background (3Blue1Brown style), Arabic text.

- A blue curve draws itself with a yellow tangent sliding along it (geometric meaning of the derivative).
- The curve flattens into a green underline while the name **عبد الرحمن جمال** rises in (Noto Kufi Arabic),
  then **معيد بقسم الرياضيات** appears (Noto Naskh Arabic).
- Sound: noise-based effects only (soft whoosh, airy swell) — no musical instruments, no melody.

Files: `intro.py` (Manim scene), `make_sfx.py` (generates `intro_sfx.wav`).
Render: `python make_sfx.py && manim -qh --fps 30 intro.py ChannelIntro`
Fonts: `apt-get install fonts-noto-core` (provides Noto Kufi/Naskh Arabic).
