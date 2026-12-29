---
name: manim-black-cyan-ppt
description: Create or restyle technical Manim animations in the user's black and cyan style. Explain through motion, omit narration and explanatory captions by default, and reserve PPT styling for necessary equations. Use for clean vector and matrix animations, decomposition and recombination, simulations, continuous camera moves into a subject (“확대해서 들어가는 느낌”, “안으로 파고들듯이”, “H100처럼 줌인”), continuous 3D scenes, transitions between 3D and 2D grids, compact diagrams, quantization, and GPU flows.
---

# Black and cyan technical animation

## Let motion explain the idea

- Unless the user explicitly requests them, omit narration, TTS, explanatory subtitles, title cards, stage tabs and summary slides. Keep shot numbers, timing and teaching notes in chat, outside the rendered stills and video. A request to “설명해 줘” calls for a visual explanation by default.
- Show cause and effect in the same scene. Follow the changing object with the camera, trace its path, or compare synchronized views at the same scale. Give the viewer time to see the result. Keep only essential identifiers such as axis symbols, units or parameter values next to what they identify.
- **Use PPT styling only when an equation clarifies a relationship the motion alone cannot convey.** Keep the scene moving and make room for the shortest useful expression. Highlight the active term in the color of the corresponding change as it happens. Dim the other terms. Add a brief term name only if the symbol needs it. Clear the equation and its labels when the connection is visible. If no equation is needed, stay with the scene throughout.
- **Keep vectors and matrices clean.** Use thin solid arrows, aligned entries, quiet brackets and only essential projection guides. Omit glow, particles, motion trails, rings, metallic shading and decorative wireframes by default. Let the objects themselves separate, transform and rejoin in the same view.

For fluid simulations, [four frames from the Navier–Stokes animation](references/flow-formula.png) show how an equation enters and leaves the scene. Keep the flow tracers specific to the physical simulation.

## Review still images before making any video

For new videos and revisions, the first deliverable is a still storyboard. Defer animation implementation and all video rendering, including low-quality previews and background jobs, until the user explicitly requests production of the reviewed version. This timing applies to the Manim workflow and all linked examples and references.

1. **Plan the flow.** Choose about 4–8 representative moments, adapting to the subject. Number them in order. For each, briefly describe the teaching point, planned movement, transition to the next shot and estimated duration in the user's language. If the user asks for the flow alone, stop there.
2. **Render stills directly.** Build the selected poses with reusable Manim geometry, labels and camera settings. Render individual PNGs using static scenes and `manim render -s --format png`, or reuse matching existing stills. Avoid constructing a full animation timeline or generating a movie to extract frames. Inspect the images for clipping, overlap, readability and visual continuity. Describe motion and timing as planned until they have been tested in video.
3. **Show and stop.** In the same turn, embed the numbered images or a legible storyboard in chat alongside the short flow. Invite edits by scene number and end the turn. Keep editable layouts for reuse. Do not produce, attach or queue a video during this stage.
4. **Revise with stills.** Apply feedback, regenerate only affected stills where practical, and show the updated storyboard with a short description of changes. Stop again. Requests for edits, praise, silence and a general initial request for a video do not authorize animation production.
5. **Start video production only on explicit direction.** After the user says “이대로 영상 만들어”, “ㅇㅋ 만들어”, “최종 렌더링 ㄱㄱ” or equivalent, implement the approved animation and run the production check below. If the user explicitly requests only a motion test, limit the render to that test and return to review.

## Choosing a composition

Choose the composition that fits the subject. Borrow motion, geometry and color from the older examples. Their titles, captions and slide layouts belong to the original briefs.

- **Vectors and matrices** — For linear algebra, including “벡터가 자연스럽게 분해됐다가 합쳐지는 느낌”, follow the [vector and matrix guide](references/vector-matrix.md) and inspect [the approved motion sequence](references/vector-matrix.png). Preserve the origin, component colors and row or column identities. Use the [editable still poses](examples/eigenvectors/eigen_stills.py) for review. After approval, adapt the [continuous Manim scene](examples/eigenvectors/eigen_film.py) with its [shared geometry](examples/eigenvectors/eigenbasis.py).
- **Moving into a subject** — When the user asks for the feeling of zooming into something, prioritize the [H100 camera approach](references/zoom-entry.md) across subjects. Inspect [the approach](references/zoom-entry.png) and [the view inside](references/zoom-inside.png). Carry a visible feature into the next scale in one full-frame camera move. A photo is optional. A photo attachment, a generic “이런 느낌”, or a request for a larger detail alone does not select this approach. Use a [matched 2D section](references/zoom-section.png) only when it helps explain the subject.
- **Compact claim or conversion:** Read [the compact design reference](references/design.md) and inspect [its verified frame](references/sample-frame.png). [This editable scene](examples/compact_process.py) demonstrates restrained cells, cyan emphasis, and broad empty space.
- **Technical mechanism, distribution, or GPU pipeline:** Read [the technical scene reference](references/technical-scenes.md) and inspect its M4 and M6 frames. [The GPU kernel example](examples/gpu_kernel_flow.py) demonstrates a runtime activation path, a fused kernel, and a separate preprocessed-weight path.
- **3D environment → 2D grid → 3D** — For a floor plan, occupancy map, Grid World, or a request like “이번 자동차 영상처럼 격자로 바꿨다가 다시 복원해 줘”, use [the grid transition guide](references/grid-round-trip.md). Inspect [nine frames from the driving example](references/grid-round-trip.png) and adapt [the editable still poses](examples/grid_round_trip.py). Keep one spatial model throughout. Reveal the grid on the ground, align the overhead view, then restore depth around the same subject and the result obtained on the grid.
- **Other 3D geometry or a continuous change of representation:** Read [3D continuity](references/3d-continuity.md) and inspect its verified frames. [The executable 3D example](examples/euler_to_fourier_3d.py) keeps one tracked object through a circle, time-axis helix, projection, demodulation, and integration. Adapt the continuity principle to the subject; a helix is not a required visual.

Use the user's data and verify every scientific claim against the supplied source.

## Design decisions

- Use a true black background, near-white primary text, cool-gray structure, and cyan for the tracked input or data. In a dense technical scene, add restrained semantic colors only when they distinguish mechanisms or formats; keep those meanings stable.
- Use geometry, bars, matrices and arrows to preserve the identity of a value or tensor across a zoom, comparison, reorder or kernel handoff.
- When successive beats describe the same quantity, carry its geometry, origin, color, or selected samples into the next view. Prefer a camera reveal, trace, projection, or layout move that exposes the relationship. Keep the previous object as a quiet anchor when opening a comparison. Reserve full-scene replacement for an actual change of subject.
- In a 3D explanation, establish what each axis means and keep the important origin stable. Use a restrained wireframe and meaningful projections. Keep the subject clear throughout camera moves and formula transitions.
- Match the content's required scale: a compact claim can occupy a small center cluster, while a GPU pipeline may need most of the wide canvas. Do not copy the sample's counts, data, claims, or timing unless they are true for the user's task.
- For essential Korean labels, `Apple SD Gothic Neo` rendered correctly on this Mac. Verify the chosen font and glyphs in preview frames on other systems.

## Production check after approval

Review the preview without sound. Can the viewer follow what changed and why? Improve the motion first if the link is unclear. Remove text that repeats a visible action. Check that each formula appears with its effect and leaves no lingering labels or panels. Verify the final export contains no unrequested narration or subtitles.

Use the installed `manim` skill's ManimCE workflow. Run up to five visual review passes on the refined scene, stopping once it passes. Render a low-quality video, extract frames from the actual MP4 at the opening, transition midpoint, densest state, and ending, and inspect them at both presentation size and full resolution. For dense scenes, also sample the widest bar, arrow tip, moving label, and panel transition. Check text collision, clipping, contrast, glyph coverage, and whether the motion supports the stated claim. Correct problems and rerender as needed. Disclose unresolved issues if the pass limit is reached. Render the approved scene at the requested resolution and frame rate, defaulting to 1920×1080 at 30 fps. Decode and inspect the final MP4 before delivering it with the editable source. A successful render command alone is insufficient.

For camera moves, object handoffs, and overlay entrances, inspect a short sequence of nearby frames, not only the two settled endpoints. Look for a one-frame jump, premature appearance, blink, broken sample correspondence, or a projected label crossing geometry. Record whether the review covered sampled frames, dense transition samples, or normal-speed playback.

The saved examples are design references, not required scripts or automatic quality guarantees. Adapt the layout and duration to the content; never treat an illustrative bar pattern as measured data.
