# Continuous 3D scenes

For vectors and matrices, use the [linear algebra guide](vector-matrix.md) for appearance and motion. Keep the same 3D coordinates as the camera moves. Use a faint plane or a few temporary projections when depth needs clarification.

When a physical scene becomes a top-down grid and later regains depth, follow [the grid transition guide](grid-round-trip.md) for camera alignment, cell identity, and carrying a computed result back into the scene.

This direction records the user's preference for the supplied P10/Q9/S4 videos and the revised Euler-to-Fourier clip. The useful pattern is a persistent subject whose meaning becomes clearer as its view changes. Inspect [the 3D helix frame](3d-helix-frame.png), [the integration frame](3d-integration-frame.png), and [the editable, rendered example](../examples/euler_to_fourier_3d.py).

## Plan the visual correspondence

Before authoring, identify the quantity, point, vector, or selected sample that survives each transition. For every adjacent pair of beats, state what stays fixed and what changes. Preserve its color and source data. Establish the subject, show the operation, then allow its consequence to settle.

The source references supplied concrete precedents:

- P10 turns selected colored bars into corresponding 3D vector components, retains an anchored origin during rotation, and later keeps the 3D object as a small reference beside the wider channel view.
- Q9 establishes a whole structure, follows a selected path into a close view, and returns to the same overview while dimming unrelated parts.
- S4 promotes a small wireframe object to the central subject; its internal axes and vector remain after the enclosing cube leaves.

Use those principles where the content supports them. Do not add depth, camera orbits, or a helix solely as decoration. For a schematic 3D view of a higher-dimensional object, identify the schematic scope rather than implying that three visible axes contain every dimension.

## Compose and move

- Use true 3D coordinates and a deliberate camera for spatial relations. `ThreeDScene` with Cairo is the verified local route. Start with an interpretable plane or assembled object, then reveal the missing dimension. Hold the tracked state while the view changes when that makes correspondence easier to follow.
- Use short axis symbols such as `t`, `Re` and `Im` when needed to distinguish dimensions. Show a projection by tracing the same points from the main object onto the target plane.
- Keep a thin gray wireframe legible at preview size. Reserve cyan for the tracked signal or geometry; use gold for the result or active operation and a few stable sample colors where correspondence matters. Dim scaffolding enough to reveal hierarchy without losing depth.
- Let the geometry fill the view. When a formula is needed, ease the camera back just enough to fit it, check projected bounds throughout the move and reclaim the space as the formula fades.
- When a result plot opens beside the 3D subject, move and scale the established geometry rather than replacing it. Highlight a few corresponding samples in both views. Connect the views through data and motion, not only with an arrow between unrelated drawings.
- For each changing quantity, use one shared tracker or state variable to drive its related geometry, projections, markers, and results. When changing parameterizations, match the handoff point and phase so the tracked object cannot jump. Use linear time/phase progression for an actual scan and deliberate easing for camera/layout movement. Keep the underlying quantity fixed when only the view changes.

## Manim details exercised by the example

- Use `add_fixed_orientation_mobjects` for world-space labels that should face the camera, and `add_fixed_in_frame_mobjects` for screen-space formulas and plots. These serve different purposes.
- Registering a fixed overlay also adds it to the scene. If its entrance is later, remove it from the scene after registration and add it through its intended animation. In the verified example, failing to do this made the result plot appear briefly before its `FadeIn` began.

```python
def register_for_later(mob):
    self.add_fixed_in_frame_mobjects(mob)
    self.remove(mob)
    return mob
```

- Verify dynamic screen overlays in the actual 3D render. A regenerated dashed cursor produced displaced segments in this example; a root `Line` with a quiet stroke stayed correctly fixed. If an updater changes a child family, check its fixed-frame registration rather than assuming the new children inherit it.
- Keep the mathematical mapping separate from camera/layout transforms. The example derives all world geometry from shared phase/frequency/envelope state, then applies a common scale and offset. Copy the example into the user's project before editing; keep generated media outside the skill directory.

## Preserve quantitative meaning

All views should derive from the same signal or dataset. If a vector-sum picture is only illustrative, label it accordingly. For a quantitative sum, include the integration weights and use a consistent length scale. Distinguish a displayed finite interval from an exact whole-domain result when the difference matters.

The example uses the complex signal `x(t) = exp(-πt²) exp(i2πt)`, whose exact transform under the displayed convention is `X(f) = exp(-π(f−1)²)`. Multiplying by the kernel leaves phase rate `f₀−f`; the same 3D curve unwinds at `f=f₀`. Its real-part projection and cumulative integral share the frequency tracker. A real Gaussian-windowed cosine would have two lobes and is not the same input. These formulas are example-specific, not defaults for a new subject.

## Validate the rendered transition after the user requests video production

Render a low-quality video, inspect settled states, and sample the neighborhoods of camera turns, layout moves, and overlay entrances. About 0.2–0.5 seconds between samples is a useful starting point for a short transition; tighten it around a suspected blink or jump. Inspect both display-size previews and full-resolution details. After revision, render the requested final format and check those transitions again. Report playback only when it was actually reviewed.

The verified example rendered with ManimCE 0.22.1/Cairo and Typst to 1920×1080 at 30 fps, approximately 27.83 s (835 frames). The whole video decoded successfully; sampled full-resolution frames and dense camera/layout transition frames were inspected. Normal-speed playback was not reviewed. Its cumulative quadrature on `−2≤t≤2` differed from the exact response by at most `5.36×10⁻⁷` over `0≤f≤2`. This validates this example, not arbitrary future scenes.

To use the example, copy it to a project and run:

```bash
manim render -ql --format mp4 --media_dir work/preview euler_to_fourier_3d.py EulerFourier3D
manim render -qh --fps 30 --format mp4 --media_dir work/final euler_to_fourier_3d.py EulerFourier3D
```

It needs the installed `manim[typst]` environment and a Korean font. Adapt the subject, duration, numerical example, and layout to the user's request.
