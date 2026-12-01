# Prompt for making a new YouTube lesson video

Copy everything below the line into a new conversation, then attach your files
(or paste a Google Drive link for large files).

---

I'm Abdelrahman Gamal, a mathematics teaching assistant (my research is in functional analysis).
I'm attaching **[an audio recording of my explanation]** and **[my handwritten notes / script (PDF or images)]**.
Please turn them into a YouTube lesson video with Manim, exactly like my previous videos
(see the repository `Abd-Elrahman-Gamal-Ali/Abd-Elrahman-Gamal-Ali`, especially the folders
`trig_full/` and `channel_intro/`, and reuse their code).

**Content and sync**
- Follow my notes and my recording, in the same order. Don't add topics I didn't explain.
- Transcribe my voice (it's Egyptian Arabic mixed with English math terms) to get timestamps, and time
  every animation to the moment I talk about it (`self.at(t)` style, as in `trig_full/scene.py`).
- On-screen text in **English**; math typeset in LaTeX.
- [Optional: only use the recording up to minute mm:ss / skip the part about ...]

**Visual style**
- 3Blue1Brown style: black background, white text, colours blue #58C4DD, green #83C167,
  red #FC6255, yellow #FFFF00, gold #F0AC5F.
- Clean layout: nothing cut off at the screen edges, no overlapping text or labels. Check still frames
  of every section before the final render.

**Sound**
- Use **my original voice with no noise removal or EQ**, only volume-levelled with two-pass loudnorm to
  **−14 LUFS** (true peak −1.5 dBTP).
- No music anywhere.

**Intro and ending**
- Start with my channel intro from `channel_intro/` (ℓᵖ unit balls morphing, chalk sound effects,
  text "**Abdelrahman Gamal**" / "**Exploring the Beauty of Mathematics**").
- End with the same text as a name card.

**YouTube quality**
- Render at **2560×1440, 60 fps** (`manim -qp` with a `manim.cfg` setting CRF 12), then join intro +
  lesson and encode the final file with libx264 CRF 16, preset slow, tune animation, keyframe every
  30 frames, AAC 320 kbps 48 kHz stereo, `+faststart`.
- Also give me: a **thumbnail** (1280×720, same style, with the title, the key formula or graphs, and
  my name) and a **description** with a short summary and **chapter timestamps** that match the final
  video. No subtitles.

**Delivery**
- Send me the final video, the thumbnail and the description.
- Save the code and files in a new folder in my repository and push it (videos over 100 MB stay out of
  git, and I'll download them from the chat).
- After I watch it, I'll send review notes with timestamps from the final video (for example: trim a
  slip, fix overlapping text, remove a noise). Apply them the same way as last time.

**Getting my files**
- Small files: attached directly.
- Large files (over 30 MB): a Google Drive link shared as "Anyone with the link". You may download it
  from Drive (the hosts `drive.google.com` and `drive.usercontent.google.com` are allowed in my
  environment).

**Setup notes from previous sessions** (to save time)
- Manim needs a virtualenv (Debian's setuptools breaks the build): `python3 -m venv /opt/mvenv &&
  /opt/mvenv/bin/pip install manim`, plus `apt-get install libpango1.0-dev pkg-config texlive-latex-base
  texlive-latex-extra texlive-fonts-recommended dvisvgm cm-super`.
- Transcription that works offline here: sherpa-onnx + Whisper "small" and the silero VAD model, both
  downloaded from the `k2-fsa/sherpa-onnx` GitHub releases (Hugging Face is blocked).
