"""YouTube thumbnail (1280x720) for the trig functions lesson.

    manim -s -r 1280,720 --format png thumbnail.py Thumbnail
"""
import numpy as np
from manim import *

config.background_color = "#000000"
BLUE_3B = "#58C4DD"
GREEN_3B = "#83C167"
RED_3B = "#FC6255"
GOLD_3B = "#F0AC5F"
YELLOW_3B = "#FFFF00"


class Thumbnail(Scene):
    def construct(self):
        ax = Axes(x_range=[-2.2 * PI, 2.2 * PI, PI / 2], y_range=[-2.2, 2.2, 1], x_length=14.5, y_length=4.4,
                  axis_config={"color": GREY_D, "stroke_width": 3, "include_ticks": False, "include_tip": False})
        ax.shift(DOWN * 1.35)
        w = np.arctan(2.1)
        tan = VGroup(*[ax.plot(np.tan, x_range=[c - w, c + w, 0.01], color=RED_3B, stroke_width=7)
                       for c in (-2 * PI, -PI, 0, PI, 2 * PI)]).set_stroke(opacity=0.85)
        sin = ax.plot(lambda x: 1.6 * np.sin(x), x_range=[-2.2 * PI, 2.2 * PI], color=GOLD_3B, stroke_width=9)
        cos = ax.plot(lambda x: 1.6 * np.cos(x), x_range=[-2.2 * PI, 2.2 * PI], color=BLUE_3B, stroke_width=9)
        self.add(ax, tan, cos, sin)

        title = Tex(r"\textbf{Trig Functions}", font_size=120)
        title.to_edge(UP, buff=0.45)
        sub = MathTex(r"\sin x", r"\ \cdot\ ", r"\cos x", r"\ \cdot\ ", r"\tan x", font_size=78)
        sub[0].set_color(GOLD_3B); sub[2].set_color(BLUE_3B); sub[4].set_color(RED_3B)
        sub.next_to(title, DOWN, buff=0.3)
        tag = Tex(r"Graphs $\cdot$ Domain $\cdot$ Range $\cdot$ Period $\cdot$ Sketching", font_size=42, color=GREEN_3B)
        tag.next_to(sub, DOWN, buff=0.25)
        for m in (title, sub, tag):
            m.add_to_back(BackgroundRectangle(m, fill_opacity=0.75, buff=0.12))
        self.add(title, sub, tag)

        name = Tex(r"\textbf{Abdelrahman Gamal}", font_size=40).to_corner(DR, buff=0.35)
        bar = Line(LEFT, RIGHT, color=GREEN_3B, stroke_width=4).match_width(name).next_to(name, UP, buff=0.1)
        self.add(BackgroundRectangle(VGroup(name, bar), fill_opacity=0.8, buff=0.12), bar, name)
