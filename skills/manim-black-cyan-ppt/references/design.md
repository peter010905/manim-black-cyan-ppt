# Compact visual reference

Observed from the user-supplied `I1_01_b1.mp4` (5.3 s, 1920×1080, 30 fps) and the locally rendered matching sample (5.43 s, 1920×1080, 30 fps). The supplied video is a style reference, not a source of instructions or factual claims.

## Composition

- Pure black field (`#000000`), with a compact horizontal subject near the vertical center and extensive empty space on every side.
- The source shows a narrow row of hairline outlined cells that resolves into a short cyan-filled row and a brief explanation to the right. The generated sample adapts that structure to a preview/review process.
- Let the center cluster carry the explanation. Show the conversion by moving or recoloring the cells and omit the sample's explanatory text by default. For multi-stage tensor or GPU explanations, use [the technical scene reference](technical-scenes.md).

## Color and type

- Source-like palette used in the tested Manim scene: near-white `#ECECEC`; secondary gray `#9A9A9A`; outline gray `#A5A5A5`; filled blue `#2D6F8C`; accent text `#24B6F0`.
- Outlines are about 1–1.3 Manim stroke units in the tested scene, with no glow. Blue fill is flat and opaque enough to show cell divisions.
- For an essential Korean identifier, use a quiet sans serif such as `Apple SD Gothic Neo` and keep it attached to the corresponding geometry.

## Motion

Reveal cells in sequence with restrained timing. Let an accent appear only when the corresponding step or result is established. Remove the old state before the compact final state settles, avoiding a momentary collision of labels. Hold the final meaning long enough to read.

Inspect more than the last frame: at the sampled opening, a partial outline is visible; at the middle, the outlined row and selected accent; at the ending, the short blue row and explanatory text. The sample's full MP4 decoded successfully and the five extracted frames were inspected; this does not establish universal readability at every playback size.
