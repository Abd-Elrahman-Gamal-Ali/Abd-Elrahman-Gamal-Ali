"""Geometric meaning of the derivative & when f is NOT differentiable at a point.

3Blue1Brown-style (black background), synced to the teacher's own recorded voice
(audio/voice.wav, cleaned from the original screen recording).

Render:
    manim -qh --fps 30 scene.py ContinuityDifferentiability

Every `self.at(t)` waits until absolute second `t` of the voice track, so the
animation stays in sync with the narration.
"""
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
VOICE = HERE / "audio" / "voice.wav"
VOICE_END = 343.2

config.background_color = "#000000"
BLUE_3B = "#58C4DD"
GREEN_3B = "#83C167"
RED_3B = "#FC6255"
YELLOW_3B = "#FFFF00"
GOLD_3B = "#F0AC5F"
GREY_3B = "#888888"
TEAL_3B = "#5CD0B3"

AX = {"color": GREY_B, "stroke_width": 3, "include_ticks": False,
      "tip_width": 0.18, "tip_height": 0.18}


class ContinuityDifferentiability(Scene):
    # ------------------------------------------------------------ timing
    def at(self, t):
        """Wait until second t of the voice track."""
        dt = t - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def construct(self):
        self.add_sound(str(VOICE))
        self.part_meaning()       # 0    – 66.5
        self.cases_intro()        # 66.5 – 86
        self.case_discontinuity() # 86   – 140
        self.case_sharp()         # 140  – 239
        self.case_vertical()      # 239  – 343
        self.at(VOICE_END)
        self.credits()

    # ============================================================ PART 1
    def part_meaning(self):
        title = Tex(r"\textbf{Geometric meaning of the derivative}", font_size=56)
        self.play(Write(title), run_time=2.5)
        self.at(7)
        self.play(title.animate.scale(0.7).to_corner(UL, buff=0.4), run_time=1.2)

        axes = Axes(x_range=[-1, 6.2, 1], y_range=[-1, 5.4, 1], x_length=6.6, y_length=5.2,
                    axis_config=AX).to_edge(RIGHT, buff=0.9).shift(DOWN * 0.45)
        f = lambda x: 1 + 0.55 * x + 0.45 * np.sin(1.3 * x)
        df = lambda x: 0.55 + 0.585 * np.cos(1.3 * x)
        curve = axes.plot(f, x_range=[-0.75, 6.0], color=BLUE_3B, stroke_width=5)
        f_lab = MathTex("f(x)", color=BLUE_3B, font_size=40).next_to(curve.get_end(), RIGHT, buff=0.12)
        self.at(12)
        self.play(Create(axes), run_time=1.3)
        self.play(Create(curve), Write(f_lab), run_time=2.5)

        a = 4.6
        P = axes.c2p(a, f(a))
        tick = Line(UP * 0.1, DOWN * 0.1, color=WHITE).move_to(axes.c2p(a, 0))
        a_lab = MathTex("a", font_size=42, color=YELLOW_3B).next_to(tick, DOWN, buff=0.15)
        self.at(19.5)
        self.play(Create(tick), Write(a_lab), run_time=1.0)

        dashed = DashedLine(axes.c2p(a, 0), P, color=YELLOW_3B, stroke_width=3, dash_length=0.08)
        dot = Dot(P, color=YELLOW_3B, radius=0.08)
        self.at(24.6)
        self.play(Create(dashed), run_time=1.6)
        self.play(GrowFromCenter(dot), run_time=0.6)

        span = 1.15
        tangent = Line(axes.c2p(a - span, f(a) - df(a) * span), axes.c2p(a + span, f(a) + df(a) * span),
                       color=WHITE, stroke_width=5)
        self.at(27.5)
        self.play(Create(tangent), run_time=2.0)
        t_lab = Tex("tangent line", font_size=34).next_to(tangent.get_start(), LEFT, buff=0.15)
        self.play(FadeIn(t_lab, shift=UP * 0.2), run_time=0.8)

        eq = MathTex("y", "=", "m", "x", "+", "c", font_size=46).move_to(axes.c2p(2.9, 5.0))
        eq_arrow = Arrow(tangent.get_end() + LEFT * 0.1, eq.get_right() + RIGHT * 0.05, buff=0.1,
                         color=WHITE, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        self.at(33.5)
        self.play(Write(eq), GrowArrow(eq_arrow), FadeOut(t_lab), run_time=1.8)
        eq_box = SurroundingRectangle(eq, color=YELLOW_3B, buff=0.12)
        self.at(37)
        self.play(Create(eq_box), run_time=0.8)

        fa = MathTex("f'(a)", font_size=42, color=YELLOW_3B)
        up_arrow = Arrow(ORIGIN, UP * 0.55, buff=0, color=WHITE, stroke_width=4,
                         max_tip_length_to_length_ratio=0.3).next_to(eq[2], DOWN, buff=0.05)
        fa.next_to(up_arrow, DOWN, buff=0.05)
        self.at(41)
        self.play(Indicate(eq[2], color=YELLOW_3B, scale_factor=1.6), FadeOut(eq_box), run_time=1.0)
        self.play(GrowArrow(up_arrow), Write(fa), run_time=1.4)

        statement = Tex(r"$f'(a)$ = slope of the\\tangent line at $x=a$", font_size=48)
        statement.to_edge(LEFT, buff=0.5).shift(UP * 0.7)
        statement[0][0:5].set_color(YELLOW_3B)
        curved = CurvedArrow(statement.get_right() + RIGHT * 0.15 + DOWN * 0.1,
                             tangent.point_from_proportion(0.3) + DOWN * 0.08,
                             angle=PI / 4, color=WHITE, stroke_width=4, tip_length=0.2)
        self.at(47)
        self.play(Write(statement), run_time=3.5)
        self.play(Create(curved), run_time=1.0)

        self.at(54)
        self.play(Circumscribe(a_lab, shape=Circle, color=RED_3B), run_time=1.5)
        self.at(58)
        self.play(Circumscribe(statement[0][0:5], color=RED_3B), run_time=1.5)
        self.at(62.5)
        self.play(Circumscribe(fa, shape=Circle, color=RED_3B),
                  Flash(dot, color=RED_3B, flash_radius=0.35), run_time=1.6)
        box = SurroundingRectangle(statement, color=YELLOW_3B, buff=0.22, corner_radius=0.1)
        self.play(Create(box), run_time=1.0)
        self.at(66.4)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    # ============================================================ CASES INTRO
    def cases_intro(self):
        q = Tex(r"When is $f$ \textbf{not} differentiable at $x=a$\,?", font_size=54)
        sub = Tex(r"$\Longleftrightarrow$ we cannot draw a (unique, non-vertical) tangent at $x=a$",
                  font_size=38, color=GREY_A)
        VGroup(q, sub).arrange(DOWN, buff=0.5)
        self.at(68.5)
        self.play(Write(q), run_time=2.0)
        self.at(72.5)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=1.2)

        items = VGroup(
            Tex(r"\textbf{1.} Discontinuity", font_size=46, color=RED_3B),
            Tex(r"\textbf{2.} Sharp points", font_size=46, color=GOLD_3B),
            Tex(r"\textbf{3.} Vertical tangent", font_size=46, color=BLUE_3B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        self.at(78)
        self.play(VGroup(q, sub).animate.to_edge(UP, buff=0.6), run_time=1.0)
        items.next_to(sub, DOWN, buff=0.8)
        self.play(LaggedStart(*[FadeIn(i, shift=RIGHT * 0.3) for i in items], lag_ratio=0.5), run_time=2.5)
        self.items = items
        self.at(84)
        self.play(FadeOut(q), FadeOut(sub), items[1:].animate.set_opacity(0.25),
                  items.animate.scale(0.75).to_corner(UL, buff=0.35), run_time=1.2)

    def focus_item(self, k):
        anims = [it.animate.set_opacity(1 if i == k else 0.25) for i, it in enumerate(self.items)]
        self.play(*anims, run_time=0.8)

    # ============================================================ CASE 1
    def case_discontinuity(self):
        axes = Axes(x_range=[-1, 5, 1], y_range=[-0.5, 4.5, 1], x_length=6.4, y_length=4.8,
                    axis_config=AX).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.4)
        a = 2.8
        g1 = lambda x: 2.2 - 0.35 * (x - 1.3) ** 2
        g2 = lambda x: 3.7 + 0.3 * np.sin(1.6 * (x - a)) - 0.05 * (x - a)
        left = axes.plot(g1, x_range=[-0.6, a], color=BLUE_3B, stroke_width=5)
        right = axes.plot(g2, x_range=[a, 4.8], color=BLUE_3B, stroke_width=5)
        closed = Dot(axes.c2p(a, g1(a)), color=BLUE_3B, radius=0.08)
        opened = Circle(radius=0.08, color=BLUE_3B, stroke_width=4).move_to(axes.c2p(a, g2(a)))
        opened.set_fill(BLACK, 1)
        dashed = DashedLine(axes.c2p(a, 0), axes.c2p(a, g2(a)), color=YELLOW_3B, dash_length=0.08)
        a_lab = MathTex("a", font_size=42, color=YELLOW_3B).next_to(axes.c2p(a, 0), DOWN, buff=0.2)
        f_lab = MathTex("f(x)", color=BLUE_3B, font_size=38).next_to(right.get_end(), UP, buff=0.15)

        self.at(88)
        self.play(Create(axes), run_time=1.2)
        self.play(Create(left), FadeIn(closed), run_time=1.6)
        self.play(FadeIn(opened), Create(right), Write(f_lab), run_time=1.6)
        self.play(Create(dashed), Write(a_lab), run_time=1.0)

        gap = Ellipse(width=0.7, height=2.1, color=RED_3B, stroke_width=4).move_to(
            axes.c2p(a, (g1(a) + g2(a)) / 2))
        self.at(99)
        self.play(Create(gap), run_time=1.2)
        disc = Tex(r"$f$ is \textbf{discontinuous} at $x=a$", font_size=42).to_edge(LEFT, buff=0.6).shift(UP * 1.4)
        disc[0][3:16].set_color(RED_3B)
        self.at(103)
        self.play(Write(disc), run_time=2.0)
        lim = MathTex(r"\lim_{x\to a^-} f(x)", r"\;\neq\;", r"\lim_{x\to a^+} f(x)", font_size=44)
        lim.next_to(disc, DOWN, buff=0.6).align_to(disc, LEFT)
        lim[1].set_color(RED_3B)
        self.at(110)
        self.play(Write(lim), run_time=2.5)

        # trying to draw a tangent at the cut
        tries = VGroup(*[
            Line(axes.c2p(a - 1, y0 - s), axes.c2p(a + 1, y0 + s), color=GREY_B, stroke_width=3)
            for y0, s in ((g1(a), -0.6), (g2(a), 0.25), ((g1(a) + g2(a)) / 2, 1.2))
        ])
        qmark = MathTex("?", font_size=72, color=RED_3B).next_to(gap, RIGHT, buff=0.25)
        self.at(118)
        self.play(LaggedStart(*[Create(t) for t in tries], lag_ratio=0.35), run_time=2.0)
        self.play(Write(qmark), run_time=0.6)
        no_t = Tex(r"no tangent at $x=a$ $\Rightarrow$ no slope", font_size=38, color=GREY_A)
        no_t.next_to(lim, DOWN, buff=0.6).align_to(disc, LEFT)
        self.at(123)
        self.play(FadeIn(no_t, shift=UP * 0.2), run_time=1.0)
        self.play(FadeOut(tries), run_time=0.8)

        concl = MathTex(r"\text{Discontinuous at } a", r"\;\Longrightarrow\;",
                        r"\text{Not differentiable at } a", font_size=42)
        concl[0].set_color(RED_3B)
        concl.to_edge(DOWN, buff=0.6)
        cbox = SurroundingRectangle(concl, color=YELLOW_3B, buff=0.2, corner_radius=0.1)
        self.at(128)
        self.play(Write(concl), run_time=3.0)
        self.play(Create(cbox), run_time=1.0)
        self.at(140)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.items], run_time=0.8)
        self.focus_item(1)

    # ============================================================ CASE 2
    def case_sharp(self):
        axes = Axes(x_range=[-1, 5.5, 1], y_range=[-0.5, 4, 1], x_length=6.4, y_length=3.9,
                    axis_config=AX).to_edge(RIGHT, buff=0.6).shift(UP * 0.1)
        a = 2.6
        h = lambda x: 0.7 + 2.5 * np.exp(-0.8 * abs(x - a))
        curve = VGroup(axes.plot(h, x_range=[-0.7, a], color=GOLD_3B, stroke_width=5),
                       axes.plot(h, x_range=[a, 5.3], color=GOLD_3B, stroke_width=5))
        P = axes.c2p(a, h(a))
        dashed = DashedLine(axes.c2p(a, 0), P, color=YELLOW_3B, dash_length=0.08)
        a_lab = MathTex("a", font_size=42, color=YELLOW_3B).next_to(axes.c2p(a, 0), DOWN, buff=0.2)
        f_lab = MathTex("f(x)", color=GOLD_3B, font_size=38).next_to(curve[1].get_end(), UP, buff=0.15)

        self.at(148.5)
        self.play(Create(axes), run_time=1.0)
        self.play(Create(curve[0]), run_time=1.2)
        self.play(Create(curve[1]), Write(f_lab), run_time=1.2)
        self.at(153)
        self.play(Create(dashed), Write(a_lab), run_time=1.0)

        circ = Circle(radius=0.3, color=RED_3B, stroke_width=4).move_to(P)
        name = Tex("sharp point", font_size=38, color=RED_3B).next_to(circ, UP, buff=0.15)
        self.at(159)
        self.play(Create(circ), Write(name), run_time=1.5)
        cont = Tex(r"$f$ is \textbf{continuous} at $x=a$ \ \checkmark", font_size=40)
        cont.to_edge(LEFT, buff=0.6).shift(UP * 1.6)
        cont[0][3:13].set_color(GREEN_3B)
        self.at(165)
        self.play(Write(cont), run_time=2.0)
        notd = Tex(r"but \textbf{not differentiable} at $x=a$", font_size=40)
        notd.next_to(cont, DOWN, buff=0.35).align_to(cont, LEFT)
        notd[0][3:19].set_color(RED_3B)
        self.at(169.5)
        self.play(Write(notd), run_time=2.0)

        # many candidate "tangents" through the sharp point
        ang = ValueTracker(np.arctan(1.6))
        L = 1.5

        def through_P(theta, color=WHITE, w=4):
            d = np.array([np.cos(theta), np.sin(theta), 0])
            return Line(P - L * d, P + L * d, color=color, stroke_width=w)

        self.at(174.5)
        cands = VGroup(*[through_P(np.arctan(s), color=BLUE_3B, w=3) for s in (1.6, 0.0, -1.6)])
        for c in cands:
            self.play(Create(c), run_time=0.8)
            self.wait(0.6)
        rot = always_redraw(lambda: through_P(ang.get_value()))
        self.play(FadeOut(cands), FadeIn(rot), run_time=0.6)
        self.play(ang.animate.set_value(np.arctan(-1.6)), run_time=3.0, rate_func=there_and_back_with_pause)
        self.play(ang.animate.set_value(np.arctan(-1.6)), run_time=2.0)
        self.play(ang.animate.set_value(np.arctan(1.6)), run_time=2.5)
        q = Tex(r"which one is \emph{the} tangent?", font_size=36, color=GREY_A).next_to(name, UP, buff=0.15)
        self.play(FadeIn(q), run_time=0.6)
        self.at(187)
        no_t = Tex(r"no unique tangent $\Rightarrow$ no slope", font_size=38, color=GREY_A)
        no_t.next_to(notd, DOWN, buff=0.35).align_to(cont, LEFT)
        self.play(FadeIn(no_t, shift=UP * 0.2), FadeOut(rot), FadeOut(q), run_time=1.0)

        # key relation
        imp1 = MathTex(r"\text{Continuous}", r"\;\not\Longrightarrow\;", r"\text{Differentiable}", font_size=44)
        imp1[0].set_color(GREEN_3B); imp1[1].set_color(RED_3B); imp1[2].set_color(BLUE_3B)
        imp2 = MathTex(r"\text{Differentiable}", r"\;\Longrightarrow\;", r"\text{Continuous}", font_size=44)
        imp2[0].set_color(BLUE_3B); imp2[2].set_color(GREEN_3B)
        rel = VGroup(imp1, imp2).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        rel.to_edge(LEFT, buff=0.6).to_edge(DOWN, buff=0.7)
        self.at(196.5)
        self.play(Write(imp1), run_time=2.5)
        warn = Tex("(e.g.\\ sharp points)", font_size=32, color=GREY_A).next_to(imp1, RIGHT, buff=0.3)
        self.play(FadeIn(warn), run_time=0.8)
        self.at(203)
        self.play(Circumscribe(imp1, color=YELLOW_3B), run_time=1.5)

        self.at(213.5)
        self.play(Write(imp2), run_time=2.5)
        check = MathTex(r"\checkmark", font_size=54, color=GREEN_3B).next_to(imp2, RIGHT, buff=0.3)
        self.at(222.5)
        self.play(Write(check), run_time=0.8)
        self.at(228.5)
        self.play(Indicate(imp1[1], color=RED_3B, scale_factor=1.5), run_time=1.2)
        self.play(Indicate(warn, color=YELLOW_3B), Indicate(circ, color=YELLOW_3B), run_time=1.5)
        self.at(234)
        self.play(Circumscribe(imp2, color=GREEN_3B), run_time=1.5)
        self.at(239.5)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.items], run_time=0.8)
        self.focus_item(2)

    # ============================================================ CASE 3
    def case_vertical(self):
        axes = Axes(x_range=[-0.6, 4.6, 1], y_range=[-0.6, 2.6, 1], x_length=6.6, y_length=4.2,
                    axis_config=AX).to_edge(RIGHT, buff=0.6).shift(UP * 0.15)
        f = lambda x: np.sqrt(max(x, 0))
        curve = axes.plot(f, x_range=[0, 4.4, 0.002], color=BLUE_3B, stroke_width=5)
        f_lab = MathTex(r"f(x)=\sqrt{x}", color=BLUE_3B, font_size=40).next_to(curve.get_end(), DOWN, buff=0.25).shift(LEFT * 0.5)
        self.at(244)
        self.play(Create(axes), run_time=1.0)
        self.play(Create(curve), Write(f_lab), run_time=2.5)

        tr = ValueTracker(2.5)
        L = 1.3

        def tangent():
            a = tr.get_value()
            if a <= 1e-4:
                d = np.array([0, 1, 0.0])
            else:
                m = 1 / (2 * np.sqrt(a))
                d = np.array([1, m, 0.0])
            P = axes.c2p(a, f(a))
            d = (axes.c2p(*(np.array([a, f(a), 0]) + 0.01 * d)) - P)
            d = d / np.linalg.norm(d)
            return Line(P - L * d, P + L * d, color=GOLD_3B, stroke_width=5)

        tan = always_redraw(tangent)
        dot = always_redraw(lambda: Dot(axes.c2p(tr.get_value(), f(tr.get_value())), color=YELLOW_3B, radius=0.08))
        dash = always_redraw(lambda: DashedLine(axes.c2p(tr.get_value(), 0),
                                                axes.c2p(tr.get_value(), f(tr.get_value())),
                                                color=YELLOW_3B, dash_length=0.06))
        a_lab = always_redraw(lambda: MathTex("a", font_size=40, color=YELLOW_3B)
                              .next_to(axes.c2p(tr.get_value(), 0), DOWN, buff=0.2))

        self.at(253.5)
        self.play(Create(dash), FadeIn(a_lab), FadeIn(dot), run_time=1.2)
        self.at(258)
        self.play(Create(tan), run_time=1.5)

        formula = MathTex(r"f'(a)", "=", r"\frac{1}{2\sqrt{a}}", font_size=46)
        formula[0].set_color(YELLOW_3B)
        formula.to_edge(LEFT, buff=0.7).shift(UP * 1.4)
        self.at(262)
        self.play(Write(formula), run_time=2.0)
        val_lab = MathTex(r"\text{slope} \approx", font_size=42)
        val = DecimalNumber(1 / (2 * np.sqrt(2.5)), num_decimal_places=2, font_size=42, color=GOLD_3B)
        readout = VGroup(val_lab, val).arrange(RIGHT, buff=0.2).next_to(formula, DOWN, buff=0.6).align_to(formula, LEFT)
        val.add_updater(lambda d: d.set_value(1 / (2 * np.sqrt(max(tr.get_value(), 1e-6))))
                        .next_to(val_lab, RIGHT, buff=0.2))
        self.at(265.5)
        self.play(FadeIn(readout), run_time=0.8)

        arrows = VGroup(*[MathTex(r"\leftarrow", font_size=36, color=YELLOW_3B) for _ in range(3)]
                        ).arrange(RIGHT, buff=0.05).next_to(axes.c2p(1.2, 0), UP, buff=0.12)
        self.at(271.5)
        self.play(FadeIn(arrows, shift=LEFT * 0.3), run_time=0.8)
        self.play(tr.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(1.0)
        self.play(tr.animate.set_value(0.3), run_time=4.0, rate_func=smooth)
        self.at(285.5)
        yax = Line(axes.c2p(0, -0.6), axes.c2p(0, 2.5), color=RED_3B, stroke_width=7)
        hint = Tex(r"tangent at $0$ = the $y$-axis", font_size=36, color=RED_3B).next_to(
            axes.c2p(0, 2.5), RIGHT, buff=0.3)
        self.play(Create(yax), FadeIn(hint), run_time=1.5)
        self.play(FadeOut(yax), run_time=0.8)

        self.at(296)
        self.play(tr.animate.set_value(0.12), run_time=3.5, rate_func=smooth)
        self.wait(0.8)
        self.play(tr.animate.set_value(0.03), run_time=3.5, rate_func=smooth)
        self.wait(0.8)
        self.play(tr.animate.set_value(0.004), run_time=3.0, rate_func=smooth)
        self.at(309.5)
        val.clear_updaters()
        inf = MathTex(r"\to \infty", font_size=42, color=RED_3B).next_to(val_lab, RIGHT, buff=0.2)
        self.play(tr.animate.set_value(0.0), FadeOut(arrows), Transform(val, inf), run_time=2.0)
        self.at(317)
        self.play(Indicate(tan, color=RED_3B, scale_factor=1.05), run_time=1.5)

        und = MathTex(r"f'(0)", r"\text{ is undefined}", font_size=46)
        und[0].set_color(YELLOW_3B)
        und.next_to(readout, DOWN, buff=0.6).align_to(formula, LEFT)
        why = Tex(r"(slope of a vertical line is undefined)", font_size=34, color=GREY_A)
        why.next_to(und, DOWN, buff=0.25).align_to(formula, LEFT)
        self.at(320)
        self.play(Write(und), run_time=2.0)
        self.at(326.5)
        self.play(FadeIn(why, shift=UP * 0.2), run_time=1.0)

        concl = MathTex(r"\text{Vertical tangent at } a", r"\;\Longrightarrow\;",
                        r"\text{Not differentiable at } a", font_size=42)
        concl[0].set_color(BLUE_3B)
        concl.to_edge(DOWN, buff=0.5)
        cbox = SurroundingRectangle(concl, color=YELLOW_3B, buff=0.2, corner_radius=0.1)
        self.at(331)
        self.play(Write(concl), run_time=3.0)
        self.play(Create(cbox), run_time=1.0)
        self.at(338)
        self.play(*[it.animate.set_opacity(1) for it in self.items], run_time=1.0)
        self.play(Circumscribe(self.items, color=YELLOW_3B), run_time=2.0)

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
