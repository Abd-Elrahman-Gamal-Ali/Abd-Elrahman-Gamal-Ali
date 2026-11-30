"""Generate the intro sound (version 2): natural, noise-based effects only.

No musical instruments, no melody, no pitched tones — everything is shaped noise:
- 0.0-7.8 s : soft wind bed (low-passed noise, slowly breathing)
- sparkles  : tiny airy ticks whose density grows as the unit balls morph (accents at each morph)
- 2.2-3.0 s : a rising "breath" swell into the name
- 3.0 s     : deep soft impact as the name appears, with a long airy tail
- end       : everything fades out together
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 7.8
IMPACT = 3.0
MORPHS = (0.6, 1.2, 2.15)          # moments when the unit ball changes shape
rng = np.random.default_rng(11)
n_total = int(SR * DUR)
t = np.arange(n_total) / SR
out = np.zeros(n_total)


def filt(x, kind, f):
    return sosfilt(butter(2, f, btype=kind, fs=SR, output="sos"), x)


def put(sig, start, gain=1.0):
    s = int(start * SR)
    e = min(n_total, s + len(sig))
    out[s:e] += gain * sig[:e - s]


# 1) wind bed: low-passed noise with a slow breathing envelope
wind = filt(filt(rng.standard_normal(n_total), "low", 700), "high", 60)
breath = 0.55 + 0.45 * np.sin(2 * np.pi * 0.22 * t - 1.2)
env = np.clip(t / 0.8, 0, 1) * np.clip((DUR - t) / 1.2, 0, 1)
out += 0.35 * wind * breath * env

# 2) sparkles: very short high-passed noise ticks, denser towards the impact
tick_len = int(0.025 * SR)
tick_env = np.exp(-np.linspace(0, 10, tick_len))
times = []
for _ in range(140):
    u = rng.random() ** 0.6                      # bias towards later times
    times.append(0.3 + u * (IMPACT - 0.3))
for m in MORPHS:                                 # small clusters at each morph
    times += list(m + rng.normal(0, 0.05, 10))
for tt in times:
    tick = filt(rng.standard_normal(tick_len), "high", 5000) * tick_env
    put(tick, tt, gain=rng.uniform(0.05, 0.16))
for tt in rng.uniform(IMPACT, IMPACT + 1.6, 40):  # a few fading sparkles after the impact
    tick = filt(rng.standard_normal(tick_len), "high", 6000) * tick_env
    put(tick, tt, gain=rng.uniform(0.02, 0.07) * np.exp(-(tt - IMPACT)))

# 3) soft swishes at each morph (band-limited noise puffs)
for m in MORPHS:
    n = int(0.35 * SR)
    puff = filt(rng.standard_normal(n), "band", [900, 4000]) * np.sin(np.linspace(0, np.pi, n)) ** 2
    put(puff, m - 0.1, gain=0.22)

# 4) rising breath into the name
n = int(0.8 * SR)
rise = filt(rng.standard_normal(n), "band", [400, 6000]) * np.linspace(0, 1, n) ** 2.5
put(rise, IMPACT - 0.8, gain=0.45)

# 5) deep soft impact + airy tail
n = int(2.2 * SR)
boom = filt(rng.standard_normal(n), "low", 120)
boom_env = np.exp(-np.linspace(0, 7, n)) * np.clip(np.linspace(0, 60, n), 0, 1)
put(boom * boom_env, IMPACT, gain=2.6)
tail = filt(rng.standard_normal(n), "band", [2500, 10000]) * np.exp(-np.linspace(0, 4, n)) * np.clip(np.linspace(0, 20, n), 0, 1)
put(tail, IMPACT, gain=0.22)

out = filt(out, "high", 35)
out *= 0.75 / np.max(np.abs(out))
fade = int(0.4 * SR)
out[-fade:] *= np.linspace(1, 0, fade)
sf.write(Path(__file__).with_name("intro_sfx.wav"), out.astype(np.float32), SR)
print("ok", len(out) / SR)
