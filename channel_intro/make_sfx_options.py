"""Alternative intro sound designs (no musical instruments, no melody).

    python make_sfx_options.py            # writes sfx_paper.wav, sfx_drops.wav, sfx_cinematic.wav

Event times match intro.py: diamond drawn 0.6-1.2 s, morph to circle 1.2-2.0 s,
morph to square 2.15-3.0 s, name appears at 3.0 s, light sweep 4.0-5.0 s, fade-out ~6.9-7.8 s.
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 7.8
IMPACT = 3.0
HERE = Path(__file__).parent


def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, btype=kind, fs=SR, output="sos"), x)


class Track:
    def __init__(self, seed):
        self.rng = np.random.default_rng(seed)
        self.n = int(SR * DUR)
        self.out = np.zeros(self.n)

    def noise(self, sec):
        return self.rng.standard_normal(int(sec * SR))

    def put(self, sig, start, gain=1.0):
        s = int(start * SR)
        e = min(self.n, s + len(sig))
        if e > s:
            self.out[s:e] += gain * sig[:e - s]

    def boom(self, start, gain=2.6, cutoff=110, length=2.0, decay=7):
        n = int(length * SR)
        b = filt(self.noise(length), "low", cutoff)
        env = np.exp(-np.linspace(0, decay, n)) * np.clip(np.linspace(0, 60, n), 0, 1)
        self.put(b * env, start, gain)

    def save(self, name, peak=0.75):
        o = filt(self.out, "high", 30)
        o *= peak / np.max(np.abs(o))
        f = int(0.3 * SR)
        o[-f:] *= np.linspace(1, 0, f)
        sf.write(HERE / name, o.astype(np.float32), SR)
        print("wrote", name)


# ---------------------------------------------------------------- A) pen & paper
def paper():
    T = Track(21)

    def pen(sec, gain, speed=9.0):
        n = int(sec * SR)
        base = filt(T.noise(sec), "band", [700, 5500])
        tt = np.linspace(0, sec, n)
        # quick back-and-forth pen motion: rhythmic amplitude modulation + fine grain
        motion = 0.45 + 0.55 * np.abs(np.sin(np.pi * speed * tt + T.rng.uniform(0, 3)))
        grain = 0.6 + 0.4 * np.abs(filt(T.noise(sec), "low", 120)) / 0.05
        grain = np.clip(grain, 0, 1.6)
        env = np.clip(tt / 0.02, 0, 1) * np.clip((sec - tt) / 0.04, 0, 1)
        T.put(base * motion * grain * env, 0, 0)  # (no-op, keeps API symmetric)
        return gain * base * motion * grain * env

    for st in (0.62, 0.77, 0.92, 1.06):
        T.put(pen(0.12, 0.35, speed=6), st)
    T.put(pen(0.75, 0.3, speed=7), 1.22)
    T.put(pen(0.8, 0.32, speed=10), 2.17)

    # page turn at the impact: fluttering band noise + soft landing thud
    sec = 0.45
    n = int(sec * SR)
    tt = np.linspace(0, sec, n)
    flutter = 0.5 + 0.5 * np.sin(2 * np.pi * (25 + 30 * tt / sec) * tt)
    body = filt(T.noise(sec), "band", [400, 7000]) * flutter * np.sin(np.pi * tt / sec) ** 1.5
    T.put(body, IMPACT - 0.35, 0.9)
    T.boom(IMPACT + 0.08, gain=1.8, cutoff=140, length=1.2, decay=9)
    # underline: one smooth pen line
    T.put(pen(0.9, 0.25, speed=2.5), 4.02)
    T.save("sfx_paper.wav")


# ---------------------------------------------------------------- B) water drops
def drops():
    T = Track(33)

    def drop(f0, f1, length=0.12, decay=30):
        n = int(length * SR)
        tt = np.arange(n) / SR
        f = f0 + (f1 - f0) * (1 - np.exp(-tt * 40))         # fast upward chirp = "plink" of a drop
        phase = 2 * np.pi * np.cumsum(f) / SR
        body = np.sin(phase) * np.exp(-tt * decay)
        click = filt(T.rng.standard_normal(n), "high", 3000) * np.exp(-tt * 400) * 0.4
        return body + click

    for st in (0.62, 0.77, 0.92, 1.06):
        f0 = T.rng.uniform(500, 800)
        T.put(drop(f0, f0 * 2.2), st, 0.35)
    for st in (1.3, 1.6, 1.85):
        f0 = T.rng.uniform(450, 700)
        T.put(drop(f0, f0 * 2.0), st, 0.28)
    for st in (2.25, 2.5, 2.75):
        f0 = T.rng.uniform(600, 900)
        T.put(drop(f0, f0 * 2.4), st, 0.3)
    # big drop + ripples at the impact
    T.put(drop(220, 520, length=0.4, decay=10), IMPACT, 0.8)
    T.boom(IMPACT, gain=1.6, cutoff=100, length=1.6, decay=8)
    for k, st in enumerate(np.linspace(IMPACT + 0.25, IMPACT + 1.6, 7)):
        f0 = T.rng.uniform(700, 1100)
        T.put(drop(f0, f0 * 1.8, length=0.1), st, 0.18 * np.exp(-0.4 * k))
    # soft stream-like texture under the underline sweep
    sec = 1.0
    n = int(sec * SR)
    stream = filt(T.noise(sec), "band", [1500, 6000]) * np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    T.put(stream, 4.0, 0.12)
    T.save("sfx_drops.wav")


# ---------------------------------------------------------------- C) cinematic
def cinematic():
    T = Track(47)
    # deep rising rumble 0 -> impact
    sec = IMPACT
    n = int(sec * SR)
    tt = np.linspace(0, 1, n)
    rumble = filt(T.noise(sec), "low", 90) * (0.15 + 0.85 * tt ** 1.6)
    T.put(rumble, 0, 1.6)
    # riser: band noise whose band climbs, getting louder (no pitch, just "air")
    riser = np.zeros(n)
    noise = T.noise(sec)
    block = 2048
    for i in range(0, n, block):
        p = i / n
        lo = 300 + 4000 * p ** 2
        seg = filt(noise[max(0, i - 4096):i + block], "band", [lo, min(lo * 2.5, 20000)])
        riser[i:i + block] = seg[-len(riser[i:i + block]):]
    T.put(riser * tt ** 2.2, 0, 0.5)
    # soft "breaths" at each morph
    for st in (0.6, 1.2, 2.15):
        s2 = 0.4
        m = int(s2 * SR)
        T.put(filt(T.noise(s2), "band", [600, 3500]) * np.sin(np.linspace(0, np.pi, m)) ** 2, st - 0.05, 0.25)
    # impact: deep hit + mid "thump" + long airy shimmer tail
    T.boom(IMPACT, gain=3.2, cutoff=90, length=2.6, decay=5)
    T.boom(IMPACT, gain=0.8, cutoff=400, length=0.5, decay=12)
    sec = 3.6
    m = int(sec * SR)
    tail = filt(T.noise(sec), "band", [3000, 12000]) * np.exp(-np.linspace(0, 3.5, m)) * np.clip(np.linspace(0, 15, m), 0, 1)
    T.put(tail, IMPACT, 0.3)
    # gentle swoosh with the light sweep
    s3 = 1.0
    m = int(s3 * SR)
    T.put(filt(T.noise(s3), "band", [800, 6000]) * np.sin(np.linspace(0, np.pi, m)) ** 3, 4.0, 0.2)
    T.save("sfx_cinematic.wav")


if __name__ == "__main__":
    paper()
    drops()
    cinematic()
