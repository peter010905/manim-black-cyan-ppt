"""GPU kernel-flow example, based on the supplied MR-GPTQ presentation.

Illustrative activation bars are schematic, not measured data.
Preview: manim render -ql --format mp4 gpu_kernel_flow.py GPUKernelFlow
Final:   manim render -qh --fps 30 --format mp4 gpu_kernel_flow.py GPUKernelFlow
"""

from manim import (
    Arrow, Create, DOWN, FadeIn, GrowArrow, LEFT, Line, Rectangle,
    RoundedRectangle, Scene, Text, UP, VGroup, WHITE,
)


FONT = "Apple SD Gothic Neo"
BG = "#000000"
WHITE_TEXT = "#F0F0F0"
MUTED = "#6F7378"
SECONDARY = "#A7A7A7"
EDGE = "#9EA3A8"
CYAN = "#30B7EF"
CYAN_DARK = "#1D6E91"
GOLD = "#D5AD39"
GREEN = "#89C99A"


def label(value, *, size=26, color=WHITE_TEXT):
    return Text(value, font=FONT, font_size=size, color=color)


class GPUKernelFlow(Scene):
    def construct(self):
        self.camera.background_color = BG

        title = label("GPU에서 FP4 행렬 곱까지", size=43).move_to(UP * 3.36)
        names = ["기반  GPTQ 보정", "첫째  MSE 격자", "둘째  정적 활성값 재정렬", "셋째  블록 회전 · 커널 융합"]
        tabs = VGroup()
        for name in names:
            box = RoundedRectangle(width=3.18, height=0.5, corner_radius=0.08,
                                   stroke_color="#3D4145", stroke_width=1.2,
                                   fill_opacity=0)
            txt = label(name, size=21, color="#62666B").move_to(box)
            tabs.add(VGroup(box, txt))
        tabs.arrange(buff=0.22).move_to(UP * 2.43)
        tabs[-1][0].set_stroke(WHITE_TEXT, width=2.4)
        tabs[-1][1].set_color(WHITE_TEXT)

        # Schematic input activity. Position is stable while the path is built.
        input_frame = RoundedRectangle(width=2.2, height=1.1, corner_radius=0.05,
                                       stroke_color=EDGE, stroke_width=1.2,
                                       fill_opacity=0).move_to(LEFT * 5.72 + DOWN * 0.12)
        baseline = Line(input_frame.get_left() + UP * 0.02,
                        input_frame.get_right() + UP * 0.02,
                        stroke_color="#44484B", stroke_width=1)
        heights = [0.12, -0.28, 0.37, 0.17, -0.12, 0.23, 0.43, -0.30,
                   0.14, 0.32, -0.08, 0.18]
        bars = VGroup()
        start_x = -6.67
        for i, value in enumerate(heights):
            bar = Rectangle(width=0.09, height=abs(value),
                            fill_color=CYAN, fill_opacity=0.86,
                            stroke_width=0)
            bar.move_to([start_x + i * 0.17, -0.10 + value / 2, 0])
            bars.add(bar)
        input_title = label("활성값 X", size=27, color=CYAN).next_to(input_frame, DOWN, buff=0.17)
        input_note = label("개념도", size=19, color=MUTED).next_to(input_title, DOWN, buff=0.10)

        fused = RoundedRectangle(width=4.28, height=1.66, corner_radius=0.17,
                                 stroke_color=WHITE_TEXT, stroke_width=2.1,
                                 fill_opacity=0).move_to(LEFT * 1.47 + DOWN * 0.12)
        fused_title = label("융합 커널", size=30).next_to(fused, UP, buff=0.18)
        step_names = ["블록\n회전", "스케일\n계산", "FP4\n양자화"]
        steps = VGroup()
        for i, name in enumerate(step_names):
            color = GOLD if i == 0 else EDGE
            fill = "#1B1608" if i == 0 else "#151719"
            box = Rectangle(width=1.22, height=1.08, stroke_color=color,
                            stroke_width=1.2, fill_color=fill, fill_opacity=0.95)
            txt = label(name, size=24, color=GOLD if i == 0 else WHITE_TEXT).move_to(box)
            steps.add(VGroup(box, txt))
        steps.arrange(buff=0.11).move_to(fused)

        layout = RoundedRectangle(width=1.75, height=1.02, corner_radius=0.12,
                                  stroke_color=EDGE, stroke_width=1.4,
                                  fill_opacity=0).move_to([2.45, -0.12, 0])
        layout_text = VGroup(label("스케일 배치", size=23),
                             label("변경 · Triton", size=20, color=MUTED))
        layout_text.arrange(DOWN, buff=0.04).move_to(layout)
        matmul = Rectangle(width=2.05, height=1.43, stroke_color=EDGE,
                           stroke_width=1.7, fill_color="#151719",
                           fill_opacity=0.95).move_to([5.54, -0.12, 0])
        matmul_text = VGroup(label("FP4 행렬 곱", size=25),
                             label("CUTLASS ·\nFlashInfer", size=19, color=SECONDARY))
        matmul_text.arrange(DOWN, buff=0.12).move_to(matmul)

        weights = RoundedRectangle(width=2.60, height=0.75, corner_radius=0.10,
                                   stroke_color=GREEN, stroke_width=1.5,
                                   fill_opacity=0).move_to([5.54, -2.45, 0])
        weights_text = label("사전 양자화 가중치", size=22, color=GREEN).move_to(weights)
        weights_note = label("사전 처리 · FP4 저장", size=20, color=SECONDARY).next_to(weights, DOWN, buff=0.11)

        a1 = Arrow(input_frame.get_right(), fused.get_left(), buff=0.10,
                   color=CYAN, stroke_width=4, max_tip_length_to_length_ratio=0.24)
        a2 = Arrow(fused.get_right(), layout.get_left(), buff=0.10,
                   color=WHITE_TEXT, stroke_width=3.4, max_tip_length_to_length_ratio=0.25)
        a3 = Arrow(layout.get_right(), matmul.get_left(), buff=0.10,
                   color=WHITE_TEXT, stroke_width=3.4, max_tip_length_to_length_ratio=0.25)
        a4 = Arrow(weights.get_top(), matmul.get_bottom(), buff=0.10,
                   color=GREEN, stroke_width=3.4, max_tip_length_to_length_ratio=0.24)

        self.play(FadeIn(title), FadeIn(tabs), run_time=0.65)
        self.play(Create(input_frame), Create(baseline), FadeIn(bars),
                  FadeIn(input_title), FadeIn(input_note), run_time=0.75)
        self.wait(0.25)
        self.play(GrowArrow(a1), Create(fused), FadeIn(fused_title), run_time=0.65)
        for step in steps:
            self.play(FadeIn(step), run_time=0.45)
        self.wait(0.20)
        self.play(GrowArrow(a2), Create(layout), FadeIn(layout_text), run_time=0.60)
        self.play(GrowArrow(a3), FadeIn(matmul), FadeIn(matmul_text), run_time=0.60)
        self.play(Create(weights), FadeIn(weights_text), FadeIn(weights_note),
                  GrowArrow(a4), run_time=0.75)
        self.wait(1.0)
