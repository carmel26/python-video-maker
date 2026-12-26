from manim import *


class VideoMaker(Scene):
    def construct(self):
        c = Circle(color=GREEN, fill_opacity=0.5)
        self.play(Create(c))
        self.wait(1)

        s = Square(color=BLUE, fill_opacity=0.5)
        self.play(ReplacementTransform(c, s))
        self.wait(0.5)

        self.play(Rotate(s, PI))
        self.wait(1)

        t = Text("Nkeshimana Carmel")
        self.play(ReplacementTransform(s, t))
        self.play(Rotate(t, PI*2))
        self.wait(1)

        t1 = Text("Python Programming")
        self.play(ReplacementTransform(t, t1))
        self.wait(1)


