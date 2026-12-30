"""Original survey satellite. Camera points down local +Z. Each face has a flat normal."""

from math import sin, cos, tau

from .atlas import FOIL, GLASS, SOLAR, WHITE, corners

PORCELAIN = (1.0, 1.0, 1.0)
STEEL = (0.53, 0.60, 0.68)
DARK = (0.075, 0.097, 0.15)
INK = (0.027, 0.041, 0.068)
COPPER = (1, 0.42, 0.12)
SAFETY = (1.1, 0.22, 0.032)


class Hull:
    def __init__(self):
        self.vertices = []
        self.indices = []

    def face(self, points, normal, color=PORCELAIN, material=WHITE, glow=0, uv=None):
        start = len(self.vertices)
        for point, coords in zip(points, uv or corners(material), strict=True):
            self.vertices.append((*point, 1, *coords, glow, 0, *color, 1, *normal, 0))
        for index in range(2, len(points)):
            self.indices.extend((start, start + index - 1, start + index))

    def box(self, center, size, color=PORCELAIN, material=WHITE, glow=0):
        for axis in range(3):
            for sign in (1, -1):
                normal = [0, 0, 0]
                normal[axis] = sign
                points = []
                for across, down in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
                    corner = [across, down]
                    corner.insert(axis, sign)
                    points.append(tuple(center[slot] + size[slot] * corner[slot] / 2 for slot in range(3)))
                self.face(points, normal, color, material, glow)

    def cylinder(
        self, center, radius, length, color, *, axis=2, segments=24, material=WHITE, flare=None, glow=0
    ):
        def point(angle, scale, depth):
            offsets = [scale * cos(angle), scale * sin(angle)]
            offsets.insert(axis, depth)
            return tuple(value + offset for value, offset in zip(center, offsets))

        end_radius = radius if flare is None else flare
        for step in range(segments):
            start, end = tau * step / segments, tau * (step + 1) / segments
            middle = (start + end) / 2
            direction = [cos(middle), sin(middle)]
            direction.insert(axis, (radius - end_radius) / length)
            scale = sum(value * value for value in direction) ** -0.5
            normal = tuple(value * scale for value in direction)
            self.face(
                [
                    point(start, radius, -length / 2),
                    point(end, radius, -length / 2),
                    point(end, end_radius, length / 2),
                    point(start, end_radius, length / 2),
                ],
                normal,
                color,
                material,
                glow,
            )
        for sign, scale in ((1, end_radius), (-1, radius)):
            normal = [0, 0, 0]
            normal[axis] = sign
            angles = [tau * step / segments for step in range(segments)]
            uv = [
                (
                    material % 2 * 0.5 + 0.25 + 0.244 * cos(angle),
                    material // 2 * 0.5 + 0.25 - 0.244 * sin(angle),
                )
                for angle in angles
            ]
            self.face(
                [point(angle, scale, sign * length / 2) for angle in angles],
                normal,
                color,
                material,
                glow,
                uv,
            )


def telescope(hull):
    # Nested rings around the lens. Dark inset separators survive minification.
    start = 0.75
    for front, radius, color in [
        (0.91, 0.78, DARK),
        (0.97, 0.735, STEEL),
        (1.02, 0.706, INK),
        (1.54, 0.675, PORCELAIN),
        (1.59, 0.702, COPPER),
        (1.64, 0.685, DARK),
        (1.685, 0.676, PORCELAIN),
        (1.716, 0.602, INK),
        (1.742, 0.55, STEEL),
        (1.762, 0.525, INK),
        (1.781, 0.474, (0.18, 0.25, 0.32)),
        (1.795, 0.455, INK),
    ]:
        hull.cylinder((0, 0, (start + front) / 2), radius, front - start, color, segments=36)
        start = front
    hull.cylinder((0, 0, 1.8), 0.424, 0.014, PORCELAIN, material=GLASS, segments=40, glow=0.1)
    for angle in range(12):
        phase = angle * tau / 12
        hull.cylinder((0.635 * cos(phase), 0.635 * sin(phase), 1.69), 0.021, 0.022, DARK, segments=6)
    for depth in (1.14, 1.185, 1.23):
        hull.cylinder((0, 0, depth), 0.682, 0.021, DARK, segments=32)


def wing(hull, side):
    hull.cylinder((side * 1.17, 0, 0), 0.127, 0.83, STEEL, axis=0, segments=12)
    for position in (0.99, 1.25, 1.46):
        hull.cylinder((side * position, 0, 0), 0.196, 0.115, COPPER, axis=0, segments=12)
    for section in range(3):
        center = side * (2.035 + 1.065 * section)
        hull.box((center, 0, 0), (1.036, 1.69, 0.068), DARK)
        hull.box((center, 0, 0.04), (0.993, 1.631, 0.025), PORCELAIN, SOLAR)
        for edge in (-1, 1):
            hull.box((center, edge * 0.844, 0.02), (1.06, 0.024, 0.082), STEEL)
            hull.box((center + edge * 0.512, 0, 0.023), (0.024, 1.69, 0.071), PORCELAIN)
        hull.box((center, 0, 0.057), (1.015, 0.023, 0.02), COPPER)
        for offset in (-0.65, 0.0, 0.65):
            hull.box((center - side * 0.53, offset, 0.048), (0.094, 0.152, 0.084), COPPER)
    hull.box((side * 4.653, 0, 0), (0.062, 1.76, 0.092), SAFETY)


def instrument(hull):
    hull.box((0, 0, 0), (1.79, 1.57, 1.55), PORCELAIN, FOIL)
    for side in (-1, 1):
        hull.box((0, side * 0.8, 0), (1.88, 0.105, 1.63), DARK)
        hull.box((0, side * 0.862, 0), (1.82, 0.048, 1.61), PORCELAIN)
        hull.box((side * 0.9, 0, 0), (0.055, 1.48, 1.57), STEEL)
        hull.box((side * 0.938, 0, 0), (0.04, 1.32, 1.42), PORCELAIN, FOIL)
        for depth in (-0.75, 0.75):
            hull.box((side * 0.902, 0, depth), (0.093, 1.65, 0.11), PORCELAIN)
            hull.box((side * 0.905, 0, depth), (0.115, 0.17, 0.125), SAFETY)
        for height in (-0.5, 0.5):
            hull.box((side * 0.964, height, 0), (0.046, 0.26, 1.37), DARK)
            for index in range(13):
                hull.box((side * 0.99, height, -0.605 + index * 0.1), (0.06, 0.21, 0.047), STEEL)
        hull.box((side * 0.682, -0.7, 0.797), (0.266, 0.163, 0.123), INK)
        hull.box((side * 0.682, -0.7, 0.869), (0.205, 0.047, 0.02), PORCELAIN, glow=0.86)
        hull.cylinder((side * 0.61, -1.02, -0.39), 0.23, 0.32, DARK, axis=1, flare=0.118)
        hull.cylinder((side * 0.61, -1.188, -0.39), 0.23, 0.033, COPPER, axis=1)
        wing(hull, side)
    # Top plate with two recessed thermal vents, inspection hatch and stripe.
    hull.box((0, 0.898, 0), (1.74, 0.04, 1.48), STEEL)
    hull.box((0, 0.925, 0), (1.675, 0.033, 1.40), (0.79, 0.82, 0.87))
    for side in (-1, 1):
        hull.box((side * 0.56, 0.95, -0.17), (0.36, 0.032, 0.84), DARK)
        for index in range(9):
            hull.box((side * 0.56, 0.975, -0.515 + index * 0.087), (0.33, 0.044, 0.028), STEEL)
        for depth in (-0.63, 0.62):
            hull.cylinder((side * 0.772, 0.956, depth), 0.034, 0.036, DARK, axis=1, segments=6)
    hull.box((0, 0.958, 0.38), (0.64, 0.035, 0.43), DARK)
    hull.box((0, 0.981, 0.38), (0.586, 0.022, 0.377), PORCELAIN)
    hull.box((0.08, 0.997, 0.38), (0.113, 0.016, 0.384), SAFETY)
    hull.box((-0.04, 0.997, 0.38), (0.047, 0.016, 0.384), SAFETY)
    hull.box((-0.574, 0.951, 0.47), (0.394, 0.021, 0.135), SAFETY)
    # Dish, receiver and antenna booms.
    hull.cylinder((0, 1.03, -0.37), 0.158, 0.28, STEEL, axis=1)
    hull.cylinder((0, 1.24, -0.37), 0.196, 0.275, PORCELAIN, axis=1, flare=0.712, segments=32)
    hull.cylinder((0, 1.389, -0.37), 0.717, 0.032, COPPER, axis=1, segments=32)
    hull.cylinder((0, 1.413, -0.37), 0.68, 0.026, (0.43, 0.48, 0.56), axis=1, segments=32)
    for step in range(9):
        radius = 0.66 - step * 0.068
        shade = 0.74 - step * 0.047
        hull.cylinder(
            (0, 1.43 + 0.006 * step, -0.37),
            radius,
            0.008,
            (shade, shade, shade + 0.06),
            axis=1,
            segments=32,
        )
    hull.cylinder((0, 1.501, -0.37), 0.115, 0.052, COPPER, axis=1, segments=16)
    hull.cylinder((0, 1.596, -0.37), 0.019, 0.36, DARK, axis=1, segments=8)
    hull.cylinder((0, 1.782, -0.37), 0.077, 0.088, SAFETY, axis=1, segments=8)
    for across in (0.66, 0.81):
        hull.cylinder((across, 1.19, 0.53), 0.018, 0.64, STEEL, axis=1, segments=6)
        hull.cylinder((across, 1.56, 0.53), 0.032, 0.095, SAFETY, axis=1, segments=6)


def mesh():
    hull = Hull()
    instrument(hull)
    telescope(hull)
    return hull.vertices, hull.indices
