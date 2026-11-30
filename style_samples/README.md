# Style samples — the same excerpt in different visual styles

The opening of the trig functions lesson (sin x, lesson seconds 7.4–51.9, the teacher's own voice)
rendered in several styles, to choose a look for future videos:

| File | Style |
|---|---|
| `videos/Current3B1BStyle.mp4` | current 3Blue1Brown style (cut from the lesson, for reference) |
| `videos/ChalkboardStyle.mp4` | green chalkboard texture, chalk colours, hand-drawn wobble, Kalam handwriting font |
| `videos/NotebookStyle.mp4` | cream grid paper with red margin, green/brown/red/blue ink like the handwritten notes, Caveat font |
| `videos/ModernStyle.mp4` | navy gradient, rounded cards and chips, amber/indigo/teal palette, Inter font |

Render: `python make_backgrounds.py && manim -qh --fps 30 samples.py ChalkboardStyle NotebookStyle ModernStyle`
Fonts: Kalam and Caveat (Google Fonts, OFL) in `~/.fonts`; Inter from `fonts-inter`.
