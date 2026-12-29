"""Static Manim CE / Cairo pose tool for a spatial model and its grid.

GRID_BLEND=0 is the spatial model, 1 is the flat grid. GRID_ROUTE=1 shows
the return path. All controls are unitless. Copy to the project before editing.
"""
import os
import numpy as np
from manim import (
    Circle, DEGREES, Line, OUT, Polygon, Rectangle, Square,
    ThreeDScene, VGroup, VMobject,
)

COLS, ROWS, PITCH = 7, 5, 1.08
BLOCKED = {(2, 1), (3, 1), (3, 2), (3, 3), (3, 4), (5, 3)}
# One illustrative route in (column, row) coordinates. Supply real states for data work.
ROUTE = [(1, 2), (1, 1), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (5, 1), (5, 2)]
CYAN, GREEN = "#4DD6FF", "#79EDAD"


def center(cell, cols=COLS, rows=ROWS, pitch=PITCH):
    c, r = cell
    return pitch * np.array([c - (cols - 1) / 2, (rows - 1) / 2 - r, 0.0])


def ramp(x, a, b):
    u = np.clip((x - a) / (b - a), 0.0, 1.0)
    return u * u * (3 - 2 * u)


def path_points(cells, radius, pitch=PITCH):
    """Tangent quarter circles on a four-neighbour path, with radius in scene units."""
    if len(cells) < 2 or not 0 <= radius < pitch / 2:
        raise ValueError("Use at least two cells and a radius below half the pitch.")
    p = np.array([center(c, pitch=pitch) for c in cells])
    delta = np.diff(p, axis=0) / pitch
    if not np.allclose(abs(delta).sum(axis=1), 1) or not np.allclose(delta, delta.round()):
        raise ValueError("Each pair must be adjacent in the four-neighbour grid.")
    pts = [p[0]]
    for incoming, corner, outgoing in zip(delta, p[1:-1], delta[1:]):
        if incoming @ outgoing < -0.5:
            raise ValueError("Split a reversal into separate legs with a stop or turn.")
        if incoming @ outgoing > 0.5 or radius == 0:
            pts.append(corner)
        else:
            pivot = corner + radius * (outgoing - incoming)
            for angle in np.linspace(0, np.pi / 2, 33):
                pts.append(pivot + radius * (incoming * np.sin(angle) - outgoing * np.cos(angle)))
    return np.array([*pts, p[-1]])


def pose(blend, route=0, bend=1):
    """Return camera settings and geometry at one pose. Decrease blend to restore."""
    if not all(0 <= x <= 1 for x in (blend, route, bend)):
        raise ValueError("Use controls from 0 to 1.")
    start, goal = ROUTE[0], ROUTE[-1]
    cells = [(x, y) for y in range(ROWS) for x in range(COLS)]
    assert BLOCKED <= set(cells) and set(ROUTE) <= set(cells) - BLOCKED
    top = ramp(blend, 0, .69)
    height = 1 - ramp(blend, .34, .78)
    token = ramp(blend, .87, 1)
    camera = dict(phi=(48 * (1 - top)) * DEGREES, theta=(-52 - 38 * top) * DEGREES,
                  gamma=0, zoom=.86 + .14 * top, focal_distance=24,
                  frame_center=.17 * (1 - top) * center(start))
    w, h = COLS * PITCH, ROWS * PITCH
    floor = Rectangle(width=w, height=h, fill_color="#242E38", fill_opacity=1,
                      stroke_color="#748595", stroke_width=1.4)
    lanes, grid, solids, masks = VGroup(), VGroup(), VGroup(), VGroup()
    for c in range(COLS + 1):
        x = -w / 2 + c * PITCH
        grid.add(Line([x, -h / 2, 0], [x, h / 2, 0]))
    for r in range(ROWS + 1):
        y = h / 2 - r * PITCH
        grid.add(Line([-w / 2, y, 0], [w / 2, y, 0]))
        if 0 < r < ROWS:
            for x in np.arange(-w / 2 + .19, w / 2, .54):
                lanes.add(Line([x - .10, y, 0], [x + .10, y, 0], stroke_width=2,
                               stroke_color="#C1CEDB", stroke_opacity=1 - ramp(blend, .24, .72)))
    for i, line in enumerate(grid):
        alpha = ramp(blend, .24 + .32 * i / len(grid), .38 + .32 * i / len(grid))
        line.put_start_and_end_on(line.get_start(), line.point_from_proportion(max(alpha, .0001)))
        line.set_stroke("#A6D6EC", 1.55, alpha)

    # From the southeast quadrant only the south, east and top faces are visible.
    # Recompute heights about z=0, keeping the ground contact point fixed.
    def block(p, width, depth, bottom, thickness, colors, visibility=1, yaw=0):
        x, y = width / 2, depth / 2
        if abs(np.sin(yaw)) > .5:  # Grid headings are multiples of a quarter turn.
            x, y = y, x
        base = np.array([[-x, -y, 0], [x, -y, 0], [x, y, 0], [-x, y, 0]])
        base += p + bottom * height * OUT
        roof = base + thickness * height * OUT
        faces = [[base[0], base[1], roof[1], roof[0]],
                 [base[1], base[2], roof[2], roof[1]], roof]
        return VGroup(*(Polygon(*q, stroke_width=0, fill_color=color, fill_opacity=visibility)
                        for q, color in zip(faces, colors)))

    finish = Square(side_length=.94 * PITCH, stroke_color=GREEN, stroke_width=2,
                    fill_color="#146643", fill_opacity=1).move_to(center(goal))
    ring = Circle(radius=.23, color=GREEN, stroke_width=2).move_to(center(goal))
    for x, y in cells:
        cell = (x, y)
        p = center(cell)
        if cell in BLOCKED:
            solids.add(block(p, .81, .81, 0, .46, ("#964638", "#B15D43", "#F39F6D"),
                             1 - ramp(blend, .71, .90)))
        if cell != goal:
            u = ramp(blend, .87, 1) if cell == start else ramp(
                blend, .69 + .08 * (x + y) / (COLS + ROWS), .90)
            masks.add(Square(side_length=PITCH - .022, stroke_width=0, fill_opacity=u,
                             fill_color="#922F34" if cell in BLOCKED else "#30363C").move_to(p))
    p = center(start)
    direction = center(ROUTE[1]) - p
    yaw = np.arctan2(-direction[0], direction[1])
    body = block(p, .36, .73, 0, .19, ("#14779E", "#1DAACB", CYAN), 1 - token, yaw)
    roof = block(p - .04 * direction / PITCH, .29, .34, .19, .13,
                 ("#123446", "#216782", "#205577"), 1 - token, yaw)
    agent = VGroup(Circle(radius=.22, color=CYAN, fill_opacity=1, fill_color="#05232E",
                          stroke_width=2.4),
                   Polygon([0, .14, 0], [-.1, -.105, 0], [0, -.06, 0], [.1, -.105, 0],
                           fill_color=CYAN, fill_opacity=1, stroke_width=0)).shift(p)
    # Preserve separate fill and stroke styles during the blend.
    agent[0].set_stroke(opacity=token).set_fill(opacity=token)
    agent[1].set_fill(opacity=token)
    agent.rotate(yaw, axis=OUT, about_point=p)
    line = VMobject().set_points_as_corners(path_points(ROUTE, .43 * PITCH * bend))
    line.set_stroke(CYAN, 4, route)
    return camera, VGroup(floor, lanes, grid, finish, masks, line, ring, solids, body, roof, agent)


class GridPose(ThreeDScene):
    def construct(self):
        self.camera.background_color = "#000000"
        camera, geometry = pose(*(float(os.getenv(k, default)) for k, default in [
            ("GRID_BLEND", "0.5"), ("GRID_ROUTE", "0"), ("GRID_BEND", "1")]))
        self.set_camera_orientation(**camera)
        self.add(geometry)
