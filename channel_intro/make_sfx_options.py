"""Alternative intro sound designs (no musical instruments, no melody).

    python make_sfx_options.py [name ...]   # writes sfx_<name>.wav (default: all options)
    options: paper, drops, cinematic, clock, typewriter, digital, rain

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


# ---------------------------------------------------------------- D) clock ticking
def clock():
    T = Track(61)

    def tick(bright=1.0):
        sec = 0.03
        n = int(sec * SR)
        tt = np.arange(n) / SR
        return filt(T.noise(sec), "band", [1500, 7000]) * np.exp(-tt * 260) * bright

    # ticks accelerate towards the impact (tick ... tock ... faster)
    t, gap, k = 0.25, 0.42, 0
    while t < IMPACT - 0.04:
        T.put(tick(1.0 if k % 2 == 0 else 0.7), t, 0.6)
        t += gap
        gap = max(0.07, gap * 0.86)
        k += 1
    T.boom(IMPACT, gain=2.9, cutoff=100, length=2.2, decay=6)
    # calm, slow ticks after the name appears
    for i, st in enumerate(np.arange(IMPACT + 0.6, DUR - 0.5, 0.5)):
        T.put(tick(0.8 if i % 2 == 0 else 0.55), st, 0.35 * np.exp(-0.15 * i))
    T.save("sfx_clock.wav")


# ---------------------------------------------------------------- E) typewriter
def typewriter():
    T = Track(73)

    def key():
        sec = 0.05
        n = int(sec * SR)
        tt = np.arange(n) / SR
        strike = filt(T.noise(sec), "band", [800, 5000]) * np.exp(-tt * 140)
        clack = filt(T.noise(sec), "band", [2500, 9000]) * np.exp(-tt * 300) * 0.6
        return strike + clack

    for st in np.arange(0.6, 2.95, 0.085) + T.rng.normal(0, 0.012, len(np.arange(0.6, 2.95, 0.085))):
        T.put(key(), st, T.rng.uniform(0.25, 0.45))
    # carriage-return slide (noise sweep) + impact
    sec = 0.4
    n = int(sec * SR)
    slide = filt(T.noise(sec), "band", [600, 4000]) * np.linspace(0.2, 1, n) * np.exp(-np.linspace(0, 1.5, n))
    T.put(slide, IMPACT - 0.3, 0.6)
    T.boom(IMPACT + 0.05, gain=2.2, cutoff=130, length=1.5, decay=8)
    # a few final keystrokes under the underline sweep
    for st in (4.05, 4.25, 4.45, 4.6):
        T.put(key(), st, 0.22)
    T.save("sfx_typewriter.wav")


# ---------------------------------------------------------------- F) digital
def digital():
    T = Track(89)

    def blip(sec=0.04, lo=2000, hi=9000, crush=8):
        n = int(sec * SR)
        x = filt(T.noise(sec), "band", [lo, hi])
        x = np.repeat(x[::crush], crush)[:n]           # sample-and-hold "bitcrush" texture
        env = np.exp(-np.linspace(0, 6, n))
        return x * env

    for st in np.sort(T.rng.uniform(0.5, 2.95, 55)):
        T.put(blip(T.rng.uniform(0.02, 0.06), crush=T.rng.choice([4, 8, 16])), st, T.rng.uniform(0.12, 0.3))
    for st in (0.6, 1.2, 2.15):                         # glitch bursts at each morph
        T.put(blip(0.18, 500, 6000, crush=24), st, 0.5)
    # data "charge-up" sweep into the impact
    sec = 0.7
    n = int(sec * SR)
    x = filt(T.noise(sec), "band", [1000, 8000])
    crush = np.linspace(40, 2, n).astype(int)
    y = np.array([x[i - i % c] for i, c in enumerate(crush)])
    T.put(y * np.linspace(0, 1, n) ** 2, IMPACT - 0.7, 0.5)
    T.boom(IMPACT, gain=2.8, cutoff=95, length=2.0, decay=6)
    T.put(blip(0.9, 800, 6000, crush=6) * 0.5, 4.0, 0.3)
    T.save("sfx_digital.wav")


# ---------------------------------------------------------------- G) rain & thunder
def rain():
    T = Track(97)
    n = T.n
    tt = np.arange(n) / SR
    bed = filt(T.noise(DUR), "band", [1200, 9000]) * 0.25
    env = np.clip(tt / 0.8, 0, 1) * np.clip((DUR - tt) / 1.0, 0, 1)
    T.out += bed * env * 0.5
    for st in T.rng.uniform(0.1, DUR - 0.4, 260):         # individual raindrops
        sec = 0.012
        m = int(sec * SR)
        T.put(filt(T.noise(sec), "high", 3500) * np.exp(-np.linspace(0, 7, m)), st, T.rng.uniform(0.02, 0.08))
    # distant thunder rolling in: slow low rumble swelling up to the impact, then a closer crack
    sec = 2.2
    m = int(sec * SR)
    roll = filt(T.noise(sec), "low", 140) * np.linspace(0, 1, m) ** 2
    T.put(roll, IMPACT - 2.2, 1.4)
    crack = filt(T.noise(0.25), "band", [300, 4000]) * np.exp(-np.linspace(0, 10, int(0.25 * SR)))
    T.put(crack, IMPACT, 0.6)
    T.boom(IMPACT, gain=3.0, cutoff=120, length=3.0, decay=4)
    T.save("sfx_rain.wav")


OPTIONS = {"paper": paper, "drops": drops, "cinematic": cinematic,
           "clock": clock, "typewriter": typewriter, "digital": digital, "rain": rain}

if __name__ == "__main__":
    import sys
    for name in (sys.argv[1:] or OPTIONS):
        OPTIONS[name]()
