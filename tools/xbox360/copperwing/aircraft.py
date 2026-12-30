"""Copperwing floatplane in local coordinates. Negative X points at the propeller."""

from math import cos, pi, sin

from mesh import Mesh, mix

CREAM = 0xFFF0C9
GOLD = 0xFFB328
RED = 0xE93C22
NAVY = 0x142339


def shade(paint, light):
    if light < 0:
        return mix(paint, 0x211F40, min(0.85, -light))
    return mix(paint, 0xFFF4CA, light)


def shell(model, sections, colors, offset=0, sides=12):
    """Connect elliptical stations along the fore-aft axis."""
    previous = []
    for station, (position, center, height, width) in enumerate(sections):
        ring = [
            (
                position,
                center + height * cos(2 * pi * step / sides),
                offset + width * sin(2 * pi * step / sides),
            )
            for step in range(sides)
        ]
        if previous:
            paint = colors[station - 1]
            for step in range(sides):
                angle = (step - 0.5) * 2 * pi / sides
                light = 0.58 * cos(angle) + 0.21 * sin(angle) - 0.35
                color = paint(step, sides) if callable(paint) else paint
                model.quad(
                    previous[step - 1], ring[step - 1], ring[step], previous[step], shade(color, light)
                )
        else:
            model.polygon(ring, shade(colors[0], -0.25))
        previous = ring
    model.polygon(previous, shade(colors[-1], -0.4))


def hull(model):
    def paint(step, sides):
        return {sides - 2: CREAM, sides - 3: NAVY, 3: CREAM, 4: NAVY}.get(step, RED)

    shell(
        model,
        [
            (-2.56, 0, 0.47, 0.46),
            (-2.39, 0, 0.59, 0.55),
            (-2.20, 0, 0.61, 0.56),
            (-2.13, 0, 0.61, 0.56),
            (-1.32, 0, 0.62, 0.57),
            (-1.23, 0, 0.62, 0.57),
            (-0.62, 0.03, 0.67, 0.60),
            (0.68, 0.05, 0.64, 0.53),
            (2.95, 0.28, 0.275, 0.21),
            (3.56, 0.32, 0.15, 0.125),
            (3.85, 0.32, 0.045, 0.04),
        ],
        [NAVY, GOLD, CREAM, RED, NAVY, RED, paint, paint, CREAM, RED],
    )
    # Cowling inlet, trim rings and short exhausts.
    shell(model, [(-2.625, 0, 0.40, 0.39), (-2.57, 0, 0.48, 0.48), (-2.51, 0, 0.49, 0.49)], [NAVY, CREAM])
    for side in [-1, 1]:
        for slot in range(5):
            start = (-2.05 + slot * 0.13, -0.14, side * 0.54)
            end = (start[0] + 0.09, -0.18, side * 0.63)
            model.rod(start, end, 0.049, NAVY)
    # Cockpit bands, windshield and sloping blue glass.
    stations = [
        (-1.02, 0.49, 0.43),
        (-0.51, 1.08, 0.40),
        (0.14, 1.09, 0.40),
        (0.70, 1.02, 0.36),
        (1.20, 0.49, 0.31),
    ]
    for side in [-1, 1]:
        upper = [(x, y, side * width) for x, y, width in stations]
        lower = [(x, 0.33, side * (0.56 - max(x, 0) * 0.10)) for x, _, _ in stations]
        for slot in range(1, len(upper)):
            glass = (0xFFC677, 0x3C9FAF, 0x205371, 0x19344C)[slot - 1]
            model.quad(
                lower[slot - 1],
                upper[slot - 1],
                upper[slot],
                lower[slot],
                (NAVY, glass, mix(glass, 0xBBF4EE, 0.28), NAVY),
            )
            model.rod(upper[slot - 1], upper[slot], 0.036, CREAM)
            model.rod(lower[slot - 1], lower[slot], 0.03, GOLD)
            model.rod(lower[slot], upper[slot], 0.033, NAVY)
    for start, end in zip(stations, stations[1:]):
        front, top, half = start
        back, height, width = end
        paint = 0x89DCDD if front < -0.6 else CREAM
        model.quad(
            (front, top, -half), (front, top, half), (back, height, width), (back, height, -width), paint
        )
    model.rod((-0.95, 0.56, 0), (-0.51, 1.11, 0), 0.023, CREAM)
    model.rod((0.85, 0.79, 0), (1.13, 1.51, 0), 0.025, NAVY)
    model.rod((1.13, 1.51, 0), (3.43, 1.67, 0), 0.008, NAVY)


def wings(model, side):
    # Cambered high wing with a tapered tip, two inspection stripes and ailerons.
    previous = []
    for span, front, back, color in [
        (0, -0.86, 0.86, RED),
        (2.4, -0.86, 0.84, GOLD),
        (3.25, -0.78, 0.77, GOLD),
        (3.53, -0.76, 0.74, NAVY),
        (3.70, -0.74, 0.73, CREAM),
        (3.94, -0.71, 0.69, NAVY),
        (4.75, -0.63, 0.58, GOLD),
        (5.19, -0.49, 0.51, RED),
        (5.40, -0.25, 0.28, RED),
    ]:
        level = 1.145 + span * 0.035
        thickness = 0.13 - span * 0.011
        profile = [
            (front, level),
            (front + 0.22, level + thickness),
            (back - 0.25, level + 0.04),
            (back, level),
            (front + 0.19, level - thickness),
        ]
        current = [(x, y, span * side) for x, y in profile]
        if previous:
            for step, light in enumerate([-0.47, 0.38, 0.10, -0.16, -0.62]):
                model.quad(
                    previous[step - 1],
                    current[step - 1],
                    current[step],
                    previous[step],
                    shade(color, light),
                )
        previous = current
    model.polygon(previous, RED)
    model.rod((-0.47, -0.38, side * 0.4), (-0.58, 1.29, side * 3.18), 0.036, NAVY)
    model.rod((0.53, -0.37, side * 0.4), (0.46, 1.27, side * 3.18), 0.035, CREAM)
    model.rod(
        (-0.33, 1.27, side * 5.3), (-0.18, 1.27, side * 5.4), 0.055, 0x5CFFFF if side == 1 else 0xFF4E31
    )
    # Tailplane, rudder and cream trim.
    model.quad((2.36, 0.42, 0), (3.59, 0.43, 0), (3.67, 0.46, side * 1.69), (2.98, 0.42, side * 1.52), GOLD)
    model.quad(
        (2.98, 0.42, side * 1.52),
        (3.67, 0.46, side * 1.69),
        (3.58, 0.46, side * 1.89),
        (3.15, 0.42, side * 1.80),
        RED,
    )
    edge = 0.036 * side
    model.quad((2.32, 0.42, edge), (3.82, 0.34, edge), (3.63, 1.76, edge), (3.22, 1.78, edge), RED)
    model.quad(
        (2.78, 1.10, edge * 1.2),
        (3.71, 1.10, edge * 1.2),
        (3.69, 1.29, edge * 1.2),
        (2.91, 1.29, edge * 1.2),
        CREAM,
    )
    model.quad(
        (3.10, 1.6, edge * 1.2),
        (3.65, 1.6, edge * 1.2),
        (3.63, 1.76, edge * 1.2),
        (3.22, 1.78, edge * 1.2),
        NAVY,
    )


def floats(model, side):
    offset = side * 1.09
    shell(
        model,
        [
            (-2.75, -1.23, 0.055, 0.06),
            (-2.34, -1.37, 0.206, 0.236),
            (-2.18, -1.39, 0.235, 0.254),
            (-1.22, -1.42, 0.245, 0.265),
            (0.38, -1.42, 0.245, 0.265),
            (0.44, -1.35, 0.172, 0.215),
            (1.79, -1.31, 0.08, 0.114),
            (2.05, -1.29, 0.055, 0.065),
        ],
        [RED, GOLD, CREAM, CREAM, NAVY, CREAM, RED],
        offset,
        8,
    )
    for front, foot in [(-1.09, -1.49), (0.29, 0.64)]:
        model.rod((front, -0.30, side * 0.38), (foot, -1.26, offset), 0.052, NAVY)
        model.rod((front, -0.31, -side * 0.22), (foot, -1.30, offset), 0.018, CREAM)
    model.rod((-0.96, -1.21, offset), (0.23, -0.4, side * 0.35), 0.017, NAVY)
    model.rod((-2.25, -1.34, offset + side * 0.24), (0.37, -1.36, offset + side * 0.26), 0.034, RED)


def airframe():
    model = Mesh()
    hull(model)
    for side in [-1, 1]:
        wings(model, side)
        floats(model, side)
    for position in (-1.42, 0.48):
        model.rod((position, -1.32, -1.1), (position, -1.32, 1.1), 0.04, NAVY)
    shell(
        model,
        [(-3.04, 0, 0.03, 0.03), (-2.92, 0, 0.16, 0.16), (-2.72, 0, 0.21, 0.21), (-2.58, 0, 0.17, 0.17)],
        [GOLD, RED, NAVY],
    )
    return model


def propeller():
    model = Mesh()
    for blade in range(3):
        angle = blade * pi * 2 / 3

        def point(distance, side):
            return (
                -2.76,
                cos(angle) * distance - sin(angle) * side,
                sin(angle) * distance + cos(angle) * side,
            )

        for inner, outer, start, end, paint in [
            (0.12, 0.82, 0.035, 0.104, NAVY),
            (0.82, 1.29, 0.104, 0.059, NAVY),
            (1.29, 1.43, 0.059, 0.037, GOLD),
        ]:
            model.quad(
                point(inner, -start), point(outer, -end), point(outer, end), point(inner, start), paint
            )
    return model
