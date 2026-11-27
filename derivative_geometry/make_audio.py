"""Generate the English voice-over (offline, Kokoro TTS) for every narration segment.

Usage:
    python make_audio.py [--model PATH] [--voices PATH] [--voice am_michael]

Writes audio/<key>.wav and audio/durations.json, which scene.py reads to sync animations.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

from narration import NARRATION

HERE = Path(__file__).parent

parser = argparse.ArgumentParser()
parser.add_argument("--model", default="/opt/kokoro/kokoro-v1.0.onnx")
parser.add_argument("--voices", default="/opt/kokoro/voices-v1.0.bin")
parser.add_argument("--voice", default="am_michael")
parser.add_argument("--speed", type=float, default=0.95)
args = parser.parse_args()

out = HERE / "audio"
out.mkdir(exist_ok=True)
kokoro = Kokoro(args.model, args.voices)

durations = {}
for key, text in NARRATION.items():
    samples, sr = kokoro.create(text, voice=args.voice, speed=args.speed, lang="en-us")
    samples = np.asarray(samples, dtype=np.float32)
    sf.write(out / f"{key}.wav", samples, sr)
    durations[key] = round(len(samples) / sr, 3)
    print(f"{key:10s} {durations[key]:6.2f}s")

(out / "durations.json").write_text(json.dumps(durations, indent=2))
print(f"Total narration: {sum(durations.values()):.1f}s")
