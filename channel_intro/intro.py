"""~8-second YouTube channel intro for "Abd-Elrahman Gamal" — functional analysis theme.

The unit ball of l^p morphs from p = 1 (diamond) to p = 2 (circle) to p -> infinity (square),
with faint functional-analysis symbols in the background; the ball then flattens into the
underline beneath "Abdelrahman Gamal Ali / Mathematics Teaching Assistant" (same as the end card).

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
GOLD_3B = "#F0AC5F"

NAME = r"\textbf{Abdelrahman Gamal}"
ROLE = "Exploring the Beauty of Mathematics"
R = 2.0                      # radius of the unit ball on screen
CENTER = UP * 0.25

BG_SYMBOLS = [
    (r"\langle f,\, g \rangle", [-5.4, 2.9]), (r"\|T\|", [5.3, 2.7]), (r"L^p(\mu)", [-5.9, -0.4]),
    (r"\ell^2", [5.9, -0.2]), (r"X^{*}", [-3.6, -3.1]), (r"\mathcal{H}", [3.7, -3.0]),
    (r"T : X \to Y", [-2.6, 3.3]), (r"\sum_n \langle x, e_n \rangle e_n", [2.9, 3.3]),
    (r"\|x+y\| \le \|x\| + \|y\|", [-5.0, -2.1]), (r"\sigma(T)", [5.4, -1.9]),
]


def ball_point(theta, p):
    c, s = np.cos(theta), np.sin(theta)
    r = 1.0 / (abs(c) ** p + abs(s) ** p) ** (1.0 / p)
    return CENTER + R * r * np.array([c, s, 0])


class ChannelIntro(Scene):
    def construct(self):
        self.add_sound(str(HERE / "intro_sfx.wav"))

        # faint background symbols, slowly drifting
        bg = VGroup(*[MathTex(t, font_size=34, color=GREY_B).move_to([x, y, 0]).set_opacity(0.32)
                      for t, (x, y) in BG_SYMBOLS])
        for i, m in enumerate(bg):
            m.add_updater(lambda mob, dt, k=i: mob.shift(0.06 * dt * np.array([np.cos(k), np.sin(1.7 * k), 0])))
        axes = VGroup(Line(CENTER + LEFT * 2.9, CENTER + RIGHT * 2.9), Line(CENTER + DOWN * 2.9, CENTER + UP * 2.9))
        axes.set_stroke(GREY_D, 2)

        p = ValueTracker(1.0)
        ball = always_redraw(lambda: ParametricFunction(lambda th: ball_point(th, p.get_value()),
                                                        t_range=[0, TAU, TAU / 400], color=BLUE_3B,
                                                        stroke_width=6).set_fill(BLUE_3B, opacity=0.08))
        labels = [MathTex(r"\|x\|_{1} \le 1", font_size=44),
                  MathTex(r"\|x\|_{2} \le 1", font_size=44),
                  MathTex(r"\|x\|_{\infty} \le 1", font_size=44)]
        for lab in labels:
            lab.set_color(YELLOW_3B).next_to(CENTER + R * RIGHT, RIGHT, buff=0.35).shift(UP * 1.4)

        self.play(FadeIn(bg, lag_ratio=0.1), Create(axes), run_time=0.6)
        static_ball = ParametricFunction(lambda th: ball_point(th, 1.0), t_range=[0, TAU, TAU / 400],
                                         color=BLUE_3B, stroke_width=6)
        self.play(Create(static_ball), FadeIn(labels[0]), run_time=0.6)
        self.remove(static_ball)
        self.add(ball)
        self.play(p.animate.set_value(2.0), ReplacementTransform(labels[0], labels[1]), run_time=0.8)
        self.wait(0.15)
        self.play(p.animate.set_value(40.0), ReplacementTransform(labels[1], labels[2]),
                  run_time=0.85, rate_func=rate_functions.ease_in_quad)

        # the ball flattens into the underline while the name rises in
        # same text and style as the lessons' end card
        name = Tex(NAME, font_size=80).move_to(UP * 0.55)
        line = Line(LEFT * 4.2, RIGHT * 4.2, color=GREEN_3B, stroke_width=5).next_to(name, DOWN, buff=0.4)
        role = Tex(ROLE, font_size=48, color=BLUE_3B).next_to(line, DOWN, buff=0.4)
        ly = line.get_center()[1]
        ball.clear_updaters()
        flat = ParametricFunction(lambda th: np.array([4.2 * np.cos(th), ly, 0]), t_range=[0, TAU, TAU / 400],
                                  color=GREEN_3B, stroke_width=5)
        self.play(Transform(ball, flat), FadeOut(axes), FadeOut(labels[2]),
                  FadeIn(name, shift=UP * 0.4, scale=0.92), bg.animate.set_opacity(0.16), run_time=1.1)
        self.play(FadeIn(role, shift=UP * 0.2), run_time=0.9)
        sweep = Line(LEFT * 4.2, LEFT * 3.4, color=WHITE, stroke_width=7).move_to(line.get_left(), aligned_edge=LEFT)
        self.play(sweep.animate.move_to(line.get_right(), aligned_edge=RIGHT).set_opacity(0), run_time=1.0)
        self.remove(sweep)
        self.wait(0.9)
        # fade out with a black overlay (clean fade without overlap seams)
        cover = Rectangle(width=config.frame_width + 1, height=config.frame_height + 1,
                          fill_color=BLACK, fill_opacity=1, stroke_width=0).set_opacity(0)
        self.add(cover)
        self.play(cover.animate.set_fill(BLACK, opacity=1), run_time=0.9)
