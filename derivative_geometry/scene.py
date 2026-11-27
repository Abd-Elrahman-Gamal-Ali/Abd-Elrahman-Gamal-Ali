"""Geometric meaning of the derivative + Problem 12 (two questions), with English voice-over.

Render (after running make_audio.py):
    manim -qh --fps 30 scene.py DerivativeGeometry
"""
import json
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
AUDIO = HERE / "audio"
DUR = json.loads((AUDIO / "durations.json").read_text())

# Dark "blackboard" palette (3Blue1Brown style)
config.background_color = "#000000"
INK = WHITE
GRN = "#83C167"      # green (steps, axes)
RED_INK = "#FC6255"  # red (curve, key numbers)
BROWN = "#C9A66B"
BLUE_INK = "#58C4DD"

for cls in (Tex, MathTex, Text):
    cls.set_default(color=INK)


def f(x):
    return 1 + 0.55 * x + 0.45 * np.sin(1.3 * x)


def df(x):
    return 0.55 + 0.585 * np.cos(1.3 * x)


def label_arrow(top, bottom, length=3.0, size=30):
    arr = Arrow(ORIGIN, RIGHT * length, buff=0, color=INK, stroke_width=4,
                max_tip_length_to_length_ratio=0.08)
    t = Tex(top, font_size=size, color=GRN).next_to(arr, UP, buff=0.1)
    grp = VGroup(arr, t)
    if bottom:
        b = Tex(bottom, font_size=size, color=GRN).next_to(arr, DOWN, buff=0.1)
        grp.add(b)
    return grp


def align_arrows(row):
    """Shift labelled-arrow groups so the arrow shaft sits at the row's math centre line."""
    maths = [m for m in row if not (isinstance(m, VGroup) and isinstance(m[0], Arrow))]
    y = maths[0].get_center()[1]
    for m in row:
        if isinstance(m, VGroup) and len(m) and isinstance(m[0], Arrow):
            m.shift(UP * (y - m[0].get_center()[1]))


class DerivativeGeometry(Scene):
    # ------------------------------------------------------------ helpers
    @contextmanager
    def voice(self, key, pad=0.4):
        self.add_sound(str(AUDIO / f"{key}.wav"))
        t0 = self.renderer.time
        yield DUR[key]
        rest = DUR[key] + pad - (self.renderer.time - t0)
        if rest > 0.03:
            self.wait(rest)

    def clear_all(self, run_time=0.8):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------ main
    def construct(self):
        self.part_meaning()
        self.problem_one()
        self.problem_two()
        self.outro()
        self.credits()

    # ============================================================ PART 1
    def part_meaning(self):
        title = Tex(r"\textbf{Geometric meaning of derivative}", font_size=54)
        with self.voice("intro"):
            self.play(Write(title), run_time=2.5)
            self.wait(1.5)
            self.play(title.animate.scale(0.75).to_corner(UL, buff=0.4), run_time=1.2)

        axes = Axes(
            x_range=[-1, 6.2, 1], y_range=[-1, 5.4, 1], x_length=6.6, y_length=5.2,
            axis_config={"color": GRN, "stroke_width": 4, "include_ticks": False,
                         "tip_width": 0.2, "tip_height": 0.2},
        ).to_edge(RIGHT, buff=1.0).shift(DOWN * 0.45)
        curve = axes.plot(f, x_range=[-0.75, 6.0], color=RED_INK, stroke_width=5)
        f_lab = MathTex("f(x)", color=RED_INK, font_size=38).next_to(curve.get_end(), RIGHT, buff=0.12)

        with self.voice("curve"):
            self.play(Create(axes), run_time=1.3)
            self.play(Create(curve), Write(f_lab), run_time=2.2)

        a = 4.6
        P = axes.c2p(a, f(a))
        dashed = DashedLine(axes.c2p(a, 0), P, color=BROWN, stroke_width=3, dash_length=0.08)
        tick = Line(UP * 0.1, DOWN * 0.1, color=INK, stroke_width=3).move_to(axes.c2p(a, 0))
        a_lab = MathTex("a", font_size=40).next_to(tick, DOWN, buff=0.15)
        dot = Dot(P, color=INK, radius=0.07)

        with self.voice("point"):
            self.play(Create(tick), Write(a_lab), run_time=1.2)
            self.play(Create(dashed), run_time=1.5)
            self.play(GrowFromCenter(dot), run_time=0.8)

        def tangent_at(x0, span=1.45, color=INK):
            m = df(x0)
            return Line(axes.c2p(x0 - span, f(x0) - m * span),
                        axes.c2p(x0 + span, f(x0) + m * span),
                        color=color, stroke_width=5)

        tangent = tangent_at(a, span=1.15)
        with self.voice("tangent"):
            self.play(Create(tangent), run_time=2.0)
            self.play(Indicate(dot, color=RED_INK, scale_factor=1.8), run_time=1.2)

        eq = MathTex("y", "=", "m", "x", "+", "c", font_size=44)
        eq.move_to(axes.c2p(2.9, 5.0))
        eq_arrow = Arrow(tangent.get_end() + LEFT * 0.1 + UP * 0.05, eq.get_right() + RIGHT * 0.05,
                         buff=0.08, color=INK, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        with self.voice("line_eq"):
            self.play(Write(eq), GrowArrow(eq_arrow), run_time=1.8)
            self.wait(2.0)
            self.play(Indicate(eq[2], color=RED_INK, scale_factor=1.6), run_time=1.3)
            self.wait(0.8)
            self.play(Indicate(eq[5], color=BLUE_INK, scale_factor=1.6), run_time=1.3)

        fa = MathTex("f'(a)", font_size=40, color=RED_INK)
        up_arrow = Arrow(ORIGIN, UP * 0.55, buff=0, color=INK, stroke_width=4,
                         max_tip_length_to_length_ratio=0.3)
        up_arrow.next_to(eq[2], DOWN, buff=0.05)
        fa.next_to(up_arrow, DOWN, buff=0.05)
        statement = Tex(r"$f'(a)$ = slope of the\\tangent line at $x=a$",
                        font_size=46, color=GRN).to_edge(LEFT, buff=0.5).shift(UP * 0.9)
        statement[0][0:5].set_color(RED_INK)
        mid = tangent.point_from_proportion(0.3)
        curved = CurvedArrow(statement.get_right() + RIGHT * 0.15 + DOWN * 0.1, mid + DOWN * 0.08 + LEFT * 0.05,
                             angle=-PI / 3, color=INK, stroke_width=4, tip_length=0.2)
        with self.voice("key"):
            self.play(Indicate(tangent, color=RED_INK), run_time=1.5)
            self.play(GrowArrow(up_arrow), Write(fa), run_time=1.5)
            self.wait(1.2)
            self.play(Write(statement), run_time=3.0)
            self.play(Create(curved), run_time=1.2)

        # ---- moving point demo
        tr = ValueTracker(a)
        static = VGroup(dashed, tick, a_lab, dot, tangent, eq, eq_arrow, up_arrow, fa, curved)
        mv_tan = always_redraw(lambda: tangent_at(tr.get_value(), color=INK))
        mv_dot = always_redraw(lambda: Dot(axes.c2p(tr.get_value(), f(tr.get_value())),
                                           color=RED_INK, radius=0.08))
        mv_dash = always_redraw(lambda: DashedLine(
            axes.c2p(tr.get_value(), 0), axes.c2p(tr.get_value(), f(tr.get_value())),
            color=BROWN, stroke_width=3, dash_length=0.08))
        read_lab = MathTex(r"\text{slope} = f'(x_0) \approx", font_size=42)
        read_num = DecimalNumber(df(a), num_decimal_places=2, font_size=42, color=RED_INK)
        readout = VGroup(read_lab, read_num).arrange(RIGHT, buff=0.2)
        readout.next_to(statement, DOWN, buff=1.0).align_to(statement, LEFT)
        read_num.add_updater(lambda d: d.set_value(df(tr.get_value())).next_to(read_lab, RIGHT, buff=0.2))
        box_read = SurroundingRectangle(readout, color=GRN, buff=0.18, corner_radius=0.1)

        with self.voice("moving"):
            self.play(FadeOut(static), FadeIn(mv_tan), FadeIn(mv_dot), FadeIn(mv_dash),
                      FadeIn(readout), Create(box_read), run_time=1.2)
            self.play(tr.animate.set_value(2.42), run_time=3.5, rate_func=smooth)
            self.play(tr.animate.set_value(0.05), run_time=3.5, rate_func=smooth)
            self.wait(0.5)
            self.play(tr.animate.set_value(2.42), run_time=3.0, rate_func=smooth)
            self.wait(0.8)
            self.play(tr.animate.set_value(a), run_time=2.5, rate_func=smooth)

        read_num.clear_updaters()
        box = SurroundingRectangle(statement, color=RED_INK, buff=0.25, stroke_width=5, corner_radius=0.1)
        with self.voice("remember"):
            self.play(FadeOut(readout), FadeOut(box_read), Create(box), run_time=1.5)
            self.play(Circumscribe(statement, color=GRN, time_width=0.6), run_time=2.0)

        # ---- recipe
        self.play(*[FadeOut(m) for m in (axes, curve, f_lab, mv_tan, mv_dot, mv_dash)],
                  VGroup(statement, box).animate.scale(0.8).next_to(title, DOWN, buff=0.4).align_to(title, LEFT),
                  run_time=1.2)
        steps = VGroup(
            Tex(r"\textbf{1.} Differentiate: find $y'$", font_size=44),
            Tex(r"\textbf{2.} Put $x=a$ to find the slope: $m = y'(a)$", font_size=44),
            Tex(r"\textbf{3.} Substitute the point in $y = mx + c$ to find $c$", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        recipe_t = Tex(r"\underline{Equation of the tangent at $x=a$:}", font_size=46, color=GRN)
        recipe = VGroup(recipe_t, steps).arrange(DOWN, aligned_edge=LEFT, buff=0.5).shift(DOWN * 0.9)
        with self.voice("recipe"):
            self.play(Write(recipe_t), run_time=1.5)
            self.wait(0.6)
            for s, w in zip(steps, (3.0, 4.0, 4.5)):
                self.play(FadeIn(s, shift=RIGHT * 0.3), run_time=1.0)
                self.wait(w)
        self.wait(0.6)
        self.clear_all()

    # ============================================================ PROBLEM 1
    def question_header(self, number, body):
        prob = Tex(r"\underline{Problem 12:}", font_size=44).to_corner(UL, buff=0.4)
        q = Tex(rf"\mbox{{\fbox{{{number}}}\ \ {body}}}", font_size=40)
        if q.width > 13.0:
            q.scale_to_fit_width(13.0)
        q.next_to(prob, DOWN, buff=0.3).align_to(prob, LEFT)
        return prob, q

    def problem_one(self):
        prob, q = self.question_header(
            "1", r"Write the equation of tangent to the curve $y = x^2 + \ln x$ at $(1,1)$.")
        with self.voice("p1_q"):
            self.play(Write(prob), run_time=1.2)
            self.play(Write(q), run_time=4.0)
            self.wait(2.5)
            self.play(Circumscribe(q[0][-6:-1], color=GRN), run_time=1.5)

        S = 42
        # Row 1:  y' = 2x + 1/x  --Put x=1-->  y'(1) = 2.1 + 1/1 = 3
        r1a = MathTex(r"y'", "=", "2x", "+", r"\frac{1}{x}", font_size=S, color=GRN)
        r1b = label_arrow(r"Put $x=1$", r"to find slope", length=2.6)
        r1c = MathTex(r"y'(1)", "=", r"2\cdot 1", "+", r"\frac{1}{1}", "=", "3", font_size=S, color=GRN)
        r1c[-1].set_color(RED_INK)
        row1 = VGroup(r1a, r1b, r1c).arrange(RIGHT, buff=0.45)
        align_arrows(row1)

        # Row 2: therefore eqn of tangent is y = 3x + C
        r2a = Tex(r"$\therefore$ eqn of tangent is", font_size=S, color=GRN)
        r2b = MathTex("y", "=", "3", "x", "+", "C", font_size=S, color=GRN)
        r2b[2].set_color(RED_INK)
        row2 = VGroup(r2a, r2b).arrange(RIGHT, buff=1.0)

        # Row 3: --sub by point (1,1)--> 1 = 3.1 + C --> C = -2
        r3a = label_arrow(r"sub by point $(1,1)$", r"to find $C$", length=3.0)
        r3b = MathTex("1", "=", "3", r"\cdot 1", "+", "C", font_size=S, color=GRN)
        r3b[2].set_color(RED_INK)
        r3c = Arrow(ORIGIN, RIGHT * 1.4, buff=0, color=INK, stroke_width=4,
                    max_tip_length_to_length_ratio=0.15)
        r3d = MathTex("C", "=", "-2", font_size=S, color=GRN)
        row3 = VGroup(r3a, r3b, r3c, r3d).arrange(RIGHT, buff=0.45)
        r3a.shift(UP * (r3b.get_center()[1] - r3a[0].get_center()[1]))

        # Row 4: therefore eqn of tangent is y = 3x - 2
        r4a = Tex(r"$\therefore$ eqn of tangent is", font_size=S, color=GRN)
        r4b = MathTex("y", "=", "3", "x", "-", "2", font_size=S + 4, color=GRN)
        r4b[2].set_color(RED_INK)
        row4 = VGroup(r4a, r4b).arrange(RIGHT, buff=0.6)

        rows = VGroup(row1, row2, row3, row4).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        rows.next_to(q, DOWN, buff=0.6).align_to(q, LEFT).shift(RIGHT * 0.2)
        if rows.width > 13:
            rows.scale_to_fit_width(13).align_to(q, LEFT)
        num = Tex(r"\fbox{1}", font_size=36, color=GRN).next_to(row1, LEFT, buff=0.25)

        with self.voice("p1_diff"):
            self.play(FadeIn(num), Write(r1a[0:2]), run_time=1.2)
            self.wait(2.0)
            self.play(Write(r1a[2]), run_time=1.0)
            self.wait(2.4)
            self.play(Write(r1a[3:]), run_time=1.2)
            self.wait(1.5)
            self.play(Indicate(r1a, color=RED_INK, scale_factor=1.15), run_time=1.3)

        with self.voice("p1_slope"):
            self.play(GrowArrow(r1b[0]), FadeIn(r1b[1:]), run_time=1.5)
            self.play(Write(r1c[0:5]), run_time=3.0)
            self.play(Write(r1c[5:]), run_time=1.2)
            self.play(Circumscribe(r1c[-1], color=RED_INK, shape=Circle), run_time=1.2)

        with self.voice("p1_eq"):
            self.play(Write(r2a), run_time=1.8)
            self.play(TransformFromCopy(r1c[-1], r2b[2]), Write(r2b[0:2]), Write(r2b[3:]), run_time=1.8)

        with self.voice("p1_c"):
            self.play(GrowArrow(r3a[0]), FadeIn(r3a[1:]), run_time=1.5)
            self.play(Write(r3b), run_time=2.5)
            self.play(GrowArrow(r3c), run_time=0.7)
            self.play(Write(r3d), run_time=1.3)

        box = SurroundingRectangle(row4, color=RED_INK, buff=0.2, stroke_width=4, corner_radius=0.08)
        with self.voice("p1_ans"):
            self.play(Write(r4a), run_time=1.3)
            self.play(Write(r4b), run_time=1.5)
            self.play(Create(box), run_time=1.0)
        self.wait(0.8)

        # ---- graph check
        answer = VGroup(row4.copy(), box.copy())
        self.play(*[FadeOut(m) for m in (num, row1, row2, row3, q)], FadeOut(VGroup(row4, box)),
                  answer.animate.scale(0.85).next_to(prob, DOWN, buff=0.5).align_to(prob, LEFT),
                  run_time=1.2)
        axes = Axes(x_range=[-0.5, 2.5, 1], y_range=[-3, 6, 1], x_length=6.2, y_length=6.2,
                    axis_config={"color": GRN, "stroke_width": 3, "font_size": 28,
                                 "tip_width": 0.18, "tip_height": 0.18},
                    ).add_coordinates().to_edge(RIGHT, buff=1.8).shift(DOWN * 0.3)
        for lbl in axes.coordinate_labels:
            lbl.set_color(INK)
        curve = axes.plot(lambda x: x**2 + np.log(x), x_range=[0.08, 2.25], color=RED_INK, stroke_width=5)
        c_lab = MathTex(r"y = x^2 + \ln x", font_size=36, color=RED_INK).next_to(curve.get_end(), LEFT, buff=0.2)
        line = axes.plot(lambda x: 3 * x - 2, x_range=[-0.2, 2.4], color=INK, stroke_width=4)
        l_lab = MathTex("y = 3x - 2", font_size=36).next_to(line.get_end(), RIGHT, buff=0.1).shift(DOWN * 0.3)
        P = Dot(axes.c2p(1, 1), color=BLUE_INK, radius=0.09)
        p_lab = MathTex("(1,1)", font_size=36, color=BLUE_INK).next_to(P, RIGHT, buff=0.18)
        with self.voice("p1_graph"):
            self.play(Create(axes), run_time=1.6)
            self.play(Create(curve), Write(c_lab), run_time=2.5)
            self.wait(1.8)
            self.play(Create(line), Write(l_lab), run_time=2.5)
            self.wait(0.8)
            self.play(GrowFromCenter(P), Write(p_lab), run_time=1.0)
            self.play(Flash(P, color=BLUE_INK, flash_radius=0.4), run_time=1.0)
        self.wait(0.6)
        self.clear_all()

    # ============================================================ PROBLEM 2
    def problem_two(self):
        prob, q = self.question_header(
            "2", r"At what point a tangent with slope $3$ touches the curve $y = e^{2x} - 2e^{x} + 3x$\,?")
        with self.voice("p2_q"):
            self.play(Write(prob), run_time=1.0)
            self.play(Write(q), run_time=4.5)

        idea = Tex(r"slope of tangent $= y'$", font_size=40, color=BLUE_INK)
        idea.next_to(q, DOWN, buff=0.35).to_edge(RIGHT, buff=0.6)
        idea_box = SurroundingRectangle(idea, color=BLUE_INK, buff=0.15, corner_radius=0.08)
        with self.voice("p2_idea"):
            self.wait(3.0)
            self.play(Write(idea), Create(idea_box), run_time=2.0)

        S = 40
        L1 = MathTex(r"y'", "=", r"2e^{2x}", "-", r"2e^{x}", "+", "3", font_size=S, color=GRN)
        L2a = Tex(r"slope $=3$", font_size=S, color=GRN)
        L2b = MathTex(r"\Rightarrow", font_size=S, color=INK)
        L2c = MathTex(r"2e^{2x} - 2e^{x} + 3", "=", "3", font_size=S, color=GRN)
        L2c[2].set_color(RED_INK)
        L2 = VGroup(L2a, L2b, L2c).arrange(RIGHT, buff=0.3)
        L3 = MathTex(r"2e^{2x} - 2e^{x}", "=", "0", font_size=S, color=GRN)
        L4 = MathTex(r"2e^{x}", r"\left(e^{x} - 1\right)", "=", "0", font_size=S, color=GRN)
        L5 = MathTex(r"e^{x} \neq 0", r"\;\Rightarrow\;", r"e^{x} - 1 = 0", r"\;\Rightarrow\;",
                     r"e^{x} = 1", r"\;\Rightarrow\;", "x = 0", font_size=S, color=GRN)
        L5[-1].set_color(RED_INK)
        L6 = MathTex("y", "=", r"e^{0} - 2e^{0} + 3(0)", "=", "1 - 2", "=", "-1", font_size=S, color=GRN)
        L6[-1].set_color(RED_INK)
        L7 = Tex(r"$\therefore$ The point is $(0,\,-1)$", font_size=S + 4, color=GRN)
        lines = VGroup(L1, L2, L3, L4, L5, L6, L7).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        lines.next_to(q, DOWN, buff=0.45).align_to(q, LEFT).shift(RIGHT * 0.3)
        if lines.get_bottom()[1] < -3.75:
            lines.scale((lines.get_top()[1] + 3.75) / lines.height, about_edge=UL)
        num = Tex(r"\fbox{2}", font_size=34, color=GRN).next_to(L1, LEFT, buff=0.25)

        with self.voice("p2_diff"):
            self.play(FadeIn(num), Write(L1[0:2]), run_time=1.0)
            self.wait(1.2)
            self.play(Write(L1[2]), run_time=1.2)
            self.wait(2.6)
            self.play(Write(L1[3:5]), run_time=1.2)
            self.wait(2.0)
            self.play(Write(L1[5:]), run_time=1.0)
            self.wait(2.0)
            self.play(Indicate(L1, color=RED_INK, scale_factor=1.12), run_time=1.3)

        with self.voice("p2_set"):
            self.play(Write(L2), run_time=2.5)

        with self.voice("p2_sub"):
            self.play(Write(L3), run_time=2.5)

        with self.voice("p2_fact"):
            self.wait(1.5)
            self.play(Write(L4), run_time=3.0)

        with self.voice("p2_x"):
            self.play(Write(L5[0:2]), run_time=1.8)
            self.wait(1.0)
            self.play(Write(L5[2:4]), run_time=1.5)
            self.wait(0.8)
            self.play(Write(L5[4:6]), run_time=1.2)
            self.play(Write(L5[6]), run_time=0.9)
            self.play(Circumscribe(L5[6], color=RED_INK), run_time=1.2)

        with self.voice("p2_y"):
            self.wait(3.5)
            self.play(Write(L6[0:3]), run_time=3.5)
            self.wait(1.0)
            self.play(Write(L6[3:5]), run_time=1.5)
            self.play(Write(L6[5:]), run_time=1.0)
            self.play(Circumscribe(L6[-1], color=RED_INK), run_time=1.2)

        box = SurroundingRectangle(L7, color=RED_INK, buff=0.18, stroke_width=4, corner_radius=0.08)
        with self.voice("p2_ans"):
            self.play(Write(L7), run_time=2.0)
            self.play(Create(box), run_time=1.0)
        self.wait(0.8)

        # ---- graph
        answer = VGroup(L7.copy(), box.copy())
        self.play(*[FadeOut(m) for m in (num, L1, L2, L3, L4, L5, L6, q, idea, idea_box)],
                  FadeOut(VGroup(L7, box)),
                  answer.animate.scale(0.85).next_to(prob, DOWN, buff=0.5).align_to(prob, LEFT),
                  run_time=1.2)
        axes = Axes(x_range=[-2.5, 1.5, 1], y_range=[-7, 6, 1], x_length=6.0, y_length=6.6,
                    axis_config={"color": GRN, "stroke_width": 3, "font_size": 26,
                                 "tip_width": 0.18, "tip_height": 0.18},
                    y_axis_config={"numbers_to_include": [-6, -4, -2, 2, 4]},
                    x_axis_config={"numbers_to_include": [-2, -1, 1]},
                    ).add_coordinates().to_edge(RIGHT, buff=0.6).shift(DOWN * 0.25)
        for lbl in axes.coordinate_labels:
            lbl.set_color(INK)
        g = lambda x: np.exp(2 * x) - 2 * np.exp(x) + 3 * x
        curve = axes.plot(g, x_range=[-2.2, 1.05], color=RED_INK, stroke_width=5)
        c_lab = MathTex(r"y = e^{2x} - 2e^{x} + 3x", font_size=32, color=RED_INK)
        c_lab.move_to(axes.c2p(-1.35, 4.6))
        line = axes.plot(lambda x: 3 * x - 1, x_range=[-1.7, 1.45], color=INK, stroke_width=4)
        l_lab = MathTex(r"y = 3x - 1", font_size=32).move_to(axes.c2p(0.75, -3.6))
        l_note = Tex(r"(slope $=3$)", font_size=28).next_to(l_lab, DOWN, buff=0.1)
        P = Dot(axes.c2p(0, -1), color=BLUE_INK, radius=0.09)
        p_lab = MathTex("(0,-1)", font_size=34, color=BLUE_INK).next_to(P, RIGHT, buff=0.2)
        with self.voice("p2_graph"):
            self.play(Create(axes), run_time=1.5)
            self.play(Create(curve), Write(c_lab), run_time=2.2)
            self.play(Create(line), Write(l_lab), FadeIn(l_note), run_time=2.2)
            self.play(GrowFromCenter(P), Write(p_lab), run_time=1.0)
            self.play(Flash(P, color=BLUE_INK, flash_radius=0.4), run_time=1.0)
        self.wait(0.6)
        self.clear_all()

    # ============================================================ OUTRO
    def outro(self):
        head = Tex(r"\textbf{Summary}", font_size=54).to_edge(UP, buff=0.6)
        k = Tex(r"$f'(a)$ = slope of the tangent line at $x=a$", font_size=46, color=GRN)
        b1 = Tex(r"$\bullet$ Point known $\;\rightarrow\;$ differentiate, put $x=a$ $\;\rightarrow\;$ slope $m$",
                 font_size=40)
        b2 = Tex(r"$\bullet$ Slope known $\;\rightarrow\;$ solve $y'(x) = m$ $\;\rightarrow\;$ the point",
                 font_size=40)
        body = VGroup(k, b1, b2).arrange(DOWN, buff=0.6, aligned_edge=LEFT).next_to(head, DOWN, buff=0.8)
        kbox = SurroundingRectangle(k, color=RED_INK, buff=0.2, corner_radius=0.08)
        with self.voice("outro", pad=1.0):
            self.play(Write(head), run_time=1.0)
            self.play(Write(k), Create(kbox), run_time=2.5)
            self.wait(1.5)
            self.play(FadeIn(b1, shift=RIGHT * 0.3), run_time=1.0)
            self.wait(3.0)
            self.play(FadeIn(b2, shift=RIGHT * 0.3), run_time=1.0)
        self.clear_all(run_time=1.0)

    # ============================================================ END CARD
    def credits(self):
        name = Tex(r"\textbf{Abdelrahman Gamal Ali}", font_size=72, color=WHITE)
        role = Tex("Mathematics Teaching Assistant", font_size=44, color=BLUE_INK)
        line = Line(LEFT * 3.6, RIGHT * 3.6, color=GRN, stroke_width=3)
        card = VGroup(name, line, role).arrange(DOWN, buff=0.4)
        self.play(Write(name), run_time=2.0)
        self.play(GrowFromCenter(line), FadeIn(role, shift=UP * 0.2), run_time=1.2)
        self.wait(4.0)
        self.play(FadeOut(card), run_time=1.0)
