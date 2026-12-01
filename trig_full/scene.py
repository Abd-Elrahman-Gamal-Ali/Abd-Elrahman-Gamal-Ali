"""Trig functions (full lesson): sin, cos, tan, sketching, and worked problems.

3Blue1Brown style (black background), synced to the teacher's recorded voice (audio/voice.wav).
`self.at(t)` waits until second t of the voice track.

Render:
    manim -qh --fps 30 scene.py TrigFull
"""
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
VOICE = HERE / "audio" / "voice.wav"
VOICE_END = 917.2   # on the ORIGINAL recording timeline (see at())
CUT_A, CUT_B = 153.8, 162.72   # removed from the audio by make_audio.py

config.background_color = "#000000"
BLUE_3B = "#58C4DD"
GREEN_3B = "#83C167"
RED_3B = "#FC6255"
YELLOW_3B = "#FFFF00"
GOLD_3B = "#F0AC5F"
PURPLE_3B = "#B189C6"

AX = {"color": GREY_B, "stroke_width": 3, "include_ticks": False, "tip_width": 0.18, "tip_height": 0.18}

PI_LABELS = {
    -2 * PI: r"-2\pi", -1.5 * PI: r"-\tfrac{3\pi}{2}", -PI: r"-\pi", -0.5 * PI: r"-\tfrac{\pi}{2}",
    0.5 * PI: r"\tfrac{\pi}{2}", PI: r"\pi", 1.5 * PI: r"\tfrac{3\pi}{2}", 2 * PI: r"2\pi",
    2.5 * PI: r"\tfrac{5\pi}{2}", 3 * PI: r"3\pi",
}


def trig_axes(y_min, y_max, y_len, x_min=-2.25 * PI, x_max=3.25 * PI, x_len=12.8, labels=PI_LABELS,
              y_marks=(1, -1), fs=26):
    ax = Axes(x_range=[x_min, x_max, PI / 2], y_range=[y_min, y_max, 1], x_length=x_len, y_length=y_len,
              axis_config=AX)
    marks = VGroup()
    for x, tex in labels.items():
        if x_min < x < x_max:
            p = ax.c2p(x, 0)
            marks.add(Line(p + UP * 0.07, p + DOWN * 0.07, color=GREY_B, stroke_width=2))
            marks.add(MathTex(tex, font_size=fs, color=GREY_A).next_to(p, DOWN, buff=0.12))
    for y in y_marks:
        p = ax.c2p(0, y)
        marks.add(Line(p + LEFT * 0.07, p + RIGHT * 0.07, color=GREY_B, stroke_width=2))
        marks.add(MathTex(str(y), font_size=fs, color=GREY_A).next_to(p, LEFT, buff=0.12))
    return ax, marks


def tan_branches(ax, f, centers, ymax=3.1, color=RED_3B, sw=5):
    """Plot a tan-like function branch by branch, clipped to |y| <= ymax."""
    w = np.arctan(ymax)
    return VGroup(*[ax.plot(f, x_range=[c - w, c + w, 0.01], color=color, stroke_width=sw) for c in centers])


class TrigFull(Scene):
    def at(self, t):
        """Wait until second t of the ORIGINAL recording (mapped across the removed slip)."""
        if t > CUT_B:
            t -= CUT_B - CUT_A
        elif t > CUT_A:
            t = CUT_A
        dt = t - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def clear(self, run_time=0.8):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def data_list(self, rows, top=-0.85, fs=36):
        head = Tex(r"\textbf{Data:}", font_size=40, color=GREEN_3B).to_edge(LEFT, buff=0.6).set_y(top)
        items, prev = [], head
        for i, (name, val) in enumerate(rows):
            t = Tex(rf"\textbf{{{i + 1}.}} {name}:", font_size=fs, color=GREEN_3B)
            v = MathTex(val, font_size=fs + 2)
            row = VGroup(t, v).arrange(RIGHT, buff=0.3).next_to(prev, DOWN, buff=0.26)
            row.align_to(head, LEFT).shift(RIGHT * 0.3)
            items.append(row)
            prev = row
        return head, items

    def header(self, tex, color, fs=46):
        h = MathTex(tex, font_size=fs).to_corner(UL, buff=0.4)
        return h

    def construct(self):
        self.add_sound(str(VOICE))
        self.intro()
        self.sine()
        self.cosine()
        self.tangent()
        self.sketch_vertical()
        self.sketch_horizontal()
        self.problem6a()
        self.problem6b()
        self.abs_sin()
        self.neg_abs_tan()
        self.problem7()
        self.at(VOICE_END + 0.4)
        self.credits()

    # ============================================================ INTRO 0 - 28
    def intro(self):
        title = Tex(r"\textbf{Trig functions}", font_size=72)
        line = Line(LEFT * 3, RIGHT * 3, color=GREEN_3B).next_to(title, DOWN, buff=0.25)
        self.at(3.0)
        self.play(Write(title), Create(line), run_time=1.8)
        per = Tex("periodic functions: their outputs repeat at regular intervals", font_size=36, color=GREY_A)
        per.next_to(line, DOWN, buff=0.5)
        self.at(9.5)
        self.play(FadeIn(per, shift=UP * 0.2), run_time=1.0)
        fns = MathTex(r"\sin x", r"\qquad", r"\cos x", r"\qquad", r"\tan x", font_size=56)
        fns[0].set_color(GOLD_3B); fns[2].set_color(BLUE_3B); fns[4].set_color(RED_3B)
        fns.next_to(per, DOWN, buff=0.6)
        self.at(19.5)
        self.play(LaggedStart(*[FadeIn(fns[i], shift=UP * 0.2) for i in (0, 2, 4)], lag_ratio=0.4), run_time=2.0)
        plan = Tex(r"graphs $\;\rightarrow\;$ data (domain, range, period, zeros)", font_size=34, color=GREEN_3B)
        plan.next_to(fns, DOWN, buff=0.5)
        self.at(23.5)
        self.play(FadeIn(plan, shift=UP * 0.2), run_time=1.0)
        self.at(27.8)
        self.clear()

    # ============================================================ SINE 28 - 134
    def sine(self):
        head = MathTex(r"\textbf{1)}\ \ f(x) = \sin(x)", font_size=46).to_corner(UL, buff=0.4)
        head[0][-6:].set_color(GOLD_3B)
        ax, marks = trig_axes(-1.5, 1.5, 3.0)
        VGroup(ax, marks).move_to(UP * 1.1)
        self.play(Write(head), run_time=1.2)
        self.at(30.5)
        self.play(Create(ax), FadeIn(marks), run_time=1.8)
        main = ax.plot(np.sin, x_range=[0, 2 * PI], color=YELLOW_3B, stroke_width=5)
        self.at(35.5)
        self.play(Create(main), run_time=11.0, rate_func=linear)
        div = DashedLine(ax.c2p(2 * PI, -1.5), ax.c2p(2 * PI, 1.5), color=GOLD_3B, dash_length=0.07)
        orig = Tex("one complete cycle = original period", font_size=30, color=YELLOW_3B)
        orig.next_to(ax.c2p(PI, 1.05), UP, buff=0.1)
        self.play(Create(div), FadeIn(orig), run_time=1.0)
        right = ax.plot(np.sin, x_range=[2 * PI, 3.2 * PI], color=GOLD_3B, stroke_width=4, stroke_opacity=0.75)
        left = ax.plot(np.sin, x_range=[-2.2 * PI, 0], color=GOLD_3B, stroke_width=4, stroke_opacity=0.75)
        self.at(50.5)
        self.play(Create(right), run_time=2.0)
        self.play(Create(left.reverse_points()), run_time=2.5)
        self.at(57.6)
        self.play(FadeOut(orig), run_time=0.5)

        dhead, rows = self.data_list([
            ("Domain", r"\mathbb{R}"), ("Range", r"[-1,\,1]"), ("Period", r"2\pi"),
            ("Zeros", r"\{\dots,-2\pi,-\pi,0,\pi,2\pi,\dots\}"),
        ])
        self.play(Write(dhead), run_time=0.6)
        self.play(Write(rows[0][0]), run_time=0.8)
        acc = Tex("accepted inputs (from the $x$-axis)", font_size=28, color=GREY_A).next_to(rows[0][0], RIGHT, buff=2.0)
        self.at(63.0)
        self.play(FadeIn(acc), run_time=0.6)
        x_line = Line(ax.c2p(-2.25 * PI, 0), ax.c2p(3.25 * PI, 0), color=GREEN_3B, stroke_width=8)
        self.at(70.0)
        self.play(ShowPassingFlash(x_line, time_width=0.6), run_time=2.0)
        self.at(76.0)
        self.play(FadeOut(acc), Write(rows[0][1]), run_time=1.0)

        hi = DashedLine(ax.c2p(-2.25 * PI, 1), ax.c2p(3.25 * PI, 1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        lo = DashedLine(ax.c2p(-2.25 * PI, -1), ax.c2p(3.25 * PI, -1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        y_band = Line(ax.c2p(0, -1), ax.c2p(0, 1), color=GREEN_3B, stroke_width=10)
        self.at(77.5)
        self.play(Write(rows[1][0]), run_time=0.8)
        self.at(82.0)
        self.play(Create(hi), Create(lo), Create(y_band), run_time=1.5)
        self.at(86.0)
        self.play(Write(rows[1][1]), run_time=1.0)
        self.play(FadeOut(VGroup(hi, lo, y_band)), run_time=0.5)

        brace = BraceBetweenPoints(ax.c2p(0, -1.15), ax.c2p(2 * PI, -1.15), direction=DOWN, color=YELLOW_3B).shift(DOWN * 0.35)
        self.at(89.0)
        self.play(Write(rows[2][0]), run_time=0.8)
        self.at(93.0)
        self.play(Indicate(main, color=YELLOW_3B, scale_factor=1.0), run_time=1.5)
        self.at(98.0)
        self.play(GrowFromCenter(brace), run_time=0.8)
        self.at(101.6)
        self.play(Write(rows[2][1]), run_time=1.0)
        self.play(FadeOut(brace), run_time=0.4)

        self.at(105.2)
        self.play(Write(rows[3][0]), run_time=0.8)
        zd = {k: Dot(ax.c2p(k * PI, 0), color=RED_3B, radius=0.08) for k in (-2, -1, 0, 1, 2, 3)}
        self.at(110.0)
        self.play(GrowFromCenter(zd[0]), run_time=0.5)
        self.at(118.0)
        for k in (1, 2, 3):
            self.play(GrowFromCenter(zd[k]), run_time=0.45)
            self.wait(0.5)
        for k in (-1, -2):
            self.play(GrowFromCenter(zd[k]), run_time=0.45)
            self.wait(0.4)
        self.play(Write(rows[3][1]), run_time=1.6)
        kpi = MathTex(r"\equiv \{\,k\pi,\ k\in\mathbb{Z}\,\}", font_size=40, color=YELLOW_3B).next_to(rows[3][1], RIGHT, buff=0.35)
        mult = Tex(r"multiples of $\pi$", font_size=30, color=GREY_A).next_to(kpi, DOWN, buff=0.15)
        self.at(127.0)
        self.play(Write(kpi), run_time=1.8)
        self.play(FadeIn(mult), run_time=0.6)
        self.at(133.9)
        self.clear()

    # ============================================================ COSINE 134 - 225
    def cosine(self):
        head = MathTex(r"\textbf{2)}\ \ f(x) = \cos(x)", font_size=46).to_corner(UL, buff=0.4)
        head[0][-6:].set_color(BLUE_3B)
        ax, marks = trig_axes(-1.5, 1.5, 3.0)
        VGroup(ax, marks).move_to(UP * 1.1)
        self.play(Write(head), Create(ax), FadeIn(marks), run_time=1.6)
        per = Tex("also a periodic function", font_size=32, color=GREY_A).next_to(head, RIGHT, buff=0.6)
        self.at(139.0)
        self.play(FadeIn(per), run_time=0.8)
        main = ax.plot(np.cos, x_range=[0, 2 * PI], color=YELLOW_3B, stroke_width=5)
        start = Dot(ax.c2p(0, 1), color=YELLOW_3B)
        self.at(145.5)
        self.play(GrowFromCenter(start), run_time=0.5)
        self.play(Create(main), run_time=7.0, rate_func=linear)
        self.play(FadeOut(start), run_time=0.3)
        div = DashedLine(ax.c2p(2 * PI, -1.5), ax.c2p(2 * PI, 1.5), color=BLUE_3B, dash_length=0.07)
        orig = Tex("original (fundamental) period", font_size=30, color=YELLOW_3B).next_to(ax.c2p(PI, 1.05), UP, buff=0.1)
        self.at(155.0)
        self.play(Create(div), FadeIn(orig), run_time=1.0)
        right = ax.plot(np.cos, x_range=[2 * PI, 3.2 * PI], color=BLUE_3B, stroke_width=4, stroke_opacity=0.8)
        left = ax.plot(np.cos, x_range=[-2.2 * PI, 0], color=BLUE_3B, stroke_width=4, stroke_opacity=0.8)
        self.at(161.5)
        self.play(Create(right), run_time=2.0)
        self.play(Create(left.reverse_points()), FadeOut(per), FadeOut(orig), run_time=2.5)

        dhead, rows = self.data_list([
            ("Domain", r"\mathbb{R}"), ("Range", r"[-1,\,1]"), ("Period", r"2\pi"),
            ("Zeros", r"\{\dots,-\tfrac{3\pi}{2},-\tfrac{\pi}{2},\tfrac{\pi}{2},\tfrac{3\pi}{2},\dots\}"),
        ])
        self.at(167.6)
        self.play(Write(dhead), Write(rows[0][0]), run_time=1.0)
        self.at(171.5)
        self.play(Write(rows[0][1]), run_time=0.8)
        hi = DashedLine(ax.c2p(-2.25 * PI, 1), ax.c2p(3.25 * PI, 1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        lo = DashedLine(ax.c2p(-2.25 * PI, -1), ax.c2p(3.25 * PI, -1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        self.at(174.7)
        self.play(Write(rows[1][0]), Create(hi), Create(lo), run_time=1.5)
        self.at(179.0)
        self.play(Write(rows[1][1]), run_time=1.0)
        self.play(FadeOut(VGroup(hi, lo)), run_time=0.5)
        brace = BraceBetweenPoints(ax.c2p(0, -1.15), ax.c2p(2 * PI, -1.15), direction=DOWN, color=YELLOW_3B).shift(DOWN * 0.35)
        self.at(181.6)
        self.play(Write(rows[2][0]), run_time=0.8)
        self.at(188.0)
        self.play(GrowFromCenter(brace), run_time=0.8)
        self.at(193.0)
        self.play(Write(rows[2][1]), run_time=0.8)
        self.play(FadeOut(brace), run_time=0.4)

        self.at(195.3)
        self.play(Write(rows[3][0]), run_time=0.8)
        dots = {k: Dot(ax.c2p(k * PI, 0), color=RED_3B, radius=0.08) for k in (0.5, 1.5, 2.5, -0.5, -1.5)}
        self.at(200.0)
        self.play(GrowFromCenter(dots[0.5]), run_time=0.5)
        self.at(202.7)
        for k in (1.5, 2.5):
            self.play(GrowFromCenter(dots[k]), run_time=0.5)
            self.wait(0.6)
        self.at(207.0)
        for k in (-0.5, -1.5):
            self.play(GrowFromCenter(dots[k]), run_time=0.5)
            self.wait(0.5)
        self.play(Write(rows[3][1]), run_time=1.5)
        odd = MathTex(r"\equiv \{\,k\tfrac{\pi}{2},\ k \text{ odd integer}\,\}", font_size=38, color=YELLOW_3B)
        odd.next_to(rows[3], RIGHT, buff=0.35)
        self.at(216.0)
        self.play(Write(odd), run_time=2.2)
        self.at(224.8)
        self.clear()

    # ============================================================ TANGENT 225 - 327
    def tangent(self):
        head = MathTex(r"\textbf{3)}\ \ f(x) = \tan(x)", font_size=46).to_corner(UL, buff=0.4)
        head[0][-6:].set_color(RED_3B)
        self.play(Write(head), run_time=1.2)
        frac = MathTex(r"= \frac{\sin(x)}{\cos(x)}", font_size=46).next_to(head, RIGHT, buff=0.2)
        frac[0][1:7].set_color(GOLD_3B); frac[0][8:].set_color(BLUE_3B)
        self.at(230.0)
        self.play(Write(frac), run_time=2.0)
        q = Tex(r"quotient function", font_size=32, color=GREY_A).next_to(frac, RIGHT, buff=0.5)
        self.at(235.0)
        self.play(FadeIn(q), run_time=0.8)
        q2 = Tex(r"domain: all numbers \emph{except}\\the zeros of the denominator", font_size=32, color=GREY_A,
                 tex_environment="flushleft")
        q2.next_to(q, DOWN, buff=0.15).align_to(q, LEFT)
        self.at(245.0)
        self.play(FadeIn(q2), Indicate(frac[0][8:], color=RED_3B), run_time=1.5)

        labels = {k: v for k, v in PI_LABELS.items() if -1.75 * PI < k < 2.75 * PI}
        ax, marks = trig_axes(-3.2, 3.2, 3.2, x_min=-1.75 * PI, x_max=2.75 * PI, x_len=12.0, labels=labels, y_marks=())
        VGroup(ax, marks).move_to(UP * 0.3)
        self.at(253.0)
        self.play(Create(ax), FadeIn(marks), run_time=1.5)
        zeros_cos = MathTex(r"\cos x = 0 \iff x = k\tfrac{\pi}{2},\ k \text{ odd}", font_size=34, color=BLUE_3B)
        zeros_cos.next_to(q2, DOWN, buff=0.15).align_to(q, LEFT)
        self.at(258.0)
        self.play(Write(zeros_cos), run_time=2.0)
        asy = {k: DashedLine(ax.c2p(k * PI / 2, -3.2), ax.c2p(k * PI / 2, 3.2), color=GREY_B, dash_length=0.08,
                             stroke_width=2) for k in (-3, -1, 1, 3, 5)}
        self.at(266.0)
        self.play(LaggedStart(*[Create(asy[k]) for k in (-3, -1, 1, 3, 5)], lag_ratio=0.35), run_time=3.5)
        self.at(272.0)
        nope = Tex(r"these points are excluded", font_size=32, color=RED_3B).move_to(q2).align_to(q2, LEFT)
        crosses = VGroup(*[Cross(scale_factor=0.09, stroke_color=RED_3B, stroke_width=5).move_to(ax.c2p(k * PI / 2, 0))
                           for k in (-3, -1, 1, 3, 5)])
        self.play(FadeOut(q2), FadeIn(nope), LaggedStart(*[Create(c) for c in crosses], lag_ratio=0.15), run_time=1.0)
        mainb = tan_branches(ax, np.tan, [0], color=YELLOW_3B)
        self.at(277.0)
        self.play(Create(mainb), run_time=3.0)
        others = tan_branches(ax, np.tan, [PI, 2 * PI, -PI])
        self.at(282.0)
        self.play(LaggedStart(*[Create(b) for b in others], lag_ratio=0.4), run_time=3.5)
        self.play(FadeOut(VGroup(q, nope, zeros_cos, crosses)), run_time=0.5)

        dhead, rows = self.data_list([
            ("Domain", r"\mathbb{R}\setminus\{\,k\tfrac{\pi}{2},\ k \text{ odd integer}\,\}"),
            ("Range", r"\mathbb{R}"), ("Period", r"\pi"),
        ], top=-1.6)
        self.at(288.5)
        self.play(Write(dhead), Write(rows[0][0]), run_time=1.2)
        self.at(294.0)
        self.play(Write(rows[0][1]), run_time=2.5)
        zc = Tex(r"$=\mathbb{R}$ except the zeros of $\cos$", font_size=30, color=GREY_A).next_to(rows[0], RIGHT, buff=0.4)
        self.play(FadeIn(zc), run_time=0.8)
        up = Arrow(ax.c2p(0, 0.3), ax.c2p(0, 3.2), buff=0, color=GREEN_3B, stroke_width=5)
        dn = Arrow(ax.c2p(0, -0.3), ax.c2p(0, -3.2), buff=0, color=GREEN_3B, stroke_width=5)
        self.at(301.6)
        self.play(Write(rows[1][0]), run_time=0.8)
        self.at(304.0)
        self.play(GrowArrow(up), GrowArrow(dn), run_time=1.5)
        self.at(310.0)
        self.play(Write(rows[1][1]), run_time=0.8)
        self.play(FadeOut(VGroup(up, dn)), run_time=0.5)
        brace = BraceBetweenPoints(ax.c2p(-PI / 2, -3.3), ax.c2p(PI / 2, -3.3), direction=DOWN, color=YELLOW_3B)
        self.at(314.8)
        self.play(Write(rows[2][0]), GrowFromCenter(brace), run_time=1.2)
        self.at(319.0)
        self.play(Write(rows[2][1]), run_time=0.8)
        note = Tex(r"(every $\pi$, not $2\pi$ like $\sin$ and $\cos$)", font_size=30, color=GREY_A).next_to(rows[2], RIGHT, buff=0.4)
        self.play(FadeIn(note), run_time=0.8)
        self.at(327.5)
        self.clear()

    # ============================================================ SKETCHING: vertical 327.7 - 409
    def small_axes(self, center, ymax=3.4, y_len=4.0, y_marks=(1, 2, 3, -1, -2, -3), x_min=-0.3, x_max=2.25 * PI,
                   labels=None, x_len=5.6):
        lab = labels or {0.5 * PI: r"\tfrac{\pi}{2}", PI: r"\pi", 1.5 * PI: r"\tfrac{3\pi}{2}", 2 * PI: r"2\pi"}
        ax, marks = trig_axes(-ymax, ymax, y_len, x_min=x_min, x_max=x_max, x_len=x_len, labels=lab, y_marks=y_marks, fs=22)
        VGroup(ax, marks).move_to(center)
        return ax, marks

    def sketch_vertical(self):
        title = Tex(r"\textbf{Sketching}", font_size=54).to_edge(UP, buff=0.3)
        uline = Underline(title, color=GREEN_3B)
        self.play(Write(title), Create(uline), run_time=1.2)
        self.title = VGroup(title, uline)
        types = VGroup(Tex(r"\textbf{1.} Vertical scaling: \ $k\cdot\text{trig}(x)$", font_size=40),
                       Tex(r"\textbf{2.} Horizontal scaling: \ $\text{trig}(kx)$", font_size=40)).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        types.move_to(UP * 0.4)
        self.at(332.0)
        self.play(FadeIn(types[0], shift=RIGHT * 0.2), run_time=1.0)
        self.at(340.4)
        self.play(FadeIn(types[1], shift=RIGHT * 0.2), run_time=1.0)
        self.at(348.8)
        self.play(FadeOut(types), run_time=0.6)

        rule = MathTex(r"f(x) = ", r"k", r"\cdot \text{trig}(x)", font_size=46)
        rule[1].set_color(RED_3B)
        rule.next_to(self.title, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        self.play(Write(rule), run_time=1.5)
        some = Tex("some number", font_size=28, color=RED_3B).next_to(rule[1], UP, buff=0.1)
        self.play(FadeIn(some), run_time=0.6)
        out = Tex(r"$k$ \emph{outside} $\Rightarrow$ affects the range ($y$-axis):\ stretching if $k>1$",
                  font_size=32, color=GREEN_3B).next_to(rule, RIGHT, buff=0.5)
        self.at(363.3)
        self.play(FadeIn(out), run_time=1.0)

        ax1, m1 = self.small_axes(LEFT * 3.5 + DOWN * 1.4)
        ax2, m2 = self.small_axes(RIGHT * 3.5 + DOWN * 1.4)
        g1 = ax1.plot(np.sin, x_range=[0, 2 * PI], color=GOLD_3B, stroke_width=5)
        t1 = MathTex(r"\sin x", font_size=36, color=GOLD_3B).next_to(ax1.c2p(PI, 3.3), UP, buff=0)
        self.at(372.5)
        self.play(Create(ax1), FadeIn(m1), Create(ax2), FadeIn(m2), run_time=1.3)
        self.play(Create(g1), Write(t1), run_time=1.5)
        k = ValueTracker(1.0)
        g2 = always_redraw(lambda: ax2.plot(lambda x: k.get_value() * np.sin(x), x_range=[0, 2 * PI], color=RED_3B, stroke_width=5))
        t2 = always_redraw(lambda: MathTex(rf"{k.get_value():.0f}\sin x" if abs(k.get_value() - round(k.get_value())) < 0.02
                                           else rf"{k.get_value():.1f}\sin x", font_size=36, color=RED_3B)
                           .next_to(ax2.c2p(PI, 3.3), UP, buff=0))
        arrows = always_redraw(lambda: VGroup(
            Arrow(ax2.c2p(-0.15, 0), ax2.c2p(-0.15, k.get_value()), buff=0, color=YELLOW_3B, stroke_width=4, max_tip_length_to_length_ratio=0.15),
            Arrow(ax2.c2p(-0.15, 0), ax2.c2p(-0.15, -k.get_value()), buff=0, color=YELLOW_3B, stroke_width=4, max_tip_length_to_length_ratio=0.15)).shift(LEFT * 0.5))
        self.play(FadeIn(g2), FadeIn(t2), run_time=0.5)
        self.at(377.0)
        self.play(FadeIn(arrows), k.animate.set_value(2.0), run_time=2.5)
        rng = MathTex(r"\text{range: } [-2,\,2]", font_size=32, color=YELLOW_3B).next_to(ax2, DOWN, buff=0.15)
        self.at(383.2)
        self.play(FadeIn(rng), run_time=0.6)
        self.at(388.0)
        rng3 = MathTex(r"\text{range: } [-3,\,3]", font_size=32, color=YELLOW_3B).move_to(rng)
        self.play(k.animate.set_value(3.0), Transform(rng, rng3), run_time=2.5)
        same = Tex(r"zeros and period do \textbf{not} change", font_size=30, color=GREY_A).next_to(ax1, DOWN, buff=0.15)
        self.at(396.0)
        self.play(FadeIn(same), run_time=0.8)
        self.at(401.0)
        self.play(Circumscribe(out, color=YELLOW_3B), run_time=1.6)
        self.at(408.5)
        self.play(FadeOut(VGroup(rule, some, out, ax1, m1, ax2, m2, g1, t1, rng, same)), FadeOut(g2), FadeOut(t2),
                  FadeOut(arrows), run_time=0.8)

    # ============================================================ SKETCHING: horizontal 409 - 513
    def sketch_horizontal(self):
        rule = MathTex(r"f(x) = \text{trig}(", r"k", r"x)", font_size=46)
        rule[1].set_color(RED_3B)
        rule.next_to(self.title, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        self.play(Write(rule), run_time=1.5)
        some = Tex("some number", font_size=28, color=RED_3B).next_to(rule[1], UP, buff=0.1)
        self.play(FadeIn(some), run_time=0.6)

        ax1, m1 = self.small_axes(LEFT * 3.5 + DOWN * 2.0, ymax=1.5, y_len=2.6, y_marks=(1, -1))
        ax2, m2 = self.small_axes(RIGHT * 3.5 + DOWN * 2.0, ymax=1.5, y_len=2.6, y_marks=(1, -1))
        g1 = ax1.plot(np.sin, x_range=[0, 2 * PI], color=GOLD_3B, stroke_width=5)
        t1 = MathTex(r"\sin x", font_size=36, color=GOLD_3B).next_to(ax1.c2p(PI, 1.4), UP, buff=0)
        self.at(426.5)
        self.play(Create(ax1), FadeIn(m1), Create(ax2), FadeIn(m2), run_time=1.2)
        self.play(Create(g1), Write(t1), run_time=1.5)
        ins = Tex(r"$k$ \emph{inside} $\Rightarrow$ affects the frequency / period", font_size=32,
                  color=GREEN_3B).next_to(rule, RIGHT, buff=0.5)
        self.at(431.0)
        self.play(FadeIn(ins), run_time=1.0)

        k = ValueTracker(1.0)
        g2 = always_redraw(lambda: ax2.plot(lambda x: np.sin(k.get_value() * x), x_range=[0, 2 * PI, 0.01], color=RED_3B, stroke_width=5))
        t2 = always_redraw(lambda: MathTex(rf"\sin({k.get_value():.0f}x)" if abs(k.get_value() - round(k.get_value())) < 0.02
                                           else rf"\sin({k.get_value():.1f}x)", font_size=36, color=RED_3B)
                           .next_to(ax2.c2p(PI, 1.4), UP, buff=0))
        self.play(FadeIn(g2), FadeIn(t2), run_time=0.5)
        self.at(446.4)
        self.play(Indicate(g1, color=YELLOW_3B, scale_factor=1.0), run_time=1.5)
        self.at(451.0)
        self.play(k.animate.set_value(2.0), run_time=3.0)
        waves = Tex(r"$2$ periods in the same distance", font_size=30, color=YELLOW_3B).next_to(ax2, DOWN, buff=0.15)
        self.at(463.2)
        self.play(FadeIn(waves), run_time=0.8)
        self.at(475.3)
        w3 = Tex(r"$3$ periods in the same distance", font_size=30, color=YELLOW_3B).move_to(waves)
        self.play(k.animate.set_value(3.0), Transform(waves, w3), run_time=2.5)

        formula = MathTex(r"\text{New period} = \frac{\text{standard period}}{", r"k", r"}", font_size=42)
        formula[1].set_color(RED_3B)
        formula.move_to(UP * 1.25).to_edge(LEFT, buff=0.8)
        self.at(492.0)
        self.play(Write(formula), run_time=2.5)
        self.play(k.animate.set_value(2.0), Transform(waves, Tex(r"$2$ periods in the same distance", font_size=30,
                                                                    color=YELLOW_3B).move_to(waves)), run_time=1.5)
        ex = MathTex(r"\sin(", r"2", r"x):\quad \text{new period} = \frac{2\pi}{", r"2", r"} = \pi", font_size=42)
        ex[1].set_color(RED_3B); ex[3].set_color(RED_3B)
        ex.next_to(formula, RIGHT, buff=0.8)
        self.at(504.6)
        self.play(Write(ex), run_time=3.0)
        brace = BraceBetweenPoints(ax2.c2p(0, -1.3), ax2.c2p(PI, -1.3), direction=DOWN, color=YELLOW_3B)
        bl = MathTex(r"\pi", font_size=32, color=YELLOW_3B).next_to(brace, DOWN, buff=0.05)
        self.play(FadeOut(waves), GrowFromCenter(brace), Write(bl), run_time=1.2)
        self.play(Create(SurroundingRectangle(ex, color=YELLOW_3B, buff=0.15, corner_radius=0.08)), run_time=1.0)
        self.at(513.0)
        self.clear()

    # ============================================================ PROBLEM 6(a) 513 - 582
    def problem6a(self):
        prob = Tex(r"\underline{Problem 6:}", font_size=40).to_corner(UL, buff=0.35)
        task = Tex(r"\textbf{Sketch} the graph and indicate the \textbf{range} and the \textbf{period}.",
                   font_size=32, color=GREY_A).next_to(prob, RIGHT, buff=0.4)
        q = MathTex(r"\text{(a)}\ \ f(x) = \sin\!\left(x + \tfrac{\pi}{2}\right)", font_size=46).next_to(prob, DOWN, buff=0.3).align_to(prob, LEFT)
        self.play(Write(prob), FadeIn(task), run_time=1.2)
        self.play(Write(q), run_time=1.8)
        shift_word = Tex(r"$+\tfrac{\pi}{2}$ inside $\Rightarrow$ \textbf{shifting}", font_size=34, color=GREEN_3B).next_to(q, RIGHT, buff=0.6)
        self.at(522.0)
        self.play(FadeIn(shift_word), run_time=1.0)

        lab = {-0.5 * PI: r"-\tfrac{\pi}{2}", 0.5 * PI: r"\tfrac{\pi}{2}", PI: r"\pi", 1.5 * PI: r"\tfrac{3\pi}{2}", 2 * PI: r"2\pi"}
        ax, marks = trig_axes(-1.5, 1.5, 3.0, x_min=-0.75 * PI, x_max=2.3 * PI, x_len=9.0, labels=lab)
        VGroup(ax, marks).move_to(DOWN * 1.6 + LEFT * 2.2)
        s = ValueTracker(0.0)
        g = always_redraw(lambda: ax.plot(lambda x: np.sin(x + s.get_value()), x_range=[-0.5 * PI, 2 * PI, 0.01],
                                          color=GOLD_3B, stroke_width=5))
        base = ax.plot(np.sin, x_range=[0, 2 * PI], color=GREY_C, stroke_width=3)
        self.at(529.0)
        self.play(Create(ax), FadeIn(marks), run_time=1.2)
        self.play(Create(base), run_time=2.0)
        gl = MathTex(r"\sin x", font_size=34, color=GREY_B).next_to(ax.c2p(2 * PI, 0.4), RIGHT, buff=0.1)
        self.play(FadeIn(gl), run_time=0.5)

        steps = VGroup(
            Tex(r"Rule: put the inside $=0$", font_size=32, color=GREY_A),
            MathTex(r"x + \tfrac{\pi}{2} = 0", font_size=40),
            MathTex(r"x = -\tfrac{\pi}{2}", font_size=40, color=YELLOW_3B),
            Tex(r"$\Rightarrow$ shift to the \textbf{left} by $\tfrac{\pi}{2}$", font_size=32, color=GREEN_3B),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5).shift(UP * 0.35)
        self.at(544.0)
        self.play(FadeIn(steps[0]), run_time=0.8)
        self.at(549.0)
        self.play(Write(steps[1]), run_time=1.5)
        self.at(553.0)
        self.play(Write(steps[2]), run_time=1.2)
        self.at(557.5)
        self.play(FadeIn(steps[3]), run_time=0.8)
        self.add(g)
        arrow = CurvedArrow(ax.c2p(0, 0.05), ax.c2p(-PI / 2, 0.05), angle=PI / 2.5, color=RED_3B, stroke_width=4, tip_length=0.18)
        self.at(564.0)
        self.play(Create(arrow), s.animate.set_value(PI / 2), run_time=3.5)
        g.clear_updaters()
        cosc = ax.plot(np.cos, x_range=[-0.5 * PI, 2 * PI], color=BLUE_3B, stroke_width=3).set_stroke(opacity=0.9)
        same = MathTex(r"\sin\!\left(x + \tfrac{\pi}{2}\right) = \cos x", font_size=40, color=BLUE_3B)
        same.next_to(steps, DOWN, buff=0.5).align_to(steps, LEFT)
        self.at(574.5)
        self.play(Write(same), run_time=2.0)
        self.play(ShowPassingFlash(cosc.copy().set_stroke(width=8), time_width=0.5), run_time=1.5)
        data = VGroup(MathTex(r"\text{Range} = [-1,1]", font_size=34, color=GREEN_3B),
                      MathTex(r"\text{Period} = 2\pi", font_size=34, color=GREEN_3B)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        data.next_to(same, DOWN, buff=0.3).align_to(same, LEFT)
        self.play(FadeIn(data), run_time=0.8)
        self.at(582.3)
        self.clear()

    # ============================================================ PROBLEM 6(b) 582 - 646
    def problem6b(self):
        prob = Tex(r"\underline{Problem 6:}", font_size=40).to_corner(UL, buff=0.35)
        q = MathTex(r"\text{(b)}\ \ f(x) = \cos(3x) + 1", font_size=46).next_to(prob, DOWN, buff=0.3).align_to(prob, LEFT)
        self.play(Write(prob), Write(q), run_time=1.5)
        lab = {PI / 3: r"\tfrac{\pi}{3}", 2 * PI / 3: r"\tfrac{2\pi}{3}",
               PI: r"\pi", 1.5 * PI: r"\tfrac{3\pi}{2}", 2 * PI: r"2\pi"}
        ax, marks = trig_axes(-1.6, 2.6, 3.6, x_min=-0.3, x_max=2.2 * PI, x_len=9.4, labels=lab, y_marks=(1, 2, -1), fs=22)
        VGroup(ax, marks).move_to(DOWN * 1.2 + LEFT * 2.0)
        k, c = ValueTracker(1.0), ValueTracker(0.0)
        g = always_redraw(lambda: ax.plot(lambda x: np.cos(k.get_value() * x) + c.get_value(), x_range=[0, 2 * PI, 0.01],
                                          color=BLUE_3B, stroke_width=5))
        name = always_redraw(lambda: MathTex(
            r"\cos x" if k.get_value() < 1.02 else (r"\cos(3x)" if c.get_value() < 0.02 else r"\cos(3x)+1"),
            font_size=38, color=BLUE_3B).next_to(ax.c2p(2 * PI, 2.3), LEFT, buff=0))
        self.at(587.5)
        self.play(Create(ax), FadeIn(marks), run_time=1.2)
        self.play(Create(g), FadeIn(name), run_time=2.0)

        notes = VGroup(
            Tex(r"$3$ \emph{inside} $\Rightarrow$ period $=\dfrac{2\pi}{3}$", font_size=32, color=GREEN_3B),
            Tex(r"$+1$ \emph{outside} $\Rightarrow$ shift \textbf{up} by $1$", font_size=32, color=GOLD_3B),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_edge(RIGHT, buff=0.4).shift(UP * 0.9)
        self.at(596.5)
        self.play(FadeIn(notes[0]), run_time=1.0)
        self.at(603.0)
        self.play(k.animate.set_value(3.0), run_time=3.0)
        brace = BraceBetweenPoints(ax.c2p(0, -1.2), ax.c2p(2 * PI / 3, -1.2), direction=DOWN, color=YELLOW_3B)
        bl = MathTex(r"\tfrac{2\pi}{3}", font_size=30, color=YELLOW_3B).next_to(brace, DOWN, buff=0.05)
        self.play(GrowFromCenter(brace), Write(bl), run_time=1.0)
        self.at(615.5)
        self.play(FadeIn(notes[1]), FadeOut(brace), FadeOut(bl), run_time=1.0)
        up = Arrow(ax.c2p(PI / 3, -1.0), ax.c2p(PI / 3, 0.0), buff=0, color=GOLD_3B, stroke_width=5, max_tip_length_to_length_ratio=0.3)
        self.at(619.0)
        self.play(GrowArrow(up), c.animate.set_value(1.0), up.animate.shift(UP * 1.0), run_time=2.5)
        self.play(FadeOut(up), run_time=0.4)

        data = VGroup(MathTex(r"\text{Domain} = \mathbb{R}", font_size=36),
                      MathTex(r"\text{Range} = [0,\,2]", font_size=36),
                      MathTex(r"\text{Period} = \tfrac{2\pi}{3}", font_size=36)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        data.set_color(YELLOW_3B).next_to(notes, DOWN, buff=0.6).align_to(notes, LEFT)
        self.at(629.0)
        self.play(Write(data[0]), run_time=1.0)
        hi = DashedLine(ax.c2p(0, 2), ax.c2p(2 * PI, 2), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        lo = DashedLine(ax.c2p(0, 0), ax.c2p(2 * PI, 0), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        self.at(634.0)
        self.play(Create(hi), Create(lo), Write(data[1]), run_time=1.5)
        self.at(640.0)
        self.play(Write(data[2]), run_time=1.0)
        self.at(645.8)
        self.clear()

    # ============================================================ |sin x| 646 - 717
    def abs_sin(self):
        head = Tex(r"\textbf{Absolute value of a trig function}", font_size=44).to_edge(UP, buff=0.35)
        self.play(Write(head), run_time=1.5)
        q = MathTex(r"\text{(a)}\ \ v(x) = |\sin x|", font_size=46).next_to(head, DOWN, buff=0.3).to_edge(LEFT, buff=0.5)
        self.at(659.4)
        self.play(Write(q), run_time=1.5)
        ax, marks = trig_axes(-1.5, 1.5, 3.0, x_min=-1.2 * PI, x_max=2.3 * PI, x_len=12.0,
                              labels={k: v for k, v in PI_LABELS.items() if -1.2 * PI < k < 2.3 * PI})
        VGroup(ax, marks).move_to(DOWN * 0.3)
        t = ValueTracker(0.0)
        g = always_redraw(lambda: ax.plot(lambda x: np.sin(x) if np.sin(x) >= 0 else (1 - 2 * t.get_value()) * np.sin(x),
                                          x_range=[-1.1 * PI, 2.2 * PI, 0.01], color=GOLD_3B, stroke_width=5))
        self.at(662.5)
        self.play(Create(ax), FadeIn(marks), run_time=1.2)
        self.play(Create(g), run_time=2.0)
        rule = Tex(r"$|\cdot|$ turns every \textbf{negative} part into a \textbf{positive} one", font_size=32, color=GREEN_3B)
        rule.next_to(q, RIGHT, buff=0.6)
        self.at(668.0)
        self.play(FadeIn(rule), run_time=1.0)
        below = VGroup(*[ax.plot(np.sin, x_range=[a, b], color=RED_3B, stroke_width=8)
                         for a, b in ((-1.1 * PI, -PI), (PI, 2 * PI), (-PI, 0))])
        self.at(676.0)
        self.play(ShowPassingFlash(below.copy(), time_width=0.7), run_time=1.5)
        self.play(t.animate.set_value(1.0), run_time=3.0)
        stay = Tex(r"parts above the $x$-axis stay the same", font_size=30, color=GREY_A).next_to(rule, DOWN, buff=0.15).align_to(rule, LEFT)
        self.at(683.5)
        self.play(FadeIn(stay), run_time=0.8)
        data = VGroup(MathTex(r"\text{Domain} = \mathbb{R}", font_size=36),
                      MathTex(r"\text{Range} = [0,\,1]", font_size=36, color=YELLOW_3B),
                      MathTex(r"\text{Period} = \pi", font_size=36, color=YELLOW_3B)).arrange(RIGHT, buff=1.0)
        data.to_edge(DOWN, buff=0.6)
        self.at(691.0)
        self.play(Write(data[0]), run_time=1.0)
        self.at(697.0)
        self.play(Write(data[1]), run_time=1.0)
        brace = BraceBetweenPoints(ax.c2p(0, -0.3), ax.c2p(PI, -0.3), direction=DOWN, color=YELLOW_3B).shift(DOWN * 0.35)
        self.at(703.0)
        self.play(GrowFromCenter(brace), Write(data[2]), run_time=1.2)
        self.at(716.6)
        self.clear()

    # ============================================================ -|tan x| 717 - 764
    def neg_abs_tan(self):
        q = MathTex(r"\text{(b)}\ \ p(x) = -\,|\tan x|", font_size=46).to_corner(UL, buff=0.4)
        self.play(Write(q), run_time=1.2)
        labels = {k: v for k, v in PI_LABELS.items() if -1.6 * PI < k < 1.6 * PI}
        ax, marks = trig_axes(-3.2, 3.2, 4.4, x_min=-1.6 * PI, x_max=1.6 * PI, x_len=7.4, labels=labels, y_marks=(), fs=22)
        VGroup(ax, marks).move_to(DOWN * 0.45 + LEFT * 3.1)
        asy = VGroup(*[DashedLine(ax.c2p(k * PI / 2, -3.2), ax.c2p(k * PI / 2, 3.2), color=GREY_B, dash_length=0.08,
                                  stroke_width=2) for k in (-3, -1, 1, 3)])
        a, s = ValueTracker(0.0), ValueTracker(1.0)

        def f(x):
            y = np.tan(x)
            if y < 0:
                y = (1 - 2 * a.get_value()) * y
            return s.get_value() * y

        g = always_redraw(lambda: tan_branches(ax, f, [-PI, 0, PI], color=RED_3B))
        self.at(719.0)
        self.play(Create(ax), FadeIn(marks), Create(asy), run_time=1.5)
        self.play(Create(g), run_time=2.0)
        name = always_redraw(lambda: MathTex(
            r"\tan x" if a.get_value() < 0.98 and s.get_value() > 0.98 else
            (r"|\tan x|" if s.get_value() > 0 else r"-|\tan x|"), font_size=40, color=RED_3B).to_edge(RIGHT, buff=0.6).shift(UP * 2.4))
        self.add(name)
        steps = VGroup(
            Tex(r"\textbf{1.} $|\tan x|$: parts below the $x$-axis flip up", font_size=30, color=GREEN_3B),
            Tex(r"\textbf{2.} $-$ outside: reflection in the $x$-axis", font_size=30, color=GOLD_3B),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.3).shift(UP * 1.3)
        self.at(724.0)
        self.play(FadeIn(steps[0]), run_time=0.8)
        self.play(a.animate.set_value(1.0), run_time=3.0)
        self.at(737.0)
        self.play(FadeIn(steps[1]), run_time=0.8)
        self.play(s.animate.set_value(-1.0), run_time=3.0)
        data = VGroup(MathTex(r"\text{Domain} = \mathbb{R}\setminus\{k\tfrac{\pi}{2},\ k\text{ odd}\}", font_size=32),
                      MathTex(r"\text{Range} = (-\infty,\,0]", font_size=34, color=YELLOW_3B)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        data.next_to(steps, DOWN, buff=0.6).align_to(steps, LEFT)
        sm = Tex(r"(same as $\tan x$)", font_size=26, color=GREY_A).next_to(data[0], DOWN, buff=0.08).align_to(data[0], LEFT)
        self.at(749.5)
        self.play(Write(data[0]), FadeIn(sm), run_time=1.5)
        self.at(756.0)
        self.play(Write(data[1].next_to(sm, DOWN, buff=0.3).align_to(data[0], LEFT)), run_time=1.2)
        dn = Arrow(ax.c2p(0, -0.2), ax.c2p(0, -3.2), buff=0, color=YELLOW_3B, stroke_width=5)
        self.play(GrowArrow(dn), run_time=1.0)
        self.at(764.3)
        self.clear()

    # ============================================================ PROBLEM 7 764 - 917
    def problem7(self):
        prob = Tex(r"\underline{Problem 7:} \ \textbf{Complete} the following", font_size=40).to_corner(UL, buff=0.35)
        self.play(Write(prob), run_time=1.2)
        qs = VGroup(
            MathTex(r"\text{(a) The solution of } (x^2 - x - 2)\sin x = 0 \text{ is } x = \dots", font_size=34),
            MathTex(r"\text{(b) The zeros of } y = 4\sin 3x \text{ are } x = \dots", font_size=34),
            MathTex(r"\text{(c) The period of } y = 5\tan 2x \text{ is } \dots", font_size=34),
            MathTex(r"\text{(d) The range of } y = -3\cos 2x \text{ is } \dots", font_size=34),
        ).arrange(DOWN, buff=1.05, aligned_edge=LEFT).next_to(prob, DOWN, buff=0.45).align_to(prob, LEFT)
        self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * 0.2) for q in qs], lag_ratio=0.25), run_time=2.0)

        def ans(tex, q, color=YELLOW_3B):
            return MathTex(tex, font_size=34, color=color).next_to(q, RIGHT, buff=0.3)

        def work(tex, q, fs=30):
            return MathTex(tex, font_size=fs, color=GREEN_3B).next_to(q, DOWN, buff=0.18).align_to(q, LEFT).shift(RIGHT * 0.5)

        # (a)
        self.at(769.5)
        self.play(Indicate(qs[0], color=WHITE, scale_factor=1.04), run_time=1.2)
        wa1 = work(r"x^2 - x - 2 = 0 \quad \text{or} \quad \sin x = 0", qs[0])
        self.at(782.0)
        self.play(Write(wa1), run_time=2.0)
        wa2 = MathTex(r"(x-2)(x+1)=0 \Rightarrow x = 2,\,-1", font_size=30, color=GREEN_3B).next_to(wa1, RIGHT, buff=0.8)
        self.at(790.0)
        self.play(Write(wa2), run_time=2.0)
        wa3 = MathTex(r"\sin x = 0 \Rightarrow x = n\pi", font_size=30, color=GREEN_3B).next_to(wa2, RIGHT, buff=0.6)
        self.at(805.0)
        self.play(Write(wa3), run_time=1.5)
        a_ans = ans(r"-1,\ 2,\ n\pi \ \ (n\in\mathbb{Z})", qs[0])
        self.at(815.0)
        self.play(Write(a_ans), run_time=1.8)

        # (b)
        self.at(824.0)
        self.play(Indicate(qs[1], color=WHITE, scale_factor=1.04), run_time=1.2)
        wb1 = work(r"4 \text{ outside: affects the range, not the zeros}", qs[1])
        self.at(828.0)
        self.play(Write(wb1), run_time=1.8)
        wb2 = MathTex(r"(\text{standard zeros of } \sin x) \div 3 = n\pi/3", font_size=30, color=GREEN_3B).next_to(wb1, RIGHT, buff=0.8)
        self.at(852.0)
        self.play(Write(wb2), run_time=2.0)
        b_ans = ans(r"n\pi/3,\ n\in\mathbb{Z}", qs[1])
        self.at(858.0)
        self.play(Write(b_ans), run_time=1.2)

        # (c)
        self.at(863.0)
        self.play(Indicate(qs[2], color=WHITE, scale_factor=1.04), run_time=1.2)
        wc1 = work(r"\text{the number next to } x \text{ affects the period}", qs[2])
        self.at(872.0)
        self.play(Write(wc1), run_time=1.8)
        wc2 = MathTex(r"(\text{standard period of } \tan x) \div 2 = \pi/2", font_size=30, color=GREEN_3B).next_to(wc1, RIGHT, buff=0.8)
        self.at(886.0)
        self.play(Write(wc2), run_time=2.0)
        c_ans = ans(r"\pi/2", qs[2])
        self.at(891.0)
        self.play(Write(c_ans), run_time=1.0)

        # (d)
        self.at(895.5)
        self.play(Indicate(qs[3], color=WHITE, scale_factor=1.04), run_time=1.2)
        wd1 = work(r"\text{the outside number affects the range:}\quad [-1,1] \times (-3) \to [-3,\,3]", qs[3])
        self.at(904.6)
        self.play(Write(wd1), run_time=2.5)
        d_ans = ans(r"[-3,\,3]", qs[3])
        self.at(910.0)
        self.play(Write(d_ans), run_time=1.0)
        boxes = VGroup(*[SurroundingRectangle(a, color=YELLOW_3B, buff=0.1, corner_radius=0.06) for a in (a_ans, b_ans, c_ans, d_ans)])
        self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.2), run_time=1.6)

    # ============================================================ END CARD
    def credits(self):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
        name = Tex(r"\textbf{Abdelrahman Gamal}", font_size=72)
        role = Tex("Exploring the Beauty of Mathematics", font_size=44, color=BLUE_3B)
        line = Line(LEFT * 3.6, RIGHT * 3.6, color=GREEN_3B, stroke_width=3)
        card = VGroup(name, line, role).arrange(DOWN, buff=0.4)
        self.play(Write(name), run_time=2.0)
        self.play(GrowFromCenter(line), FadeIn(role, shift=UP * 0.2), run_time=1.2)
        self.wait(4.0)
        self.play(FadeOut(card), run_time=1.0)
