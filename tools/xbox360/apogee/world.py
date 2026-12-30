"""Curved geometry for the orbital horizon. Sunlight travels in two varyings."""

from math import cos, exp, sin, sqrt

WIDTH = 16 / 9
CENTER = (0.54, -2.05)
RADIUS = 2.27
SUN = -0.565


def grid(columns, rows, vertex):
    vertices = [vertex(column, row) for row in range(rows) for column in range(columns)]
    indices = []
    for row in range(rows - 1):
        for column in range(columns - 1):
            first = row * columns + column
            below = first + columns
            indices.extend((first, below, below + 1, below + 1, first + 1, first))
    return vertices, indices


def horizon(across):
    return CENTER[1] + sqrt(RADIUS**2 - (across - CENTER[0]) ** 2)


def sky():
    # Concentrate samples around the solar disc, where the two glow
    # parameters vary fastest. The top and bottom extend outside viewport.
    columns = sorted(
        set([step / 44 for step in range(-44, 45)] + [SUN + step / 360 for step in range(-23, 24)])
    )
    elevations = [
        -0.01,
        0,
        0.003,
        0.007,
        0.012,
        0.016,
        0.019,
        0.022,
        0.025,
        0.03,
        0.036,
        0.046,
        0.06,
        0.08,
        0.11,
        0.145,
        0.20,
        0.32,
        0.48,
        0.70,
        0.93,
    ]

    def vertex(column, row):
        across = columns[column]
        altitude = elevations[row]
        rise = horizon(across) + altitude
        delta = across - SUN
        radial = (rise - horizon(SUN) - 0.013) ** 2 + delta * delta
        atmosphere = 1.3 * exp(-44 * altitude) + 0.28 * exp(-9 * altitude)
        glare = (
            3.85 * exp(-3600 * radial)
            + 0.95 * exp(-290 * radial)
            + 0.54 * exp(-23 * radial)
            + 0.45 * exp(-9000 * (rise - horizon(SUN) - 0.013) ** 2 - 450 * delta**2)
        )
        return (across, rise, 0.999, 1, across / WIDTH + 0.5, 0.5 - rise, atmosphere, glare, 1, 1, 1, 1)

    return grid(len(columns), len(elevations), vertex)


def globe():
    def vertex(column, row):
        angle = -0.94 + 1.32 * column / 88
        latitude = row / 31
        across = CENTER[0] + sin(angle) * RADIUS * cos(latitude)
        rise = CENTER[1] + cos(angle) * RADIUS * cos(latitude)
        longitude = (angle + 0.94) / 1.32
        glint = exp(-12 * (across - SUN + 0.17 * latitude) ** 2)
        air = 1.23 * exp(-11 * latitude) + 0.28 * exp(-3 * latitude)
        golden = glint * (1.45 * exp(-6.4 * latitude) + 0.19)
        light = 0.62 + 0.34 * cos(2.8 * across + 1.1)
        return (
            across,
            rise,
            0.975,
            1,
            longitude,
            0.045 + 0.90 * latitude,
            air,
            golden,
            light * 0.81,
            light * 0.98,
            0.67 + 0.31 * light,
            1,
        )

    return grid(89, 32, vertex)
