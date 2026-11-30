"""Generate the intro sound (version 3): chalk on a blackboard.

No musical instruments, no melody, no pitched tones — everything is shaped noise:
- 0.6-1.2 s : four short chalk strokes as the diamond (l^1 ball) is drawn, one per side
- 1.2-2.0 s : a longer, curving chalk stroke as it morphs into the circle (l^2)
- 2.15-3.0 s: another chalk stroke as it morphs into the square (l^inf)
- 3.0 s     : a deep soft impact as the name appears
- 4.0-5.0 s : a final chalk line along the underline (with the light sweep)
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 7.8
IMPACT = 3.0
rng = np.random.default_rng(5)
n_total = int(SR * DUR)
out = np.zeros(n_total)


def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, btype=kind, fs=SR, output="sos"), x)


def put(sig, start, gain=1.0):
    s = int(start * SR)
    e = min(n_total, s + len(sig))
    out[s:e] += gain * sig[:e - s]


def chalk(length, pressure=1.0, speed_wobble=3.0):
    """A chalk stroke: gritty band-limited noise with a rough, grainy amplitude texture."""
    n = int(length * SR)
    base = filt(rng.standard_normal(n), "band", [1800, 9000])
    # grain: random amplitude jitter (chalk catching on the board), ~150-300 Hz roughness
    g = np.abs(filt(rng.standard_normal(n), "low", 250))
    g = g / (g.max() + 1e-9)
    grain = 0.35 + 0.65 * g
    # slow pressure variation along the stroke
    tt = np.linspace(0, 1, n)
    press = 0.75 + 0.25 * np.sin(2 * np.pi * speed_wobble * tt + rng.uniform(0, 6))
    # stroke envelope: quick attack, sustain, short release
    a, r = int(0.015 * SR), int(0.05 * SR)
    env = np.ones(n)
    env[:a] = np.linspace(0, 1, a)
    env[-r:] = np.linspace(1, 0, r)
    tap = np.zeros(n)                       # small "tap" when the chalk touches the board
    k = int(0.01 * SR)
    tap[:k] = filt(rng.standard_normal(k), "band", [600, 3000]) * np.exp(-np.linspace(0, 6, k)) * 2.5
    return pressure * (base * grain * press * env + tap)


# diamond: four short strokes (one per side)
for i, st in enumerate((0.62, 0.77, 0.92, 1.06)):
    put(chalk(0.13, pressure=rng.uniform(0.8, 1.0)), st, gain=0.5)
# morph to circle: one long curving stroke
put(chalk(0.75, pressure=0.85, speed_wobble=2.0), 1.22, gain=0.45)
# morph to square: a firmer stroke, a little faster
put(chalk(0.8, pressure=1.0, speed_wobble=4.0), 2.17, gain=0.48)

# deep soft impact as the name appears (low-passed noise, no tone)
n = int(2.0 * SR)
boom = filt(rng.standard_normal(n), "low", 110)
boom_env = np.exp(-np.linspace(0, 7, n)) * np.clip(np.linspace(0, 60, n), 0, 1)
put(boom * boom_env, IMPACT, gain=2.8)
# tiny chalk-dust settle after the impact
for tt in rng.uniform(IMPACT + 0.05, IMPACT + 0.9, 18):
    k = int(0.012 * SR)
    dust = filt(rng.standard_normal(k), "high", 5000) * np.exp(-np.linspace(0, 8, k))
    put(dust, tt, gain=rng.uniform(0.03, 0.08))

# final chalk line along the underline (matches the light sweep, 4.0-5.0 s)
put(chalk(0.95, pressure=0.7, speed_wobble=1.5), 4.02, gain=0.4)

out = filt(out, "high", 35)
out *= 0.75 / np.max(np.abs(out))
fade = int(0.3 * SR)
out[-fade:] *= np.linspace(1, 0, fade)
sf.write(Path(__file__).with_name("intro_sfx.wav"), out.astype(np.float32), SR)
print("ok", len(out) / SR)
