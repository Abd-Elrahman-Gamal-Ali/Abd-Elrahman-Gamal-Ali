"""Build audio/voice.wav from the original recording (volume-levelled to -14 LUFS, YouTube's playback loudness), with the teacher's edits:

1. remove the slip at 153.8-162.72 s ("from 0 to pi/2 ... original period")      -> CUT_A, CUT_B
2. silence noisy pauses (breath/rustle) between words in 313.8-317.5 s            -> local gate
"""
import subprocess
import sys

import numpy as np
import soundfile as sf

SRC = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/v6/orig48m.wav"
CUT_A, CUT_B = 153.8, 162.72
GATE_A, GATE_B = 313.8, 317.5

s, sr = sf.read(SRC)
s = s.astype(np.float64)

# 2) local gate: attenuate 20 ms frames quieter than -32 dBFS (pauses), smoothly
a, b = int(GATE_A * sr), int(GATE_B * sr)
seg = s[a:b]
w = int(0.02 * sr)
gain = np.ones(len(seg))
for i in range(0, len(seg), w):
    fr = seg[i:i + w]
    if 20 * np.log10(np.sqrt(np.mean(fr ** 2)) + 1e-12) < -32:
        gain[i:i + w] = 0.08
k = int(0.01 * sr)
gain = np.convolve(gain, np.ones(k) / k, mode="same")
s[a:b] = seg * gain

# 1) cut with a 30 ms crossfade
fa, fb = int(CUT_A * sr), int(CUT_B * sr)
x = int(0.03 * sr)
fade = np.linspace(1, 0, x)
joined = s[fa - x:fa] * fade + s[fb:fb + x] * fade[::-1]
s = np.concatenate([s[:fa - x], joined, s[fb + x:]])

sf.write("audio/_edited.wav", s.astype(np.float32), sr)
# two-pass loudness normalisation to -14 LUFS (YouTube's playback loudness), true peak <= -1.5 dBTP
import json
first = subprocess.run(["ffmpeg", "-hide_banner", "-i", "audio/_edited.wav", "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
m = json.loads(first[first.rindex("{"):first.rindex("}") + 1])
flt = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
       f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "audio/_edited.wav", "-af", flt,
                "-ar", "48000", "-ac", "1", "audio/voice.wav"], check=True)
print("duration", len(s) / sr)
