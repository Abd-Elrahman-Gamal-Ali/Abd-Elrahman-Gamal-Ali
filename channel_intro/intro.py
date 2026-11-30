"""7-second YouTube channel intro for "Abd-Elrahman Gamal" (Arabic text, 3Blue1Brown style).

A curve draws itself with a tangent line sliding along it (the geometric meaning of the
derivative), then morphs into the channel name in Arabic.

Render:
    python make_sfx.py                      # noise-only sound effects (no music/instruments)
    manim -qh --fps 30 intro.py ChannelIntro
"""
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
config.background_color = "#000000"
BLUE_3B = "#58C4DD"
GREEN_3B = "#83C167"
YELLOW_3B = "#FFFF00"

NAME_AR = "عبد الرحمن جمال"
ROLE_AR = "معيد بقسم الرياضيات"


class ChannelIntro(Scene):
    def construct(self):
        self.add_sound(str(HERE / "intro_sfx.wav"))

        f = lambda x: 0.9 * np.sin(0.9 * x) + 0.12 * x
        df = lambda x: 0.81 * np.cos(0.9 * x) + 0.12
        x0, x1 = -6.6, 6.6
        curve = ParametricFunction(lambda t: np.array([t, f(t), 0]), t_range=[x0, x1],
                                   color=BLUE_3B, stroke_width=6)
        tr = ValueTracker(x0)

        def tangent():
            x = tr.get_value()
            d = np.array([1, df(x), 0]); d /= np.linalg.norm(d)
            p = np.array([x, f(x), 0])
            return Line(p - 1.1 * d, p + 1.1 * d, color=YELLOW_3B, stroke_width=4)

        tan = always_redraw(tangent)
        dot = always_redraw(lambda: Dot([tr.get_value(), f(tr.get_value()), 0], color=YELLOW_3B, radius=0.08))
        glow = always_redraw(lambda: Dot([tr.get_value(), f(tr.get_value()), 0], color=YELLOW_3B,
                                         radius=0.25).set_opacity(0.25))
        self.add(tan, dot, glow)
        self.play(Create(curve), tr.animate.set_value(x1), run_time=2.2, rate_func=smooth)

        name = Text(NAME_AR, font="Noto Kufi Arabic", weight=BOLD, font_size=110)
        name.move_to(UP * 0.35)
        line = Line(LEFT * 4.2, RIGHT * 4.2, color=GREEN_3B, stroke_width=5).next_to(name, DOWN, buff=0.35)
        role = Text(ROLE_AR, font="Noto Naskh Arabic", font_size=50, color=BLUE_3B).next_to(line, DOWN, buff=0.35)

        # the curve flattens into the underline while the name rises in above it
        ly = line.get_center()[1]
        flat = ParametricFunction(lambda t: np.array([t * 4.2 / 6.6, ly, 0]), t_range=[x0, x1],
                                  color=GREEN_3B, stroke_width=5)
        self.play(FadeOut(tan), FadeOut(dot), FadeOut(glow),
                  Transform(curve, flat), FadeIn(name, shift=UP * 0.4, scale=0.92), run_time=1.1)
        self.play(FadeIn(role, shift=UP * 0.2), run_time=0.9)
        sweep = Line(LEFT * 4.2, LEFT * 3.4, color=WHITE, stroke_width=7).move_to(line.get_left(), aligned_edge=LEFT)
        self.play(sweep.animate.move_to(line.get_right(), aligned_edge=RIGHT).set_opacity(0), run_time=1.0)
        self.remove(sweep)
        self.wait(1.0)
        # fade out with a black overlay (avoids seams where Arabic glyphs overlap)
        cover = Rectangle(width=config.frame_width + 1, height=config.frame_height + 1,
                          fill_color=BLACK, fill_opacity=1, stroke_width=0).set_opacity(0)
        self.add(cover)
        self.play(cover.animate.set_fill(BLACK, opacity=1), run_time=1.0)
