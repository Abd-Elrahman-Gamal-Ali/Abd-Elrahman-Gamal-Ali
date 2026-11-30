"""The same 45-second excerpt (sin x, trig functions lesson) in three different visual styles.

    python make_backgrounds.py
    manim -qh --fps 30 samples.py ChalkboardStyle NotebookStyle ModernStyle

All three use the same narration (audio/voice_sine.wav = lesson seconds 7.4-51.9) and timing;
`self.at(t)` takes times on the ORIGINAL lesson timeline.
"""
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).parent
VOICE = HERE / "audio" / "voice_sine.wav"
OFFSET = 7.4
END = 51.9

PI_LABELS = {
    -2 * PI: r"-2\pi", -1.5 * PI: r"-\tfrac{3\pi}{2}", -PI: r"-\pi", -0.5 * PI: r"-\tfrac{\pi}{2}",
    0.5 * PI: r"\tfrac{\pi}{2}", PI: r"\pi", 1.5 * PI: r"\tfrac{3\pi}{2}", 2 * PI: r"2\pi",
    2.5 * PI: r"\tfrac{5\pi}{2}", 3 * PI: r"3\pi",
}


def wobble(mob, amp=0.025, seed=0):
    """Give a VMobject a slight hand-drawn wobble (smooth, position-based noise)."""
    r = np.random.default_rng(seed)
    ph = r.uniform(0, TAU, 4)
    for sm in mob.family_members_with_points():
        if len(sm.points) < 40:
            sm.insert_n_curves(30)
        sm.apply_function(lambda p: p + amp * np.array([
            np.sin(1.7 * p[1] + 2.3 * p[0] + ph[0]) + 0.5 * np.sin(4.1 * p[0] + ph[1]),
            np.sin(1.9 * p[0] + 1.1 * p[1] + ph[2]) + 0.5 * np.sin(3.7 * p[1] + ph[3]), 0]))
    return mob


class SineStyleBase(Scene):
    # ---- style hooks (overridden by subclasses)
    BG = None
    INK = WHITE
    AXIS = GREY_B
    LABEL = GREY_A
    MAIN = YELLOW
    REPEAT = BLUE
    ACCENT = GREEN
    NOTE = GREY_A
    TEXT_FONT = None          # None -> LaTeX Tex
    HANDDRAWN = False
    CHALK = False

    def at(self, t):
        dt = (t - OFFSET) - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def text(self, s, size=36, color=None, weight=NORMAL):
        color = color or self.INK
        if self.TEXT_FONT:
            return Text(s, font=self.TEXT_FONT, font_size=size, color=color, weight=weight)
        return Tex(s, font_size=size + 4, color=color)

    def finish(self, mob, seed=0):
        """Apply the style's drawing look to a mobject."""
        if self.HANDDRAWN:
            wobble(mob, seed=seed)
        if self.CHALK:
            mob.set_stroke(opacity=0.9)
        return mob

    def chalk_glow(self, mob):
        if not self.CHALK:
            return VGroup()
        g = mob.copy().set_stroke(width=mob.get_stroke_width() + 5, opacity=0.12)
        return g

    def setup_bg(self):
        if self.BG:
            bg = ImageMobject(str(HERE / "assets" / self.BG)).scale_to_fit_height(config.frame_height)
            self.add(bg)

    def axes(self):
        ax = Axes(x_range=[-2.25 * PI, 3.25 * PI, PI / 2], y_range=[-1.5, 1.5, 1], x_length=12.6, y_length=3.0,
                  axis_config={"color": self.AXIS, "stroke_width": 3, "include_ticks": False,
                               "tip_width": 0.18, "tip_height": 0.18})
        marks = VGroup()
        for x, tex in PI_LABELS.items():
            p = ax.c2p(x, 0)
            marks.add(Line(p + UP * 0.07, p + DOWN * 0.07, color=self.AXIS, stroke_width=2))
            marks.add(MathTex(tex, font_size=26, color=self.LABEL).next_to(p, DOWN, buff=0.12))
        for y in (1, -1):
            p = ax.c2p(0, y)
            marks.add(Line(p + LEFT * 0.07, p + RIGHT * 0.07, color=self.AXIS, stroke_width=2))
            marks.add(MathTex(str(y), font_size=26, color=self.LABEL).next_to(p, LEFT, buff=0.12))
        grp = VGroup(ax, marks).move_to(UP * 0.55)
        self.finish(ax, seed=1)
        return ax, marks

    def title(self):
        num = self.text("1)", size=46, weight=BOLD)
        eq = MathTex(r"f(x) = \sin(x)", font_size=50, color=self.INK)
        eq[0][-6:].set_color(self.MAIN)
        return VGroup(num, eq).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)

    def data_header(self):
        return self.text("Data:", size=40, color=self.ACCENT, weight=BOLD).to_edge(LEFT, buff=0.7).set_y(-2.1)

    def place_note(self, per, head):
        per.next_to(head, RIGHT, buff=0.6).align_to(head, DOWN)

    def extra_intro(self):
        """Optional decoration shown at the start (e.g. a card)."""
        return None

    # ---- the shared timeline
    def construct(self):
        self.setup_bg()
        self.add_sound(str(VOICE))

        head = self.title()
        self.at(7.8)
        self.play(Write(head), run_time=1.2)
        per = self.text("periodic function: repeats at regular intervals", size=30, color=self.NOTE)
        self.place_note(per, head)
        self.at(10.5)
        self.play(FadeIn(per, shift=UP * 0.15), run_time=0.8)

        ax, marks = self.axes()
        self.at(15.5)
        self.play(Create(ax), FadeIn(marks), run_time=1.8)

        main = self.finish(ax.plot(np.sin, x_range=[0, 2 * PI], color=self.MAIN, stroke_width=5), seed=2)
        glow = self.chalk_glow(main)
        self.at(20.6)
        two_pi = [m for m in marks if isinstance(m, MathTex) and m.get_tex_string() == r"2\pi"]
        self.play(Indicate(VGroup(*two_pi), color=self.MAIN), run_time=1.2)
        self.at(25.0)
        self.play(Create(main), Create(glow), run_time=6.0, rate_func=linear)
        div = DashedLine(ax.c2p(2 * PI, -1.5), ax.c2p(2 * PI, 1.5), color=self.ACCENT, dash_length=0.07)
        orig = self.text("original period", size=30, color=self.MAIN).next_to(ax.c2p(PI, 1.05), UP, buff=0.1)
        self.play(Create(div), FadeIn(orig), run_time=1.0)

        right = self.finish(ax.plot(np.sin, x_range=[2 * PI, 3.2 * PI], color=self.REPEAT, stroke_width=4), seed=3)
        left = self.finish(ax.plot(np.sin, x_range=[-2.2 * PI, 0], color=self.REPEAT, stroke_width=4), seed=4)
        self.at(38.0)
        self.play(Create(right), Create(self.chalk_glow(right)), run_time=2.0)
        self.play(Create(left.reverse_points()), run_time=2.5)
        arrows = VGroup(MathTex(r"\cdots", font_size=60, color=self.REPEAT).next_to(ax, LEFT, buff=0.05),
                        MathTex(r"\cdots", font_size=60, color=self.REPEAT).next_to(ax, RIGHT, buff=0.05))
        self.play(FadeIn(arrows), run_time=0.6)

        self.at(46.0)
        self.play(FadeOut(per), FadeOut(orig), run_time=0.6)
        dh = self.data_header()
        self.play(Write(dh), run_time=1.0)
        items = VGroup(*[self.text(s, size=32, color=self.ACCENT) for s in
                         ("1. Domain", "2. Range", "3. Period", "4. Zeros")]).arrange(RIGHT, buff=0.9)
        if getattr(self, "card", None) is not None:
            items.arrange(RIGHT, buff=0.6).move_to(self.card).align_to(self.card, RIGHT).shift(LEFT * 0.5)
        else:
            items.next_to(dh, RIGHT, buff=0.8)
        self.at(49.0)
        self.play(LaggedStart(*[FadeIn(i, shift=UP * 0.15) for i in items], lag_ratio=0.3), run_time=1.6)
        self.at(END)


# ===================================================================== styles
class ChalkboardStyle(SineStyleBase):
    BG = "chalkboard.png"
    INK = "#F2F1EA"
    AXIS = "#E8E6DC"
    LABEL = "#DAD8CC"
    MAIN = "#F7E28B"       # chalk yellow
    REPEAT = "#A9D6EE"     # chalk blue
    ACCENT = "#F4A9BC"     # chalk pink
    NOTE = "#CFCDC2"
    TEXT_FONT = "Kalam"
    HANDDRAWN = True
    CHALK = True


class NotebookStyle(SineStyleBase):
    BG = "notebook.png"
    INK = "#1F2937"
    AXIS = "#1E6B3A"       # green ink axes (like the handwritten notes)
    LABEL = "#1E6B3A"
    MAIN = "#B5651D"       # brown ink curve (as in the notes)
    REPEAT = "#9CA3AF"     # grey pencil for the repeats
    ACCENT = "#C62828"     # red pen
    NOTE = "#1565C0"       # blue pen
    TEXT_FONT = "Caveat"
    HANDDRAWN = True

    def text(self, s, size=36, color=None, weight=NORMAL):
        return super().text(s, size=int(size * 1.25), color=color, weight=weight)


class ModernStyle(SineStyleBase):
    BG = "modern.png"
    INK = "#F8FAFC"
    AXIS = "#94A3B8"
    LABEL = "#CBD5E1"
    MAIN = "#F59E0B"       # amber
    REPEAT = "#818CF8"     # indigo
    ACCENT = "#2DD4BF"     # teal
    NOTE = "#CBD5E1"
    TEXT_FONT = "Inter"

    def title(self):
        chip = RoundedRectangle(corner_radius=0.18, width=1.0, height=0.62, stroke_width=0,
                                fill_color="#6366F1", fill_opacity=1)
        num = Text("01", font="Inter", weight=BOLD, font_size=30, color=WHITE).move_to(chip)
        name = Text("Sine function", font="Inter", weight=SEMIBOLD, font_size=36, color=self.INK)
        eq = MathTex(r"f(x) = \sin(x)", font_size=44, color=self.INK)
        eq[0][-6:].set_color(self.MAIN)
        return VGroup(VGroup(chip, num), name, eq).arrange(RIGHT, buff=0.35).to_corner(UL, buff=0.45)

    def place_note(self, per, head):
        per.next_to(head, DOWN, buff=0.25).align_to(head, LEFT)

    def data_header(self):
        card = RoundedRectangle(corner_radius=0.2, width=13.0, height=1.05, stroke_color="#334155",
                                stroke_width=2, fill_color="#1E293B", fill_opacity=0.85)
        card.to_edge(DOWN, buff=0.55)
        lab = Text("KEY FACTS", font="Inter", weight=BOLD, font_size=26, color=self.ACCENT)
        lab.move_to(card).align_to(card, LEFT).shift(RIGHT * 0.4)
        self.card = card
        return VGroup(card, lab)
