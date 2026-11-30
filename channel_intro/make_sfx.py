"""Generate the intro sound: noise-based effects only (no instruments, no melody, no tones).

- 0.0-3.0 s : soft rising "whoosh" while the unit balls morph
- 3.0 s     : soft airy "impact" (low-passed noise burst) as the name appears
- 3.0-6.2 s : gentle airy swell that fades away
- 6.6-7.7 s : quiet outgoing whoosh
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 7.8
IMPACT = 3.0
rng = np.random.default_rng(7)
t = np.arange(int(SR * DUR)) / SR
out = np.zeros_like(t)


def band(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)


def sweep_whoosh(start, length, f0, f1, gain):
    n = int(length * SR)
    noise = rng.standard_normal(n)
    y = np.zeros(n)
    block = 1024
    for i in range(0, n, block):
        p = i / n
        fc = f0 * (f1 / f0) ** p
        seg = band(noise[max(0, i - 2048):i + block], fc * 0.6, min(fc * 1.6, SR / 2 - 100))
        y[i:i + block] = seg[-len(y[i:i + block]):]
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    s = int(start * SR)
    out[s:s + n] += gain * y * env


# 1) rising whoosh
sweep_whoosh(0.1, IMPACT, 250, 3000, 0.55)
# 2) soft impact: low-passed noise burst with fast decay
n = int(1.6 * SR)
burst = sosfilt(butter(2, 180, btype="low", fs=SR, output="sos"), rng.standard_normal(n))
env = np.exp(-np.linspace(0, 9, n)) * np.clip(np.linspace(0, 40, n), 0, 1)
s = int(IMPACT * SR)
out[s:s + n] += 2.2 * burst * env
# 3) airy swell (high band noise) fading away
n = int(3.2 * SR)
air = band(rng.standard_normal(n), 3000, 9000)
env = np.clip(np.linspace(0, 6, n), 0, 1) * np.exp(-np.linspace(0, 3.2, n))
out[s:s + n] += 0.35 * air * env
# 4) outgoing whoosh
sweep_whoosh(DUR - 1.15, 1.05, 2500, 400, 0.35)

out = sosfilt(butter(2, 40, btype="high", fs=SR, output="sos"), out)
out *= 0.7 / np.max(np.abs(out))
fade = int(0.05 * SR)
out[-fade:] *= np.linspace(1, 0, fade)
Path(__file__).with_name("intro_sfx.wav").write_bytes(b"")
sf.write(Path(__file__).with_name("intro_sfx.wav"), out.astype(np.float32), SR)
print("ok", len(out) / SR)
