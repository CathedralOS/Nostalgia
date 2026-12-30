"""Painter-ordered sky and sea triangle layers, built in 960 by 540 design units."""

from math import cos, exp, pi, sin
from random import Random

from mesh import Mesh, mix

SUN = (192, 159)
HORIZON = 315


def gradient(stops, value):
    for (low, start), (high, end) in zip(stops, stops[1:]):
        if value < high:
            return mix(start, end, (value - low) / (high - low))
    return stops[-1][1]


def strip(model, left, top, right, bottom, upper, lower):
    model.quad((left, top), (right, top), (right, bottom), (left, bottom), (upper, upper, lower, lower))


def oval(model, x, y, width, height, top, bottom, segments=40):
    def rim(index):
        angle = index * 2 * pi / segments
        return (x + width * cos(angle), y + height * sin(angle)), mix(top, bottom, 0.5 + 0.5 * sin(angle))

    for index in range(segments):
        left, start = rim(index)
        right, end = rim(index + 1)
        model.triangle((x, y), left, right, (mix(top, bottom, 0.5), start, end))


def sky():
    model = Mesh()
    colors = [(0, 0x253A65), (85, 0x776D94), (155, 0xDD8A89), (230, 0xFFB57B), (300, 0xFFDE9C)]

    def glow(x, y):
        radius = ((SUN[0] - x) ** 2 + (SUN[1] - y) ** 2) ** 0.5
        base = gradient(colors, y)
        base = mix(base, 0xFF9771, 0.7 * exp(-((radius / 266) ** 2)))
        return mix(base, 0xFFE789, 0.98 * exp(-((radius / 92) ** 2)))

    for y in range(0, HORIZON, 20):
        for x in range(0, 960, 20):
            points = [(x, y), (x + 20, y), (x + 20, y + 20), (x, y + 20)]
            model.quad(*points, [glow(*point) for point in points])
    oval(model, *SUN, 60, 60, 0xFFFFEE, 0xFFF09C, 64)
    return model


def clouds():
    model = Mesh()
    rng = Random(829)
    for x, y, length, height in [
        (-70, 72, 315, 26),
        (643, 65, 425, 38),
        (507, 116, 230, 16),
        (-80, 201, 360, 17),
        (690, 192, 385, 52),
        (42, 232, 104, 11),
        (284, 98, 118, 9),
        (387, 38, 168, 13),
    ]:
        points = [(x, y)]
        for step in range(1, 20):
            fraction = step / 20
            rise = height * sin(fraction * pi) * (0.6 + rng.random() * 0.4)
            points.append((x + length * fraction, y - rise))
        points.append((x + length, y))
        for start, end in zip(points, points[1:]):
            warm = min(1, max(0, (start[0] - 160) / 520))
            base = mix(0xFF986C, 0xA16D86, warm)
            ridge = mix(0xFFD986, 0xFFBA81, warm)
            middle = mix(0xFFB273, 0xE07C7B, warm)
            model.quad(start, end, (end[0], y), (start[0], y), (middle, middle, base, base))
            model.quad(start, end, (end[0] + 5, end[1] + 2), (start[0] + 5, start[1] + 2), ridge)
        for _ in range(6):
            left = x + rng.uniform(-0.27, 0.95) * length
            span = length * rng.uniform(0.08, 0.54)
            level = y + rng.uniform(-3, 9)
            model.triangle(
                (left, level),
                (left + span, level - 1),
                (left + span * 0.54, level + rng.uniform(1, 3)),
                0xFFBE88,
            )
    return model


def mountains():
    model = Mesh()
    rng = Random(4452)
    for layer, (peaks, light, dark, haze) in enumerate(
        [
            (
                [
                    (-100, 195),
                    (15, 122),
                    (128, 257),
                    (220, 275),
                    (351, 197),
                    (470, 254),
                    (732, 169),
                    (828, 236),
                    (982, 121),
                    (1060, 203),
                ],
                0xCF8588,
                0x885F83,
                0xF9AA84,
            ),
            (
                [
                    (-120, 239),
                    (60, 220),
                    (217, 313),
                    (314, 268),
                    (544, 300),
                    (642, 237),
                    (707, 256),
                    (834, 185),
                    (912, 266),
                    (1060, 192),
                ],
                0xA07081,
                0x55567A,
                0xE59177,
            ),
            (
                [
                    (-95, 197),
                    (43, 262),
                    (159, 309),
                    (305, 299),
                    (560, 278),
                    (703, 302),
                    (825, 254),
                    (996, 210),
                    (1084, 230),
                ],
                0x675875,
                0x303D64,
                0xAE7581,
            ),
        ]
    ):
        ridge = []
        for (x0, y0), (x1, y1) in zip(peaks, peaks[1:]):
            segments = max(3, (x1 - x0) // 16)
            for index in range(segments):
                fraction = index / segments
                ridge.append((x0 + fraction * (x1 - x0), y0 + fraction * (y1 - y0) + rng.uniform(-9, 6)))
        # Alternate the lit and shaded faces of a ridge. At the coast the
        # saturated colors dissolve into a layer of warm atmospheric haze.
        bottoms = []
        for x, y in ridge:
            extent = HORIZON - y
            offset = 0.48 * extent * (1 if x < SUN[0] else -1)
            bottoms.append((x + offset, HORIZON + 6))
        for index, (left, right) in enumerate(zip(ridge, ridge[1:])):
            warm = exp(-(((left[0] - SUN[0]) / 125) ** 2))
            towards = 1 if left[0] > SUN[0] else -1
            slope = (left[1] - right[1]) * towards
            paint = mix(light, 0xFFB17C, warm)
            shade = mix(dark, 0xD67D7A, warm)
            lit = mix(shade, paint, 0.29 + slope / 27)
            base = mix(haze, 0xFFD28B, warm * 0.5)
            foot = bottoms[index]
            next_foot = bottoms[index + 1]
            model.quad(left, right, next_foot, foot, (lit, lit, base, base))
            factor = rng.uniform(0.28, 0.74)
            tip = (
                right[0] + factor * (next_foot[0] - right[0]) - towards * 5,
                right[1] + factor * (next_foot[1] - right[1]),
            )
            model.triangle(left, right, tip, (lit, mix(lit, shade, 0.3), mix(lit, base, factor)))
            if layer == 0 and min(left[1], right[1]) < 225:
                snow = mix(0xFFC394, 0xFFF0BE, 0.4 + slope / 32)
                low = (left[0] + 0.19 * (foot[0] - left[0]), max(left[1], right[1]) + rng.uniform(4, 17))
                model.triangle(left, right, low, (snow, snow, mix(paint, snow, 0.3)))
    return model


def water():
    model = Mesh()
    rng = Random(145)
    stops = [
        (HORIZON, 0xFFD59B),
        (336, 0xEA9484),
        (383, 0x736585),
        (438, 0x2A6079),
        (499, 0x164464),
        (540, 0x112E51),
    ]
    for (top, upper), (bottom, lower) in zip(stops, stops[1:]):
        strip(model, 0, top, 960, bottom, upper, lower)
    for _ in range(620):
        y = rng.uniform(HORIZON, 540)
        x = rng.uniform(0, 960)
        depth = (y - HORIZON) / 225
        width = rng.uniform(3, 18 + 62 * depth)
        color = mix(
            gradient(stops, y), 0x83B9BD if rng.random() > 0.4 else 0x101A45, rng.uniform(0.11, 0.36)
        )
        model.triangle((x - width, y), (x + width, y), (x, y + 0.6 + depth * 2.9), color)
    for _ in range(420):
        y = rng.uniform(HORIZON, 540)
        depth = (y - HORIZON) / 225
        x = rng.gauss(SUN[0], 26 + 17 * depth)
        width = rng.uniform(2, 25 + 30 * depth)
        glint = mix(0xFFFFB8, 0xFF8A52, min(1, abs(x - SUN[0]) / 67 + 0.4 * depth))
        model.quad(
            (x - width, y),
            (x + width * 0.7, y - 0.4),
            (x + width, y + 1),
            (x - width * 0.32, y + rng.uniform(0.8, 2.5)),
            glint,
        )
    return model


def pine(model, x, y, height, color):
    for layer in range(3):
        width = height * (0.096 + layer * 0.048)
        lower = y - height * (0.57 - 0.27 * layer)
        model.triangle(
            (x, y - height + layer * 0.21 * height), (x + width, lower), (x - width, lower), color
        )


def island(model, rng, x, y, width, height, paint, trees):
    oval(model, x, y + 2, width * 0.54, height * 0.18, 0xBA8F97, 0x5A5B76)
    oval(model, x, y, width * 0.5, height * 0.14, 0xFFE4B4, 0x83C8C9)
    ridge = []
    for step in range(16):
        left = x - width / 2 + step / 15 * width
        right = left + width / 15
        high = height * sin(step * pi / 15) * rng.uniform(0.69, 1)
        foot = y + rng.uniform(-0.04, 0.07) * height
        high_point = (left, y - high)
        if ridge:
            model.quad(ridge[-1], high_point, (left, y), (left - width / 15, y), paint)
        ridge.append(high_point)
        model.triangle(
            (left - width / 24, foot),
            high_point,
            (right, foot),
            mix(paint, 0xFFAF83, rng.uniform(0.02, 0.17)),
        )
        if trees and step > 0:
            pine(model, left, y - high * 0.72, height * rng.uniform(0.3, 0.81), paint)
    for _ in range(14):
        left = rng.uniform(x - width * 0.4, x + width * 0.4)
        level = y + rng.uniform(0.08, 0.3) * height
        model.triangle(
            (left, level), (left + rng.uniform(5, width / 3), level), (left + 4, level + 1.5), paint
        )


def shoreline():
    model = Mesh()
    rng = Random(119)
    for values in [
        (22, 324, 224, 22, 0x59476B),
        (674, 329, 217, 22, 0x6F5471),
        (997, 355, 366, 59, 0x3D405D),
        (265, 356, 68, 13, 0x764B60),
        (56, 377, 154, 32, 0x403655),
        (609, 426, 103, 21, 0x363350),
    ]:
        island(model, rng, *values, True)
    island(model, rng, 860, 410, 272, 64, 0x242C4B, True)
    lighthouse(model, 850, 366)
    return model


def headlands():
    model = Mesh()
    rng = Random(175)
    for side in [-1, 1]:
        for index in range(40):
            x = 480 + side * (552 - index * 8)
            y = 407 + index * 4 + rng.uniform(0, 38)
            model.triangle((x, y), (x + 90 * side, 565), (x - 140 * side, 565), 0x141F39)
            pine(model, x, y + 10, rng.uniform(34, 118), 0x15223C)
    return model


def lighthouse(model, x, y):
    for index in range(5):
        color = 0xFFF3D5 if index % 2 == 0 else 0xE45A39
        lower = 15 - 1.25 * index
        upper = lower - 1.25
        level = y - index * 18
        for side in [-1, 1]:
            paint = color if side == -1 else mix(color, 0x1F254C, 0.6)
            model.quad(
                (x - 2, level),
                (x + side * lower, level),
                (x + side * upper, level - 18),
                (x - 2, level - 18),
                paint,
            )
        if index % 2 == 0:
            strip(model, x - 6, level - 15, x - 3, level - 9, 0x2B2A48, 0x2B2A48)
    strip(model, x - 14, y - 95, x + 14, y - 90, 0x242640, 0x20233B)
    strip(model, x - 8, y - 107, x + 8, y - 95, 0xFFFCD6, 0xFFA92F)
    model.triangle((x - 14, y - 107), (x, y - 120), (x + 14, y - 107), 0x30283F)
    model.triangle((x - 7, y - 101), (x - 91, y - 100), (x - 6, y - 102), 0xFFFFDE)


def birds():
    model = Mesh()
    for x, y, span in [
        (96, 136, 13),
        (65, 117, 9),
        (40, 145, 7),
        (770, 103, 8),
        (804, 123, 12),
        (830, 97, 6),
    ]:
        for side in (-1, 1):
            mid = x + side * span * 0.38
            model.quad(
                (x, y),
                (mid, y - span * 0.41),
                (x + side * span, y - span * 0.3),
                (mid, y - span * 0.23),
                0x322949,
            )
    return model
