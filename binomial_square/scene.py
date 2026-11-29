"""Expanding (a+b)^2 and (a+b)^3 — 3Blue1Brown style, synced to the recorded voice.

Render:
    manim -qh --fps 30 scene.py BinomialSquare
`self.at(t)` waits until second t of audio/voice.wav.
"""
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
VOICE = HERE / "audio" / "voice.wav"
VOICE_END = 156.3

config.background_color = "#000000"
A_COL = "#58C4DD"    # a  (blue)
B_COL = "#F0AC5F"    # b  (gold)
AB_COL = "#83C167"   # ab (green)
RED_3B = "#FC6255"
YELLOW_3B = "#FFFF00"

FS = 46
X0 = -6.6            # left margin of the equation column
TEX_MAP = {"a": A_COL, "b": B_COL}


def eq(*parts, fs=FS):
    m = MathTex(*parts, font_size=fs)
    return m


def color_ab(m):
    for sm in m:
        tex = sm.get_tex_string()
        if tex in ("a", "a^2", "a^3"):
            sm.set_color(A_COL)
        elif tex in ("b", "b^2", "b^3"):
            sm.set_color(B_COL)
        elif "ab" in tex or "ba" in tex or "a^2b" in tex or "b^2a" in tex:
            sm.set_color(AB_COL)
    return m


class BinomialSquare(Scene):
    def at(self, t):
        dt = t - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def place(self, m, y):
        m.move_to([0, y, 0]).align_to([X0, 0, 0], LEFT)
        return m

    def construct(self):
        self.add_sound(str(VOICE))

        title = Tex(r"\textbf{Expanding } $(a+b)^2$", font_size=60)
        self.play(Write(title), run_time=2.0)
        self.at(5.0)
        self.play(FadeOut(title), run_time=0.6)

        # ---------------- L1: (a+b)^2 != a^2 + b^2
        L1 = color_ab(eq("(", "a", "+", "b", ")^2", r"\neq", "a^2", "+", "b^2"))
        L1[5].set_color(RED_3B)
        self.place(L1, 3.0)
        self.play(Write(L1[0:5]), run_time=2.0)
        self.play(Write(L1[5]), run_time=0.8)
        self.play(Write(L1[6:]), run_time=1.6)
        cross = Cross(L1[5:], stroke_color=RED_3B, stroke_width=5).scale(0.9)

        # quick numeric counterexample
        ce_t = Tex(r"e.g.\ \ $a=1,\ b=2$", font_size=40).move_to(RIGHT * 3.6 + UP * 1.9)
        ce1 = MathTex(r"(1+2)^2 = 9", font_size=44).next_to(ce_t, DOWN, buff=0.4)
        ce2 = MathTex(r"1^2 + 2^2 = 5", font_size=44).next_to(ce1, DOWN, buff=0.3)
        ce3 = MathTex(r"9 \neq 5", font_size=48, color=RED_3B).next_to(ce2, DOWN, buff=0.4)
        self.at(10.5)
        self.play(FadeIn(ce_t), run_time=0.8)
        self.play(Write(ce1), run_time=1.3)
        self.play(Write(ce2), run_time=1.3)
        self.play(Write(ce3), run_time=0.8)
        self.at(18.5)
        self.play(Create(cross), run_time=0.8)
        self.at(26.5)
        self.play(FadeOut(VGroup(ce_t, ce1, ce2, ce3)), FadeOut(cross), run_time=0.8)

        # ---------------- L2: (a+b)^2 = a^2 + b^2 + 2ab
        L2 = color_ab(eq("(", "a", "+", "b", ")^2", "=", "a^2", "+", "b^2", "+", "2ab"))
        self.place(L2, 1.95)
        self.at(30.0)
        self.play(Write(L2[0:6]), run_time=2.0)
        self.at(33.5)
        self.play(Write(L2[6]), run_time=1.0)
        self.play(Write(L2[7:9]), run_time=1.2)
        self.at(42.0)
        self.play(Write(L2[9]), run_time=0.5)
        self.at(43.5)
        self.play(Write(L2[10]), run_time=1.2)
        note = Tex(r"$2\times$ first $\times$ second", font_size=32, color=AB_COL).next_to(L2[10], DOWN, buff=0.15)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.8)

        # ---------------- area picture
        a, b = 2.2, 1.3
        o = np.array([2.6, -1.4, 0])          # bottom-left corner of the big square
        def rect(x, y, w, h, col, lab):
            r = Rectangle(width=w, height=h, stroke_color=WHITE, stroke_width=2,
                          fill_color=col, fill_opacity=0.45).move_to(o + np.array([x + w / 2, y + h / 2, 0]))
            t = MathTex(lab, font_size=40).move_to(r)
            return VGroup(r, t)
        sq_a = rect(0, b, a, a, A_COL, "a^2")
        sq_b = rect(a, 0, b, b, B_COL, "b^2")
        r1 = rect(0, 0, a, b, AB_COL, "ab")
        r2 = rect(a, b, b, a, AB_COL, "ab")
        side_top = BraceBetweenPoints(o + UP * (a + b), o + UP * (a + b) + RIGHT * (a + b), direction=UP)
        lt = MathTex("a", "+", "b", font_size=38).next_to(side_top, UP, buff=0.1)
        lt[0].set_color(A_COL); lt[2].set_color(B_COL)
        side_l = BraceBetweenPoints(o + UP * (a + b), o, direction=LEFT)
        ll = MathTex("a", "+", "b", font_size=38).next_to(side_l, LEFT, buff=0.1)
        ll[0].set_color(A_COL); ll[2].set_color(B_COL)
        outline = Square(side_length=a + b, color=WHITE, stroke_width=4).move_to(o + (a + b) / 2 * (UP + RIGHT))
        self.at(46.5)
        self.play(Create(outline), GrowFromCenter(side_top), Write(lt), GrowFromCenter(side_l), Write(ll), run_time=1.5)
        area = MathTex(r"\text{Area} = (a+b)^2", font_size=36).next_to(outline, DOWN, buff=0.25)
        self.play(FadeIn(area), run_time=0.6)
        self.play(FadeIn(sq_a), run_time=0.6)
        self.play(FadeIn(sq_b), run_time=0.6)
        self.play(FadeIn(r1), FadeIn(r2), run_time=0.8)
        self.wait(0.5)
        self.play(Indicate(VGroup(r1, r2), color=AB_COL), Indicate(L2[10], color=AB_COL), run_time=1.5)

        # ---------------- L3: (a+b)(a+b) = a^2 + ab + ba + b^2
        L3 = color_ab(eq("(", "a", "+", "b", ")", "(", "a", "+", "b", ")", "=",
                         "a^2", "+", "ab", "+", "ba", "+", "b^2"))
        self.place(L3, 0.65)
        self.at(57.0)
        self.play(Write(L3[0:5]), run_time=1.6)
        self.play(Write(L3[5:10]), run_time=1.6)
        self.at(62.0)
        self.play(Write(L3[10]), run_time=0.6)
        sq_word = MathTex(r"(\ \cdot\ )^2 = (\ \cdot\ )(\ \cdot\ )", font_size=34, color=GREY_A).next_to(L3[0:10], UP, buff=0.12)

        def arc(m1, m2, up=True, col=YELLOW_3B):
            s = m1.get_top() + UP * 0.05 if up else m1.get_bottom() + DOWN * 0.05
            e = m2.get_top() + UP * 0.05 if up else m2.get_bottom() + DOWN * 0.05
            return CurvedArrow(s, e, angle=-PI / 2.2 if up else PI / 2.2, color=col, stroke_width=3, tip_length=0.15)

        a1, b1, a2, b2 = L3[1], L3[3], L3[6], L3[8]
        arrows = [arc(a1, a2, True, A_COL), arc(a1, b2, True, AB_COL),
                  arc(b1, a2, False, AB_COL), arc(b1, b2, False, B_COL)]
        self.at(72.5)
        self.play(Create(arrows[0]), run_time=0.8)
        self.play(Write(L3[11]), Indicate(sq_a), run_time=1.0)
        self.at(75.8)
        self.play(Create(arrows[1]), run_time=0.8)
        self.play(Write(L3[12:14]), Indicate(r2), run_time=1.0)
        self.at(79.8)
        self.play(Create(arrows[2]), run_time=0.8)
        self.play(Write(L3[14:16]), Indicate(r1), run_time=1.0)
        self.at(82.8)
        self.play(Create(arrows[3]), run_time=0.8)
        self.play(Write(L3[16:]), Indicate(sq_b), run_time=1.0)

        # ---------------- L4: = a^2 + b^2 + 2ab
        L4 = color_ab(eq("=", "a^2", "+", "b^2", "+", "2ab"))
        L4.move_to([0, -0.55, 0])
        L4.shift(RIGHT * (L3[10].get_center()[0] - L4[0].get_center()[0]))
        self.at(87.5)
        self.play(Write(L4[0]), run_time=0.5)
        self.play(TransformFromCopy(L3[11], L4[1]), run_time=1.0)
        self.play(Write(L4[2]), TransformFromCopy(L3[17], L4[3]), run_time=1.0)
        self.at(93.5)
        self.play(Write(L4[4]), TransformFromCopy(VGroup(L3[13], L3[15]), L4[5]), run_time=1.5)
        same = MathTex(r"ab = ba", font_size=32, color=AB_COL).next_to(L4[5], DOWN, buff=0.2)
        self.play(FadeIn(same), run_time=0.6)
        box = SurroundingRectangle(L2, color=YELLOW_3B, buff=0.12, corner_radius=0.08)
        self.at(98.5)
        self.play(FadeOut(note), Create(box), run_time=1.0)

        # ---------------- (a+b)^3
        self.at(102.0)
        self.play(FadeOut(VGroup(outline, side_top, lt, side_l, ll, area, sq_a, sq_b, r1, r2, same)),
                  run_time=0.8)
        L5 = color_ab(eq("(", "a", "+", "b", ")^3", "=", "a^3", "+", "b^3", "+", "3a^2b", "+", "3b^2a"))
        self.place(L5, -1.8)
        self.at(103.8)
        self.play(Write(L5[0:6]), run_time=2.0)
        three = MathTex(r"=(a+b)(a+b)(a+b)", font_size=34, color=GREY_A).next_to(L5[0:6], DOWN, buff=0.2).align_to(L5, LEFT)
        self.at(108.0)
        self.play(FadeIn(three, shift=UP * 0.2), run_time=1.0)
        self.at(115.5)
        self.play(Write(L5[6]), run_time=0.9)
        self.play(Write(L5[7:9]), run_time=1.2)
        self.at(121.3)
        self.play(Write(L5[9:11]), run_time=2.0)
        self.at(127.5)
        self.play(Write(L5[11:]), run_time=1.8)
        box3 = SurroundingRectangle(L5, color=YELLOW_3B, buff=0.12, corner_radius=0.08)
        self.play(Create(box3), FadeOut(three), run_time=1.0)

        # ---------------- (a+b)^10 ?
        L6 = color_ab(eq("(", "a", "+", "b", ")^{10}", "=", "\\,?", fs=52))
        L6[6].set_color(RED_3B)
        self.place(L6, -3.1)
        self.at(134.8)
        self.play(Write(L6[0:5]), run_time=2.0)
        self.at(139.0)
        self.play(Write(L6[5:]), run_time=0.8)
        times = Tex(r"multiply $(a+b)$ by itself 10 times?!", font_size=36).next_to(L6, RIGHT, buff=0.6)
        self.at(141.0)
        self.play(FadeIn(times, shift=LEFT * 0.2), run_time=1.0)
        x = Cross(times, stroke_color=RED_3B, stroke_width=5)
        self.at(143.8)
        self.play(Create(x), run_time=0.6)
        nxt = Tex(r"Where do these rules come from?\\ \textit{Next video\dots}", font_size=34, color=YELLOW_3B)
        nxt.move_to(RIGHT * 4.1 + DOWN * 0.6)
        bg = BackgroundRectangle(nxt, fill_opacity=0.9, buff=0.3)
        frame = SurroundingRectangle(nxt, color=YELLOW_3B, buff=0.3, corner_radius=0.1)
        self.at(147.2)
        self.play(FadeIn(bg), Create(frame), Write(nxt), run_time=2.0)
        self.at(VOICE_END)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
