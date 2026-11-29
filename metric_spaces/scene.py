"""Metric spaces: the distance function and its four axioms (up to 4:36 of the lecture).

3Blue1Brown-style (black background), synced to the teacher's own recorded voice
(audio/voice.wav). Every `self.at(t)` waits until second t of the voice track.

Render:
    manim -qh --fps 30 scene.py MetricSpaces
"""
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
VOICE = HERE / "audio" / "voice.wav"
VOICE_END = 276.9

config.background_color = "#000000"
BLUE_3B = "#58C4DD"
GREEN_3B = "#83C167"
RED_3B = "#FC6255"
YELLOW_3B = "#FFFF00"
GOLD_3B = "#F0AC5F"
TEAL_3B = "#5CD0B3"
PURPLE_3B = "#9A72AC"


def person(color=WHITE, height=1.0):
    """Simple stick figure whose feet are at ORIGIN."""
    s = height / 1.0
    head = Circle(radius=0.13 * s, color=color, stroke_width=4).move_to(UP * 0.87 * s)
    body = Line(UP * 0.74 * s, UP * 0.38 * s, color=color, stroke_width=4)
    arms = VGroup(Line(UP * 0.64 * s, UP * 0.46 * s + LEFT * 0.2 * s, color=color, stroke_width=4),
                  Line(UP * 0.64 * s, UP * 0.46 * s + RIGHT * 0.2 * s, color=color, stroke_width=4))
    legs = VGroup(Line(UP * 0.38 * s, LEFT * 0.16 * s, color=color, stroke_width=4),
                  Line(UP * 0.38 * s, RIGHT * 0.16 * s, color=color, stroke_width=4))
    return VGroup(head, body, arms, legs)


def blob(width=4.2, height=2.8, n_dots=40, seed=3):
    pts = [np.array([np.cos(t) * (1 + 0.12 * np.sin(2 * t) - 0.08 * np.cos(3 * t)),
                     np.sin(t) * (1 - 0.15 * np.sin(t + 0.6)), 0]) for t in np.linspace(0, TAU, 13)[:-1]]
    shape = VMobject(color=GREEN_3B, stroke_width=4)
    shape.set_points_smoothly(pts + [pts[0]])
    shape.stretch_to_fit_width(width).stretch_to_fit_height(height)
    shape.set_fill(GREEN_3B, opacity=0.06)
    rng = np.random.default_rng(seed)
    dots = VGroup()
    while len(dots) < n_dots:
        p = np.array([rng.uniform(-0.45, 0.45) * width, rng.uniform(-0.4, 0.4) * height, 0])
        if (p[0] / (0.45 * width)) ** 2 + (p[1] / (0.4 * height)) ** 2 < 0.85:
            dots.add(Dot(p, radius=0.03, color=GREY_B))
    return VGroup(shape, dots)


def dist_arrow(a, b, label, color=YELLOW_3B, buff=0.0, label_dir=UP, size=34):
    arr = DoubleArrow(a, b, buff=buff, color=color, stroke_width=4, tip_length=0.18,
                      max_tip_length_to_length_ratio=0.2)
    lab = Tex(label, font_size=size, color=color).next_to(arr, label_dir, buff=0.12)
    return VGroup(arr, lab)


class MetricSpaces(Scene):
    def at(self, t):
        dt = t - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def clear_except(self, *keep, run_time=0.8):
        out = [m for m in self.mobjects if m not in keep]
        if out:
            self.play(*[FadeOut(m) for m in out], run_time=run_time)

    def construct(self):
        self.add_sound(str(VOICE))
        self.intro()          # 0   – 46.5
        self.axiom1()         # 47  – 100
        self.axiom2()         # 100 – 141
        self.axiom3()         # 141 – 183
        self.axiom4()         # 183 – 243
        self.definition()     # 243 – 276.9
        self.at(VOICE_END + 0.5)
        self.credits()

    # ============================================================ INTRO
    def intro(self):
        title = Tex(r"\textbf{Metric Spaces}", font_size=72)
        sub = Tex("Real Analysis", font_size=40, color=GREY_A).next_to(title, DOWN, buff=0.35)
        self.at(2.0)
        self.play(Write(title), run_time=2.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.at(8.5)
        header = Tex(r"\textbf{Metric Spaces}", font_size=46)
        header.to_edge(UP, buff=0.35)
        uline = Underline(header, color=GREEN_3B, buff=0.08)
        self.play(ReplacementTransform(title, header), FadeOut(sub), Create(uline), run_time=1.2)
        self.header = VGroup(header, uline)
        self.remove(header, uline)
        self.add(self.header)

        X = blob().shift(LEFT * 3 + DOWN * 0.3)
        X_lab = MathTex("X", font_size=48, color=GREEN_3B).next_to(X, LEFT, buff=0.25)
        self.at(12)
        self.play(Create(X[0]), run_time=1.5)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in X[1]], lag_ratio=0.03), Write(X_lab), run_time=1.5)

        idea = Tex(r"a \textbf{space} $X$ \\ + \\ a \textbf{distance function} $d$", font_size=44)
        idea.move_to(RIGHT * 3.2 + UP * 0.6)
        self.at(17.5)
        self.play(Write(idea), run_time=2.5)
        pair = MathTex("(", "X", ",", "d", ")", font_size=60)
        pair[1].set_color(GREEN_3B); pair[3].set_color(YELLOW_3B)
        pair.next_to(X, UP, buff=0.25).shift(RIGHT * 1.6)
        self.at(22)
        self.play(TransformFromCopy(X_lab, pair[1]), Write(VGroup(pair[0], pair[2], pair[3], pair[4])), run_time=1.5)

        # d = Distance
        dword = Tex(r"$d$ \ for \ \textbf{d}istance", font_size=48).next_to(idea, DOWN, buff=0.7)
        dword[0][0].set_color(YELLOW_3B)
        dword[0][4].set_color(YELLOW_3B)
        self.at(27.5)
        self.play(Write(dword), run_time=2.0)
        self.play(Indicate(pair[3], color=YELLOW_3B, scale_factor=1.6), run_time=1.2)

        four = Tex(r"$d$ must satisfy \textbf{4 axioms}", font_size=42, color=BLUE_3B)
        life = Tex(r"(the same rules as distance in everyday life)", font_size=32, color=GREY_A)
        VGroup(four, life).arrange(DOWN, buff=0.2).next_to(dword, DOWN, buff=0.6)
        self.at(36.5)
        self.play(Write(four), run_time=1.8)
        self.at(41)
        self.play(FadeIn(life, shift=UP * 0.2), run_time=1.0)
        self.at(46.6)
        self.clear_except(self.header)

        # axiom list area (left column)
        self.axioms = VGroup()

    def add_axiom(self, tex, t, extra=None):
        ax = Tex(tex, font_size=38)
        if len(self.axioms) == 0:
            ax.to_corner(UL, buff=0.5).shift(DOWN * 0.95)
        else:
            ax.next_to(self.axioms[-1], DOWN, buff=0.38).align_to(self.axioms[0], LEFT)
        self.at(t)
        self.play(Write(ax), run_time=2.5)
        self.axioms.add(ax)
        return ax

    # ============================================================ AXIOM 1
    def axiom1(self):
        ground = Line(LEFT * 1.0, RIGHT * 6.5, color=GREY_D, stroke_width=2).shift(DOWN * 2.0)
        xa, ya = np.array([0.8, -2.0, 0]), np.array([5.2, -2.0, 0])
        px = person(BLUE_3B).shift(xa)
        py = person(GOLD_3B).shift(ya)
        lx = MathTex("x", font_size=44, color=BLUE_3B).next_to(px, DOWN, buff=0.15)
        ly = MathTex("y", font_size=44, color=GOLD_3B).next_to(py, DOWN, buff=0.15)
        self.at(54)
        self.play(Create(ground), FadeIn(px, shift=UP * 0.3), Write(lx), run_time=1.2)
        self.play(FadeIn(py, shift=UP * 0.3), Write(ly), run_time=1.2)
        d = dist_arrow(xa + UP * 1.3, ya + UP * 1.3, r"$d(x,y)$")
        self.play(GrowFromCenter(d[0]), Write(d[1]), run_time=1.4)
        self.ill = VGroup(ground, px, py, lx, ly, d)

        neg = Tex(r"$d(x,y) = -5\ \text{m}$ \ ?", font_size=40).move_to(RIGHT * 3 + UP * 1.6)
        cross = Cross(neg, stroke_color=RED_3B, stroke_width=6)
        pos = MathTex(r"d(x,y) \ge 0", font_size=48, color=GREEN_3B).move_to(neg)
        self.at(59.5)
        self.play(Write(neg), run_time=1.5)
        self.play(Create(cross), run_time=0.8)
        self.at(65.5)
        self.play(FadeOut(VGroup(neg, cross)), FadeIn(pos, scale=1.2), run_time=1.0)

        ax = self.add_axiom(r"$[m_1]$:\ \ $d(x,y) \ge 0 \quad \forall\, x,y \in X$", 68)
        self.at(74)
        self.play(Circumscribe(ax[0][-6:], color=YELLOW_3B), run_time=1.5)
        self.at(80)
        note = Tex("(non-negativity)", font_size=30, color=GREY_A).next_to(ax, RIGHT, buff=0.3)
        self.play(FadeIn(note), run_time=0.8)
        self.axioms[-1] = VGroup(ax, note)
        self.at(91)
        self.play(Indicate(ax, color=GREEN_3B, scale_factor=1.08), Indicate(pos), run_time=1.5)
        self.at(99.5)
        self.play(FadeOut(self.ill), FadeOut(pos), run_time=0.8)

    # ============================================================ AXIOM 2
    def axiom2(self):
        ground = Line(LEFT * 1.0, RIGHT * 6.5, color=GREY_D, stroke_width=2).shift(DOWN * 2.0)
        xa = np.array([2.8, -2.0, 0])
        px = person(BLUE_3B).shift(xa)
        lx = MathTex("x", font_size=44, color=BLUE_3B).next_to(px, DOWN, buff=0.15)
        self.at(100.5)
        self.play(Create(ground), FadeIn(px, shift=UP * 0.3), Write(lx), run_time=1.2)
        move = Tex(r"``move a distance of \ $0$ m''", font_size=38, color=YELLOW_3B).move_to(RIGHT * 3 + UP * 1.4)
        self.at(104.5)
        self.play(Write(move), run_time=1.8)
        stay = Tex(r"$\Rightarrow$ he stays at the same point", font_size=34).next_to(move, DOWN, buff=0.3)
        self.at(109.5)
        self.play(Wiggle(px), FadeIn(stay), run_time=1.5)

        # y slides onto x
        y_dot = Dot(xa + RIGHT * 2.6 + UP * 0.0, color=GOLD_3B, radius=0.1)
        ly = MathTex("y", font_size=44, color=GOLD_3B).next_to(y_dot, DOWN, buff=0.15)
        ly.add_updater(lambda m: m.next_to(y_dot, DOWN, buff=0.15).shift(RIGHT * 0.35 * (np.linalg.norm(y_dot.get_center() - xa) < 0.3)))
        d_lab = MathTex(r"d(x,y)=", font_size=40).move_to(RIGHT * 1.6 + DOWN * 0.75)
        d_val = DecimalNumber(2.6, num_decimal_places=1, font_size=40, color=YELLOW_3B).next_to(d_lab, RIGHT, buff=0.15)
        d_val.add_updater(lambda m: m.set_value(np.linalg.norm(y_dot.get_center() - xa)).next_to(d_lab, RIGHT, buff=0.15))
        self.at(113.5)
        self.play(FadeIn(y_dot), FadeIn(ly), FadeIn(d_lab), FadeIn(d_val), run_time=0.8)
        self.play(y_dot.animate.move_to(xa), run_time=2.5)
        same = MathTex(r"x = y", font_size=44, color=GREEN_3B).next_to(d_val, RIGHT, buff=0.6)
        self.play(Write(same), run_time=0.8)

        ax = self.add_axiom(r"$[m_2]$:\ \ $d(x,y) = 0 \iff x = y$", 117.5)
        self.at(125)
        self.play(Circumscribe(ax[0][5:13], color=YELLOW_3B), run_time=1.5)
        arrow_lr = ax[0][13]
        self.at(129)
        self.play(Indicate(arrow_lr, color=RED_3B, scale_factor=1.6), run_time=1.5)
        self.at(133)
        both = Tex(r"two coinciding points $\Rightarrow$ distance $= 0$", font_size=34).next_to(stay, DOWN, buff=0.3)
        self.play(FadeIn(both, shift=UP * 0.2), Flash(xa + UP * 0.0, color=YELLOW_3B), run_time=1.5)
        d_val.clear_updaters(); ly.clear_updaters()
        self.at(140.5)
        self.play(FadeOut(VGroup(ground, px, lx, move, stay, y_dot, ly, d_lab, d_val, same, both)), run_time=0.8)

    # ============================================================ AXIOM 3
    def axiom3(self):
        ground = Line(LEFT * 1.0, RIGHT * 6.5, color=GREY_D, stroke_width=2).shift(DOWN * 2.0)
        xa, ya = np.array([0.8, -2.0, 0]), np.array([5.4, -2.0, 0])
        pm = person(BLUE_3B).shift(xa)
        pf = person(GOLD_3B).shift(ya)
        lm = Tex(r"Mohamed ($x$)", font_size=34, color=BLUE_3B).next_to(pm, DOWN, buff=0.15)
        lf = Tex(r"Fahd ($y$)", font_size=34, color=GOLD_3B).next_to(pf, DOWN, buff=0.15)
        self.at(143.5)
        self.play(Create(ground), FadeIn(pm, shift=UP * 0.3), Write(lm), run_time=1.2)
        self.play(FadeIn(pf, shift=UP * 0.3), Write(lf), run_time=1.2)

        a1 = Arrow(xa + UP * 1.35, ya + UP * 1.35, buff=0.2, color=YELLOW_3B, stroke_width=4)
        t1 = Tex(r"$20$ m", font_size=36, color=YELLOW_3B).next_to(a1, UP, buff=0.1)
        self.at(152)
        self.play(GrowArrow(a1), Write(t1), run_time=1.5)
        a2 = Arrow(ya + UP * 0.95 + DOWN * 0.0, xa + UP * 0.95, buff=0.2, color=TEAL_3B, stroke_width=4).shift(DOWN * 0.35)
        t2 = Tex(r"$20$ m", font_size=36, color=TEAL_3B).next_to(a2, DOWN, buff=0.1)
        self.at(159.5)
        self.play(GrowArrow(a2), Write(t2), run_time=1.5)
        order = Tex(r"the order does not matter", font_size=36).move_to(RIGHT * 3.2 + UP * 1.4)
        self.at(163.5)
        self.play(Write(order), run_time=1.5)

        ax = self.add_axiom(r"$[m_3]$:\ \ $d(x,y) = d(y,x) \quad \forall\, x,y \in X$", 170.5)
        note = Tex("(symmetry)", font_size=30, color=GREY_A).next_to(ax, RIGHT, buff=0.3)
        self.play(FadeIn(note), run_time=0.8)
        self.axioms[-1] = VGroup(ax, note)
        self.at(176.5)
        self.play(Indicate(t1, color=YELLOW_3B), Indicate(t2, color=TEAL_3B), run_time=1.5)
        self.at(182.5)
        self.play(FadeOut(VGroup(ground, pm, pf, lm, lf, a1, t1, a2, t2, order)), run_time=0.8)

    # ============================================================ AXIOM 4
    def axiom4(self):
        X = np.array([1.0, -2.2, 0]); Y = np.array([5.6, -2.2, 0]); Z = np.array([4.4, 0.9, 0])
        dots = VGroup(*[Dot(p, color=c, radius=0.1) for p, c in ((X, BLUE_3B), (Y, GOLD_3B), (Z, PURPLE_3B))])
        labs = VGroup(MathTex("x", color=BLUE_3B).next_to(X, DL, buff=0.1),
                      MathTex("y", color=GOLD_3B).next_to(Y, DR, buff=0.1),
                      MathTex("z", color=PURPLE_3B).next_to(Z, UP, buff=0.12))
        self.at(184)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.3), Write(labs), run_time=1.6)

        direct = Line(X, Y, color=GREEN_3B, stroke_width=6)
        via = VMobject(color=GOLD_3B, stroke_width=6).set_points_as_corners([X, Z, Y])
        q = Tex(r"$x \to y$ : which way is shorter?", font_size=36).move_to(RIGHT * 3.3 + DOWN * 3.2)
        self.at(188.5)
        self.play(Write(q), run_time=1.5)
        self.at(192)
        self.play(Create(direct), run_time=1.5)
        self.at(194.5)
        self.play(Create(via), run_time=2.0)
        walker = Dot(X, color=WHITE, radius=0.08)
        self.play(FadeIn(walker), run_time=0.3)
        self.play(MoveAlongPath(walker, via), run_time=2.0)
        self.play(walker.animate.move_to(X), run_time=0.4)
        self.play(MoveAlongPath(walker, direct), run_time=1.2)
        self.play(FadeOut(walker), run_time=0.3)

        ax = self.add_axiom(r"$[m_4]$:\ \ $d(x,y) \le d(x,z) + d(z,y) \quad \forall\, x,y,z \in X$", 199)
        lhs, rhs = ax[0][5:11], ax[0][12:25]
        self.at(206)
        self.play(lhs.animate.set_color(GREEN_3B), Indicate(direct, color=GREEN_3B), run_time=1.5)
        self.at(211)
        self.play(rhs.animate.set_color(GOLD_3B), Indicate(via, color=GOLD_3B), run_time=1.5)
        name = Tex("(triangle inequality)", font_size=30, color=GREY_A).next_to(ax, DOWN, buff=0.15).align_to(ax, RIGHT)
        self.at(217)
        self.play(FadeIn(name), run_time=0.8)
        self.axioms[-1] = VGroup(ax, name)
        short = Tex(r"the shortest path between two points\\is the straight line", font_size=34,
                    color=GREEN_3B).move_to(RIGHT * 3.3 + DOWN * 3.25)
        self.at(221)
        self.play(ReplacementTransform(q, short), run_time=1.2)
        self.at(227)
        self.play(Circumscribe(ax, color=YELLOW_3B), run_time=1.6)

        # every such d is a metric
        brace = Brace(self.axioms, RIGHT, color=WHITE)
        bl = Tex(r"$d$ is a \textbf{metric}\\(distance function)", font_size=36, color=YELLOW_3B)
        self.at(233.5)
        self.play(FadeOut(VGroup(dots, labs, direct, via, short)), run_time=0.8)
        brace.next_to(self.axioms, RIGHT, buff=0.3)
        bl.next_to(brace, RIGHT, buff=0.25)
        self.play(GrowFromCenter(brace), Write(bl), run_time=1.6)
        ms = Tex(r"$(X,d)$ is a \textbf{metric space}", font_size=42).to_edge(DOWN, buff=0.7)
        ms[0][1].set_color(GREEN_3B); ms[0][3].set_color(YELLOW_3B)
        self.at(240.5)
        self.play(Write(ms), run_time=2.0)
        self.at(245.5)
        self.clear_except(self.header)

    # ============================================================ DEFINITION
    def definition(self):
        X = blob(width=4.4, height=3.0, n_dots=34, seed=7).shift(LEFT * 4.0 + DOWN * 0.6)
        X_lab = MathTex("(X,d)", font_size=46).next_to(X, UP, buff=0.15)
        X_lab[0][1].set_color(GREEN_3B); X_lab[0][3].set_color(YELLOW_3B)
        self.play(FadeIn(X), Write(X_lab), run_time=1.5)
        ne = Tex(r"$X \neq \emptyset$ \ (non-empty set)", font_size=32, color=GREY_A).next_to(X, DOWN, buff=0.2)
        self.at(249.5)
        self.play(FadeIn(ne), run_time=0.8)

        fmap = MathTex(r"d", r":", r"X \times X", r"\longrightarrow", r"\mathbb{R}", font_size=56)
        fmap[0].set_color(YELLOW_3B); fmap[2].set_color(GREEN_3B); fmap[4].set_color(BLUE_3B)
        fmap.move_to(RIGHT * 2.6 + UP * 2.45)
        self.at(253.5)
        self.play(Write(fmap), run_time=2.0)
        for k in (0, 2, 4):
            self.play(Indicate(fmap[k], scale_factor=1.3), run_time=0.6)

        px = X[0].get_center() + LEFT * 0.9 + UP * 0.4
        py = X[0].get_center() + RIGHT * 1.0 + DOWN * 0.5
        dx = Dot(px, color=BLUE_3B, radius=0.1); dy = Dot(py, color=GOLD_3B, radius=0.1)
        lx = MathTex("x", color=BLUE_3B, font_size=40).next_to(dx, UP, buff=0.1)
        ly = MathTex("y", color=GOLD_3B, font_size=40).next_to(dy, UP, buff=0.1)
        self.at(257.5)
        self.play(GrowFromCenter(dx), Write(lx), run_time=0.8)
        self.play(GrowFromCenter(dy), Write(ly), run_time=0.8)
        seg = DashedLine(px, py, color=YELLOW_3B, dash_length=0.08)
        self.play(Create(seg), run_time=0.8)

        nl = NumberLine(x_range=[-1, 6, 1], length=6.0, include_numbers=True, font_size=26,
                        color=GREY_B).move_to(RIGHT * 2.8 + DOWN * 1.7)
        R_lab = MathTex(r"\mathbb{R}", color=BLUE_3B, font_size=44).next_to(nl, RIGHT, buff=0.25)
        self.play(Create(nl), Write(R_lab), run_time=1.2)
        val = 3.4
        tgt = nl.n2p(val)
        pair = MathTex(r"(x,y)", font_size=40).move_to(RIGHT * 0.1 + UP * 0.1)
        pair[0][1].set_color(BLUE_3B); pair[0][3].set_color(GOLD_3B)
        self.play(TransformFromCopy(VGroup(lx, ly), pair), run_time=1.0)
        arr = CurvedArrow(pair.get_right() + RIGHT * 0.1, tgt + UP * 0.15, angle=-PI / 3,
                          color=YELLOW_3B, stroke_width=4, tip_length=0.2)
        hit = Dot(tgt, color=YELLOW_3B, radius=0.1)
        out = MathTex(r"d(x,y)", font_size=40, color=YELLOW_3B).next_to(hit, DOWN, buff=0.55)
        self.at(262.5)
        self.play(Create(arr), run_time=1.2)
        self.play(GrowFromCenter(hit), Write(out), run_time=1.0)
        real = Tex(r"a real number = the distance between $x$ and $y$", font_size=34).move_to(RIGHT * 2.8 + DOWN * 3.35)
        self.play(FadeIn(real, shift=UP * 0.2), run_time=1.0)

        sat = Tex(r"satisfying \ $[m_1]$, $[m_2]$, $[m_3]$, $[m_4]$", font_size=40, color=GREEN_3B)
        sat.next_to(fmap, DOWN, buff=0.4)
        self.at(266.5)
        self.play(Write(sat), run_time=2.0)
        life = Tex(r"$=$ the rules of distance in everyday life", font_size=34, color=GREY_A)
        life.next_to(sat, DOWN, buff=0.2)
        self.at(271)
        self.play(FadeIn(life, shift=UP * 0.2), run_time=1.0)
        box = SurroundingRectangle(VGroup(fmap, sat, life), color=YELLOW_3B, buff=0.2, corner_radius=0.1)
        self.at(273.5)
        self.play(Create(box), run_time=1.2)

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
