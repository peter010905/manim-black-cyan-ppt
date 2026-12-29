"""Visual Feedback Loop, styled after the user-supplied black/cyan PPT clip.

Render a preview:
  manim render -ql --format mp4 --media_dir work/reference_style_media visual_feedback_reference_style.py FeedbackReferenceStyle
Render 1080p:
  manim render -qh --fps 30 --format mp4 --media_dir work/reference_style_media visual_feedback_reference_style.py FeedbackReferenceStyle
"""

from manim import (
    DOWN, LEFT, RIGHT, UP, FadeIn, FadeOut, LaggedStart, Rectangle, Scene,
    Text, VGroup, Create, GrowFromCenter, Transform, Wait, config,
)


INK = "#ECECEC"
MUTED = "#9A9A9A"
HAIRLINE = "#A5A5A5"
BLUE_FILL = "#2D6F8C"
BLUE_TEXT = "#24B6F0"
FONT = "Apple SD Gothic Neo"


class FeedbackReferenceStyle(Scene):
    def construct(self):
        self.camera.background_color = "#000000"

        # Five restrained boxes encode the maximum number of preview attempts.
        cells = VGroup(*[
            Rectangle(width=0.37, height=0.35, stroke_color=HAIRLINE,
                      stroke_width=1.1, fill_opacity=0)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.0).move_to(LEFT * 1.75 + UP * 0.48)
        attempts_caption = Text("PREVIEW · 최대 5회", font=FONT, font_size=25,
                                color=MUTED).next_to(cells, DOWN, buff=0.23)

        self.play(LaggedStart(*[Create(cell) for cell in cells],
                              lag_ratio=0.16), run_time=1.25)
        self.play(FadeIn(attempts_caption), run_time=0.35)
        self.wait(0.35)

        # Two unsuccessful passes fade; the third pass is the accepted one.
        for cell in cells[:2]:
            fill = cell.copy().set_fill(BLUE_FILL, opacity=0.45)
            self.play(Transform(cell, fill), run_time=0.26)
            self.play(cell.animate.set_fill(BLUE_FILL, opacity=0.0),
                      run_time=0.16)
        selected = cells[2].copy().set_fill(BLUE_FILL, opacity=0.9)
        selected.set_stroke(color="#62B5D3", width=1.3)
        self.play(Transform(cells[2], selected), run_time=0.37)
        self.wait(0.22)

        # A three-block result mirrors the compact visual conversion in the reference.
        result_blocks = VGroup(*[
            Rectangle(width=0.50, height=0.35, stroke_color=HAIRLINE,
                      stroke_width=1.0, fill_color=BLUE_FILL, fill_opacity=0.93)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.0).move_to(LEFT * 2.38 + DOWN * 0.12)
        accepted_caption = Text("3회차 통과", font=FONT, font_size=27,
                                color=BLUE_TEXT).next_to(result_blocks, DOWN, buff=0.21)

        message_primary = Text("프레임 검사 완료", font=FONT, font_size=30,
                               color=INK)
        message_secondary = Text("→ 1080p 최종 렌더", font=FONT, font_size=30,
                                 color=MUTED)
        message = VGroup(message_primary, message_secondary).arrange(RIGHT, buff=0.20)
        message.next_to(result_blocks, RIGHT, buff=0.52).shift(UP * 0.04)

        self.play(FadeOut(cells), FadeOut(attempts_caption),
                  LaggedStart(*[FadeIn(block) for block in result_blocks],
                              lag_ratio=0.12), run_time=0.65)
        self.play(FadeIn(accepted_caption), FadeIn(message_primary), run_time=0.40)
        self.play(FadeIn(message_secondary), run_time=0.33)
        self.wait(0.61)
