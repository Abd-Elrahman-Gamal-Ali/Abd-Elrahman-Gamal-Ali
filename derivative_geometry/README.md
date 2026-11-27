# Geometric Meaning of the Derivative (Manim + English voice-over)

`DerivativeGeometry.mp4` — 1080p, ~5 min, black background, ends with a name card. Contents:
1. Geometric meaning: f'(a) = slope of the tangent line y = mx + c at x = a (with a moving-point demo).
2. Problem 12 Q1: tangent to y = x² + ln x at (1,1)  →  **y = 3x − 2**
3. Problem 12 Q2: point where a tangent with slope 3 touches y = e^{2x} − 2e^x + 3x  →  **(0, −1)**

## Files
- `narration.py` — English voice-over script (edit text here).
- `make_audio.py` — generates `audio/*.wav` offline with Kokoro TTS + `audio/durations.json`.
- `scene.py` — the Manim scene; each animation block is synced to its narration segment.

## Rebuild
```bash
pip install manim kokoro-onnx soundfile
# model files: kokoro-v1.0.onnx and voices-v1.0.bin from
# https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
python make_audio.py --model kokoro-v1.0.onnx --voices voices-v1.0.bin   # --voice am_michael (default)
manim -qh --fps 30 scene.py DerivativeGeometry
```
