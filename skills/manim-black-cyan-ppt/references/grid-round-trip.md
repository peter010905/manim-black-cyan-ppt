# From a spatial environment to a grid and back

Use this for a real or modeled space with a meaningful plane, such as a road, robot workspace or a section through a volume. For a section, mark the cutting plane and distinguish it from a projection through the full depth. A grid of simulation samples can hold vectors or scalar fields instead of obstacles.

Inspect [nine frames from Road to Policy](grid-round-trip.png) left to right, top to bottom. The first row follows the subject, rises, and reveals lines on the road. The second row shows the obstacles becoming occupied cells, the subject becoming a marker, and the route ready for replay. The last row brings the same site back into view and follows the result. The timing and 7 × 5 layout belong to this example.

## Establish one correspondence

- Keep one data model for plane origin, basis, cell pitch, object IDs, occupied footprints, tracked pose and any computed output. Keep time or simulation step separate from camera progress. Hold the same step across a change of representation unless motion is explicitly synchronized in both layers.
- For a centered grid with C columns, R rows and rows increasing downward, use `u = column - (C-1)/2` and `v = (R-1)/2 - row`. A cell center is `origin + pitch * (u*east + v*north)`. Lines fall half a pitch to either side. Use the same indices for screen coordinates, with display pitch and a temporary layout offset. Distinguish cell centers from vertices or face samples.
- Use the subject's ground contact and heading for its marker. Map occupied footprints consistently, including objects spanning multiple cells. In the driving example cyan marks the car and route, red marks obstacles, gray means traversable, and green marks the goal. Choose colors appropriate to new data and keep their meanings through both transitions.

## Plan the stills, then use the same poses for motion after approval

1. Establish depth with real geometry, shadows and a restrained orbit around the moving subject. Ease the look-at point toward the board center as the camera rises. Keep the main subject visible and let the outer environment dim toward black.
2. Grow grid lines in sequence on the physical ground while the camera still has an angle. Reduce heights relative to the ground, keeping the horizontal footprint fixed. Fade local detail and shadows as the view approaches vertical. Hold a stable north/up vector at the pole.
3. Align the top-down camera before replacing projected objects with flat marks. For Manim Cairo and an XY ground plane use phi=0, theta=−90°, gamma=0 with a centered frame and zoom=1 for a unit match. With a perspective camera directly above the plane use distance = (desired visible ground height / 2) / tan(vertical FOV / 2). Derive visible height from the frame height times world pitch divided by display pitch. Check the four outer corners, selected cell, and target together.
4. Reveal cell fills over corresponding objects, leaving the tracked object visible until its marker takes over at the same center and heading. If an equation needs space, slide the grid, marker, goal and result together. Keep the equation fixed on screen and highlight the term being updated.
5. Remove auxiliary annotations and undo any layout offsets. Preserve the meaningful result in place, such as a trajectory, velocity field, or selected sample. For a replay, keep the path visible and crossfade the finished marker to the starting pose with a brief pulse at the start. For a live continuation, retain the current pose and time.
6. Put the matched overhead 3D view under the grid before fading its masks. Restore height, materials, shadows and surroundings while easing the camera back toward the subject. Retire construction lines as the result becomes visible in depth. Preserve one continuous scene with no blank frame.

For a driving path, round right-angle bends by growing the radius of tangent arcs at each pose. A direct morph between polylines of unequal point count can create spikes. Reuse the final curve for the overlay and the 3D trajectory. Sample by accumulated length, use its tangent for heading, and verify cell order and swept body clearance against obstacles and board edges. A smoothed visualization alone does not establish dynamic feasibility.

## Reusable poses

Copy [grid_round_trip.py](../examples/grid_round_trip.py) into a project. It uses ManimCE with Cairo, a schematic vehicle and a fixed illustrative route. The camera stays in the quadrant covered by the drawn faces. For a wider orbit or realistic assets, use full meshes and depth testing. The original film used a depth-tested ModernGL framebuffer underneath Manim overlays with one shared clock.

```sh
GRID_BLEND=0.4 manim render -s --format png -ql --renderer cairo --media_dir work/stills -o approach grid_round_trip.py GridPose
GRID_BLEND=1 GRID_ROUTE=1 GRID_BEND=0 manim render -s --format png -ql --renderer cairo --media_dir work/stills -o result grid_round_trip.py GridPose
GRID_BLEND=0.4 GRID_ROUTE=1 GRID_BEND=1 manim render -s --format png -ql --renderer cairo --media_dir work/stills -o restore grid_round_trip.py GridPose
```

Use `pose(blend, route, bend)` for the storyboard. The first control moves from spatial (0) to flat (1). The second sets route visibility. The third controls corner radius. After video approval, drive camera and geometry from the same sampled controls, taking blend back to 0 with the result visible. Replace the example path or field with the actual calculation when relevant.

## Check both directions

Inspect matched stills first. After approval, check the actual preview and final video just before, during and after each handoff. Compare projected ground coordinates to flat coordinates in pixels at the aligned frame. Check orientation, scale, object identity, occlusion, caption clearance, missing or doubled markers, and any jump in time when depth returns. Sample intermediate bends and camera extrema even when both endpoints look correct.

The frame sheet uses the prior film's adapted [Ferrari 458 Italia by vicent091036](https://threejs.org/examples/webgl_materials_car.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with converted geometry, cyan material and wheel animation. The editable pose example uses original primitives and needs no external assets.
