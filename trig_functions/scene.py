"""Trig functions: sin, cos, tan (graph, domain, range, period, zeros) and sketching k*sin(x), sin(kx).

3Blue1Brown style (black background), synced to the teacher's recorded voice (audio/voice.wav).
`self.at(t)` waits until second t of the voice track.

Render:
    manim -qh --fps 30 scene.py TrigFunctions
"""
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
VOICE = HERE / "audio" / "voice.wav"
VOICE_END = 436.1

config.background_color = "#000000"
BLUE_3B = "#58C4DD"
GREEN_3B = "#83C167"
RED_3B = "#FC6255"
YELLOW_3B = "#FFFF00"
GOLD_3B = "#F0AC5F"
GREY_3B = "#777777"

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


class TrigFunctions(Scene):
    def at(self, t):
        dt = t - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def clear(self, run_time=0.8, keep=()):
        out = [m for m in self.mobjects if m not in keep]
        if out:
            self.play(*[FadeOut(m) for m in out], run_time=run_time)

    def construct(self):
        self.add_sound(str(VOICE))
        self.intro()
        self.sine()
        self.cosine()
        self.tangent()
        self.sketch_amplitude()
        self.sketch_period()
        self.at(VOICE_END + 0.4)
        self.credits()

    # ------------------------------------------------------------ helpers
    def data_list(self, rows, top=-0.75):
        head = Tex(r"\textbf{Data:}", font_size=40, color=GREEN_3B)
        head.to_edge(LEFT, buff=0.6).set_y(top)
        items = []
        prev = head
        for i, (name, val) in enumerate(rows):
            t = Tex(rf"\textbf{{{i + 1}.}} {name}:", font_size=36, color=GREEN_3B)
            v = MathTex(val, font_size=38)
            row = VGroup(t, v).arrange(RIGHT, buff=0.3)
            row.next_to(prev, DOWN, buff=0.28).align_to(head, LEFT).shift(RIGHT * 0.3 * (i == 0 and 1 or 0))
            row.align_to(head, LEFT).shift(RIGHT * 0.3)
            items.append(row)
            prev = row
        return head, items

    # ============================================================ INTRO
    def intro(self):
        title = Tex(r"\textbf{Trig functions}", font_size=72)
        line = Line(LEFT * 3, RIGHT * 3, color=GREEN_3B).next_to(title, DOWN, buff=0.25)
        fns = MathTex(r"\sin x", r"\quad", r"\cos x", r"\quad", r"\tan x", font_size=52)
        fns[0].set_color(GOLD_3B); fns[2].set_color(BLUE_3B); fns[4].set_color(RED_3B)
        fns.next_to(line, DOWN, buff=0.5)
        self.play(Write(title), run_time=1.6)
        self.play(Create(line), run_time=0.6)
        self.at(5.0)
        self.play(LaggedStart(*[FadeIn(fns[i], shift=UP * 0.2) for i in (0, 2, 4)], lag_ratio=0.3), run_time=1.5)
        self.at(7.5)
        self.clear()

    # ============================================================ SINE
    def sine(self):
        head = MathTex(r"\textbf{1)}\ \ f(x) = \sin(x)", font_size=46).to_corner(UL, buff=0.4)
        head[0][-6:].set_color(GOLD_3B)
        ax, marks = trig_axes(-1.5, 1.5, 3.0)
        VGroup(ax, marks).move_to(UP * 1.1)
        self.at(7.8)
        self.play(Write(head), run_time=1.2)
        per = Tex("periodic function: repeats at regular intervals", font_size=32, color=GREY_A)
        per.next_to(head, RIGHT, buff=0.6)
        self.at(10.5)
        self.play(FadeIn(per), run_time=0.8)
        self.at(15.5)
        self.play(Create(ax), FadeIn(marks), run_time=1.8)

        f = np.sin
        main = ax.plot(f, x_range=[0, 2 * PI], color=YELLOW_3B, stroke_width=5)
        self.at(20.6)
        self.play(Indicate(VGroup(*[m for m in marks if isinstance(m, MathTex) and m.get_tex_string() in (r"2\pi",)]),
                           color=YELLOW_3B), run_time=1.2)
        self.at(25.0)
        self.play(Create(main), run_time=6.0, rate_func=linear)
        div = DashedLine(ax.c2p(2 * PI, -1.5), ax.c2p(2 * PI, 1.5), color=GOLD_3B, dash_length=0.07)
        orig = Tex("original period", font_size=30, color=YELLOW_3B).next_to(ax.c2p(PI, 1.05), UP, buff=0.1)
        self.play(Create(div), FadeIn(orig), run_time=1.0)

        right = ax.plot(f, x_range=[2 * PI, 3.2 * PI], color=GOLD_3B, stroke_width=4, stroke_opacity=0.75)
        left = ax.plot(f, x_range=[-2.2 * PI, 0], color=GOLD_3B, stroke_width=4, stroke_opacity=0.75)
        self.at(38.0)
        self.play(Create(right), run_time=2.0)
        self.play(Create(left.reverse_points()), run_time=2.5)
        self.at(46.0)
        self.play(FadeOut(per), FadeOut(orig), run_time=0.6)

        dhead, rows = self.data_list([
            ("Domain", r"\mathbb{R}"), ("Range", r"[-1,\,1]"), ("Period", r"2\pi"),
            ("Zeros", r"\{\dots,-2\pi,-\pi,0,\pi,2\pi,\dots\}"),
        ])
        self.play(Write(dhead), run_time=0.8)

        # domain
        x_line = Line(ax.c2p(-2.25 * PI, 0), ax.c2p(3.25 * PI, 0), color=GREEN_3B, stroke_width=8)
        self.at(52.5)
        self.play(Write(rows[0][0]), run_time=1.0)
        acc = Tex("accepted inputs", font_size=28, color=GREY_A).next_to(rows[0][0], RIGHT, buff=2.2)
        self.play(FadeIn(acc), run_time=0.6)
        self.at(57.0)
        self.play(ShowPassingFlash(x_line.copy(), time_width=0.6), run_time=1.8)
        self.at(60.0)
        self.play(FadeOut(acc), Write(rows[0][1]), run_time=1.0)

        # range
        y_band = Line(ax.c2p(-0.0, -1), ax.c2p(0, 1), color=GREEN_3B, stroke_width=10)
        hi = DashedLine(ax.c2p(-2.25 * PI, 1), ax.c2p(3.25 * PI, 1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        lo = DashedLine(ax.c2p(-2.25 * PI, -1), ax.c2p(3.25 * PI, -1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        self.at(63.0)
        self.play(Write(rows[1][0]), run_time=1.0)
        self.play(Create(hi), Create(lo), run_time=1.2)
        self.play(Create(y_band), run_time=0.8)
        self.at(69.0)
        self.play(Write(rows[1][1]), run_time=1.0)
        self.play(FadeOut(VGroup(hi, lo, y_band)), run_time=0.6)

        # period
        brace = BraceBetweenPoints(ax.c2p(0, -1.15), ax.c2p(2 * PI, -1.15), direction=DOWN, color=YELLOW_3B)
        brace.shift(DOWN * 0.35)
        self.at(72.0)
        self.play(Write(rows[2][0]), run_time=1.0)
        self.play(Indicate(main, color=YELLOW_3B, scale_factor=1.0), run_time=1.5)
        self.at(80.0)
        self.play(GrowFromCenter(brace), run_time=0.8)
        self.play(Write(rows[2][1]), run_time=1.0)
        self.at(85.0)
        self.play(FadeOut(brace), run_time=0.5)

        # zeros
        self.play(Write(rows[3][0]), run_time=1.0)
        zd = {k: Dot(ax.c2p(k * PI, 0), color=RED_3B, radius=0.08) for k in (-2, -1, 0, 1, 2, 3)}
        self.at(95.0)
        for k in (0, 1, 2, 3):
            self.play(GrowFromCenter(zd[k]), run_time=0.5)
            self.wait(0.6)
        self.at(104.0)
        for k in (-1, -2):
            self.play(GrowFromCenter(zd[k]), run_time=0.5)
            self.wait(0.6)
        self.play(Write(rows[3][1]), run_time=2.0)
        kpi = MathTex(r"\equiv \{\,k\pi,\ k\in\mathbb{Z}\,\}", font_size=40, color=YELLOW_3B)
        kpi.next_to(rows[3][1], RIGHT, buff=0.35)
        mult = Tex(r"multiples of $\pi$", font_size=30, color=GREY_A).next_to(kpi, DOWN, buff=0.15)
        self.at(110.5)
        self.play(Write(kpi), run_time=1.8)
        self.play(FadeIn(mult), run_time=0.8)
        self.at(117.0)
        self.clear()

    # ============================================================ COSINE
    def cosine(self):
        head = MathTex(r"\textbf{2)}\ \ f(x) = \cos(x)", font_size=46).to_corner(UL, buff=0.4)
        head[0][-6:].set_color(BLUE_3B)
        ax, marks = trig_axes(-1.5, 1.5, 3.0)
        VGroup(ax, marks).move_to(UP * 1.1)
        self.play(Write(head), Create(ax), FadeIn(marks), run_time=1.6)
        per = Tex("also a periodic wave", font_size=32, color=GREY_A).next_to(head, RIGHT, buff=0.6)
        self.play(FadeIn(per), run_time=0.8)

        f = np.cos
        main = ax.plot(f, x_range=[0, 2 * PI], color=YELLOW_3B, stroke_width=5)
        start = Dot(ax.c2p(0, 1), color=YELLOW_3B)
        self.at(134.5)
        self.play(GrowFromCenter(start), run_time=0.5)
        self.play(Create(main), run_time=8.0, rate_func=linear)
        self.play(FadeOut(start), run_time=0.3)
        right = ax.plot(f, x_range=[2 * PI, 3.2 * PI], color=BLUE_3B, stroke_width=4, stroke_opacity=0.8)
        left = ax.plot(f, x_range=[-2.2 * PI, 0], color=BLUE_3B, stroke_width=4, stroke_opacity=0.8)
        self.at(147.5)
        self.play(Create(right), run_time=2.0)
        self.play(Create(left.reverse_points()), run_time=2.5)
        self.play(FadeOut(per), run_time=0.5)

        dhead, rows = self.data_list([
            ("Domain", r"\mathbb{R}"), ("Range", r"[-1,\,1]"), ("Period", r"2\pi"),
            ("Zeros", r"\{\dots,-\tfrac{3\pi}{2},-\tfrac{\pi}{2},\tfrac{\pi}{2},\tfrac{3\pi}{2},\dots\}"),
        ])
        self.play(Write(dhead), run_time=0.6)
        self.at(153.0)
        self.play(Write(rows[0][0]), run_time=1.0)
        self.at(158.5)
        self.play(Write(rows[0][1]), run_time=0.8)

        hi = DashedLine(ax.c2p(-2.25 * PI, 1), ax.c2p(3.25 * PI, 1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        lo = DashedLine(ax.c2p(-2.25 * PI, -1), ax.c2p(3.25 * PI, -1), color=GREEN_3B, dash_length=0.08, stroke_width=2)
        self.at(161.5)
        self.play(Write(rows[1][0]), Create(hi), Create(lo), run_time=1.5)
        self.at(165.5)
        self.play(Write(rows[1][1]), run_time=1.0)
        self.play(FadeOut(VGroup(hi, lo)), run_time=0.5)

        brace = BraceBetweenPoints(ax.c2p(0, -1.15), ax.c2p(2 * PI, -1.15), direction=DOWN, color=YELLOW_3B).shift(DOWN * 0.35)
        self.at(169.0)
        self.play(Write(rows[2][0]), GrowFromCenter(brace), run_time=1.2)
        self.play(Write(rows[2][1]), run_time=0.8)
        self.at(175.0)
        self.play(FadeOut(brace), Write(rows[3][0]), run_time=1.0)

        zs = [0.5, 1.5, 2.5, -0.5, -1.5]
        dots = [Dot(ax.c2p(k * PI, 0), color=RED_3B, radius=0.08) for k in zs]
        self.at(182.0)
        for d in dots[:3]:
            self.play(GrowFromCenter(d), run_time=0.5)
            self.wait(0.8)
        self.at(192.0)
        for d in dots[3:]:
            self.play(GrowFromCenter(d), run_time=0.5)
            self.wait(0.5)
        self.play(Write(rows[3][1]), run_time=1.5)
        odd = MathTex(r"\equiv \{\,k\tfrac{\pi}{2},\ k \text{ odd integer}\,\}", font_size=38, color=YELLOW_3B)
        odd.next_to(rows[3], RIGHT, buff=0.35)
        self.at(197.8)
        self.play(Write(odd), run_time=2.2)
        self.at(203.5)
        self.clear()

    # ============================================================ TANGENT
    def tangent(self):
        head = MathTex(r"\textbf{3)}\ \ f(x) = \tan(x)", font_size=46).to_corner(UL, buff=0.4)
        head[0][-6:].set_color(RED_3B)
        self.at(204.0)
        self.play(Write(head), run_time=1.2)
        frac = MathTex(r"= \frac{\sin(x)}{\cos(x)}", font_size=46).next_to(head, RIGHT, buff=0.2)
        frac[0][1:7].set_color(GOLD_3B); frac[0][8:].set_color(BLUE_3B)
        self.at(210.0)
        self.play(Write(frac), run_time=2.0)

        q = Tex(r"quotient $\Rightarrow$ exclude the zeros of the denominator", font_size=32, color=GREY_A)
        q.next_to(frac, RIGHT, buff=0.5)
        self.at(218.0)
        self.play(FadeIn(q), run_time=1.0)
        self.play(Indicate(frac[0][8:], color=RED_3B), run_time=1.2)

        labels = {k: v for k, v in PI_LABELS.items() if -1.75 * PI < k < 2.75 * PI}
        ax, marks = trig_axes(-3.2, 3.2, 3.6, x_min=-1.75 * PI, x_max=2.75 * PI, x_len=12.0,
                              labels=labels, y_marks=())
        VGroup(ax, marks).move_to(UP * 0.75)
        self.at(224.0)
        self.play(Create(ax), FadeIn(marks), run_time=1.5)
        asy = {k: DashedLine(ax.c2p(k * PI / 2, -3.2), ax.c2p(k * PI / 2, 3.2), color=GREY_B, dash_length=0.08,
                             stroke_width=2) for k in (-3, -1, 1, 3, 5)}
        self.at(236.5)
        for k in (1, 3, 5):
            self.play(Create(asy[k]), run_time=0.8)
            self.wait(0.5)
        self.at(244.0)
        for k in (-1, -3):
            self.play(Create(asy[k]), run_time=0.8)
            self.wait(0.4)
        excl = Tex(r"excluded: \ $x = k\frac{\pi}{2}$, $k$ odd (zeros of $\cos$)", font_size=32, color=GREY_A)
        excl.next_to(q, DOWN, buff=0.2).align_to(q, LEFT)
        self.at(250.5)
        self.play(FadeIn(excl), run_time=1.0)

        def branch(c):
            w = np.arctan(3.1)
            return ax.plot(np.tan, x_range=[c - w, c + w, 0.01], color=RED_3B, stroke_width=5)
        mainb = branch(0).set_color(YELLOW_3B)
        self.at(257.5)
        self.play(Create(mainb), run_time=3.0)
        others = [branch(c) for c in (PI, 2 * PI, -PI)]
        self.at(264.0)
        self.play(LaggedStart(*[Create(b) for b in others], lag_ratio=0.4), run_time=3.5)
        self.play(FadeOut(q), FadeOut(excl), run_time=0.5)

        dhead, rows = self.data_list([
            ("Domain", r"\mathbb{R}\setminus\{\,k\tfrac{\pi}{2},\ k \text{ odd integer}\,\}"),
            ("Range", r"\mathbb{R}"), ("Period", r"\pi"),
        ], top=-1.45)
        self.at(269.0)
        self.play(Write(dhead), Write(rows[0][0]), run_time=1.2)
        self.at(274.5)
        self.play(Write(rows[0][1]), run_time=2.5)
        zc = Tex(r"$=\mathbb{R}$ except the zeros of $\cos$", font_size=30, color=GREY_A).next_to(rows[0], RIGHT, buff=0.4)
        self.at(281.0)
        self.play(FadeIn(zc), run_time=0.8)

        up = Arrow(ax.c2p(-0.0, 0.3), ax.c2p(0, 3.2), buff=0, color=GREEN_3B, stroke_width=5)
        dn = Arrow(ax.c2p(0, -0.3), ax.c2p(0, -3.2), buff=0, color=GREEN_3B, stroke_width=5)
        self.at(285.5)
        self.play(Write(rows[1][0]), run_time=0.8)
        self.at(289.5)
        self.play(GrowArrow(up), GrowArrow(dn), run_time=1.5)
        self.play(Write(rows[1][1]), run_time=0.8)
        self.play(FadeOut(VGroup(up, dn)), run_time=0.5)

        brace = BraceBetweenPoints(ax.c2p(-PI / 2, -3.3), ax.c2p(PI / 2, -3.3), direction=DOWN, color=YELLOW_3B)
        self.at(296.5)
        self.play(Write(rows[2][0]), GrowFromCenter(brace), run_time=1.2)
        self.at(300.5)
        self.play(Write(rows[2][1]), run_time=0.8)
        self.at(303.4)
        self.clear()

    # ============================================================ SKETCHING 1: k sin x
    def small_axes(self, center, ymax=3.4, y_len=4.0, y_marks=(1, 2, 3, -1, -2, -3)):
        lab = {0.5 * PI: r"\tfrac{\pi}{2}", PI: r"\pi", 1.5 * PI: r"\tfrac{3\pi}{2}", 2 * PI: r"2\pi"}
        ax, marks = trig_axes(-ymax, ymax, y_len, x_min=-0.3, x_max=2.25 * PI, x_len=5.6,
                              labels=lab, y_marks=y_marks, fs=22)
        VGroup(ax, marks).move_to(center)
        return ax, marks

    def sketch_amplitude(self):
        title = Tex(r"\textbf{Sketching}", font_size=54).to_edge(UP, buff=0.3)
        uline = Underline(title, color=GREEN_3B)
        self.at(303.8)
        self.play(Write(title), Create(uline), run_time=1.2)
        rule = MathTex(r"f(x) = ", r"k", r"\cdot \text{trig}(x)", font_size=46)
        rule[1].set_color(RED_3B)
        rule.next_to(title, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        self.at(316.0)
        self.play(Write(rule), run_time=1.5)
        some = Tex("some number", font_size=28, color=RED_3B).next_to(rule[1], UP, buff=0.1)
        self.play(FadeIn(some), run_time=0.6)
        out = Tex(r"$k$ \emph{outside} $\Rightarrow$ affects the amplitude (stretch on the $y$-axis)",
                  font_size=32, color=GREEN_3B).next_to(rule, RIGHT, buff=0.5)
        self.at(323.5)
        self.play(FadeIn(out), run_time=1.0)

        ax1, m1 = self.small_axes(LEFT * 3.5 + DOWN * 1.4)
        ax2, m2 = self.small_axes(RIGHT * 3.5 + DOWN * 1.4)
        g1 = ax1.plot(np.sin, x_range=[0, 2 * PI], color=GOLD_3B, stroke_width=5)
        t1 = MathTex(r"\sin x", font_size=36, color=GOLD_3B).next_to(ax1.c2p(PI, 3.3), UP, buff=0)
        self.at(327.0)
        self.play(Create(ax1), FadeIn(m1), Create(ax2), FadeIn(m2), run_time=1.5)
        self.play(Create(g1), Write(t1), run_time=1.5)

        k = ValueTracker(1.0)
        g2 = always_redraw(lambda: ax2.plot(lambda x: k.get_value() * np.sin(x), x_range=[0, 2 * PI],
                                            color=RED_3B, stroke_width=5))
        t2 = always_redraw(lambda: MathTex(rf"{k.get_value():.0f}\sin x" if abs(k.get_value() - round(k.get_value())) < 0.02
                                           else rf"{k.get_value():.1f}\sin x", font_size=36, color=RED_3B)
                           .next_to(ax2.c2p(PI, 3.3), UP, buff=0))
        self.play(FadeIn(g2), FadeIn(t2), run_time=0.6)
        arrows = always_redraw(lambda: VGroup(
            Arrow(ax2.c2p(-0.15, 0), ax2.c2p(-0.15, k.get_value()), buff=0, color=YELLOW_3B, stroke_width=4,
                  max_tip_length_to_length_ratio=0.15),
            Arrow(ax2.c2p(-0.15, 0), ax2.c2p(-0.15, -k.get_value()), buff=0, color=YELLOW_3B, stroke_width=4,
                  max_tip_length_to_length_ratio=0.15)).shift(LEFT * 0.5))
        self.at(335.0)
        self.play(FadeIn(arrows), k.animate.set_value(2.0), run_time=2.5)
        rng = MathTex(r"\text{from } -2 \text{ to } 2", font_size=32, color=YELLOW_3B).next_to(ax2, DOWN, buff=0.15)
        self.play(FadeIn(rng), run_time=0.6)
        self.at(342.0)
        rng3 = MathTex(r"\text{from } -3 \text{ to } 3", font_size=32, color=YELLOW_3B).move_to(rng)
        self.play(k.animate.set_value(3.0), Transform(rng, rng3), run_time=2.5)
        self.at(351.5)
        self.play(Indicate(rng, color=YELLOW_3B), run_time=1.2)
        self.at(358.0)
        self.play(Circumscribe(out, color=YELLOW_3B), run_time=1.6)
        self.at(362.5)
        self.play(FadeOut(VGroup(rule, some, out, ax1, m1, ax2, m2, g1, t1, rng)), FadeOut(g2), FadeOut(t2),
                  FadeOut(arrows), run_time=0.8)
        self.title = VGroup(title, uline)

    # ============================================================ SKETCHING 2: sin(kx)
    def sketch_period(self):
        rule = MathTex(r"f(x) = \sin(", r"k", r"x)", font_size=46)
        rule[1].set_color(RED_3B)
        rule.next_to(self.title, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        self.play(Write(rule), run_time=1.5)
        some = Tex("some number", font_size=28, color=RED_3B).next_to(rule[1], UP, buff=0.1)
        self.play(FadeIn(some), run_time=0.6)
        ins = Tex(r"$k$ \emph{inside} $\Rightarrow$ affects the period (frequency)", font_size=32,
                  color=GREEN_3B).next_to(rule, RIGHT, buff=0.5)
        self.at(370.0)
        self.play(FadeIn(ins), run_time=1.0)

        ax1, m1 = self.small_axes(LEFT * 3.5 + DOWN * 2.0, ymax=1.5, y_len=2.6, y_marks=(1, -1))
        ax2, m2 = self.small_axes(RIGHT * 3.5 + DOWN * 2.0, ymax=1.5, y_len=2.6, y_marks=(1, -1))
        g1 = ax1.plot(np.sin, x_range=[0, 2 * PI], color=GOLD_3B, stroke_width=5)
        t1 = MathTex(r"\sin x", font_size=36, color=GOLD_3B).next_to(ax1.c2p(PI, 1.4), UP, buff=0)
        self.play(Create(ax1), FadeIn(m1), Create(ax2), FadeIn(m2), run_time=1.2)
        self.play(Create(g1), Write(t1), run_time=1.5)

        k = ValueTracker(1.0)
        g2 = always_redraw(lambda: ax2.plot(lambda x: np.sin(k.get_value() * x), x_range=[0, 2 * PI, 0.01],
                                            color=RED_3B, stroke_width=5))
        t2 = always_redraw(lambda: MathTex(rf"\sin({k.get_value():.0f}x)" if abs(k.get_value() - round(k.get_value())) < 0.02
                                           else rf"\sin({k.get_value():.1f}x)", font_size=36, color=RED_3B)
                           .next_to(ax2.c2p(PI, 1.4), UP, buff=0))
        self.play(FadeIn(g2), FadeIn(t2), run_time=0.5)
        self.at(380.0)
        self.play(k.animate.set_value(2.0), run_time=3.0)
        hl = ax2.plot(lambda x: np.sin(2 * x), x_range=[0, PI, 0.01], color=YELLOW_3B, stroke_width=7)
        self.at(386.0)
        self.play(ShowPassingFlash(hl, time_width=0.8), run_time=1.5)
        waves = Tex(r"$2$ waves in $[0, 2\pi]$", font_size=30, color=YELLOW_3B).next_to(ax2, DOWN, buff=0.15)
        self.at(391.0)
        self.play(FadeIn(waves), run_time=0.8)
        self.at(398.0)
        w3 = Tex(r"$3$ waves in $[0, 2\pi]$", font_size=30, color=YELLOW_3B).move_to(waves)
        self.play(k.animate.set_value(3.0), Transform(waves, w3), run_time=2.5)
        self.at(406.0)
        same = Tex(r"range stays $[-1,1]$", font_size=30, color=GREY_A).next_to(waves, DOWN, buff=0.12)
        self.play(FadeIn(same), run_time=0.8)

        formula = MathTex(r"\text{New period} = \frac{\text{standard period}}{", r"k", r"}", font_size=42)
        formula[1].set_color(RED_3B)
        formula.move_to(UP * 1.25).to_edge(LEFT, buff=0.8)
        self.at(416.0)
        self.play(Write(formula), run_time=2.5)
        self.play(k.animate.set_value(2.0), Transform(waves, Tex(r"$2$ waves in $[0, 2\pi]$", font_size=30,
                                                                    color=YELLOW_3B).move_to(waves)), run_time=1.5)
        ex = MathTex(r"\sin(", r"2", r"x):\quad \text{new period} = \frac{2\pi}{", r"2", r"} = \pi",
                     font_size=42)
        ex[1].set_color(RED_3B); ex[3].set_color(RED_3B)
        ex.next_to(formula, RIGHT, buff=0.8)
        self.at(424.5)
        self.play(Write(ex), run_time=3.0)
        brace = BraceBetweenPoints(ax2.c2p(0, -1.3), ax2.c2p(PI, -1.3), direction=DOWN, color=YELLOW_3B)
        bl = MathTex(r"\pi", font_size=32, color=YELLOW_3B).next_to(brace, DOWN, buff=0.05)
        self.play(FadeOut(waves), FadeOut(same), GrowFromCenter(brace), Write(bl), run_time=1.2)
        box = SurroundingRectangle(ex, color=YELLOW_3B, buff=0.15, corner_radius=0.08)
        self.at(431.0)
        self.play(Create(box), run_time=1.0)

    # ============================================================ END CARD
    def credits(self):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
        name = Tex(r"\textbf{Abdelrahman Gamal Ali}", font_size=72)
        role = Tex("Mathematics Teaching Assistant", font_size=44, color=BLUE_3B)
        line = Line(LEFT * 3.6, RIGHT * 3.6, color=GREEN_3B, stroke_width=3)
        card = VGroup(name, line, role).arrange(DOWN, buff=0.4)
        self.play(Write(name), run_time=2.0)
        self.play(GrowFromCenter(line), FadeIn(role, shift=UP * 0.2), run_time=1.2)
        self.wait(4.0)
        self.play(FadeOut(card), run_time=1.0)
