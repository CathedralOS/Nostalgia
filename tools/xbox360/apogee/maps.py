"""Procedural material maps for a fictional coastal planet and its star field."""

import numpy as np


def rgba(colors):
    height, width, _ = colors.shape
    data = np.empty((height, width, 4), dtype=np.uint8)
    data[:, :, :3] = np.clip(colors, 0, 255)
    data[:, :, 3] = 255
    return data.tobytes(), width, height


def noise(rng, across, down, scale):
    """Smooth lattice noise with wrapping in both texture axes."""
    field = rng.standard_normal((scale, scale), dtype=np.float32)
    horizontal, vertical = across * scale, down * scale
    left, top = np.floor(horizontal).astype(int), np.floor(vertical).astype(int)
    offset, rise = horizontal - left, vertical - top
    offset = offset * offset * (3 - 2 * offset)
    rise = rise * rise * (3 - 2 * rise)

    def band(row):
        return (
            field[row % scale, left % scale] * (1 - offset)
            + field[row % scale, (left + 1) % scale] * offset
        )

    return band(top) * (1 - rise) + band(top + 1) * rise


def terrain(rng, across, down, frequency=4, layers=7, decay=0.59):
    return sum(noise(rng, across, down, frequency << octave) * decay**octave for octave in range(layers))


def mix(base, top, fraction):
    weight = np.clip(fraction, 0, 1)[..., None]
    return base * (1 - weight) + np.asarray(top) * weight


def planet():
    rng = np.random.default_rng(360)
    vertical, horizontal = np.mgrid[0:640, 0:1024]
    across, down = horizontal / 1024, vertical / 640
    warp = terrain(rng, across, down, 6, 4)
    height = terrain(rng, across + 0.039 * warp, down, 6, 8, 0.63)
    coast = height - 0.38
    clouds = terrain(rng, across + 0.045 * warp, down * 2 + 0.055 * warp, 7, 8, 0.65)
    detail = terrain(rng, across, down, 70, 4)
    ocean = mix((8, 40, 92), (15, 97, 153), 0.85 + coast * 0.65 + detail * 0.06)
    ocean = mix(ocean, (44, 195, 207), 1 + coast * 3.5)
    rock = mix((41, 99, 80), (205, 166, 108), 0.18 + 0.5 * height + detail * 0.18)
    rock = mix(rock, (255, 216, 148), 1 - coast * 12)
    slope = np.clip(np.gradient(height, axis=1) * 1.8, -0.6, 0.55)
    rock *= 1 + slope[..., None]
    ground = mix(ocean, rock, coast * 35 + 0.5)
    coverage = np.clip((clouds - 0.51) * 0.96, 0, 1)
    shadow = np.roll(coverage, (4, 3), axis=(0, 1))
    ground *= 1 - 0.45 * shadow[..., None]
    ground = mix(ground, (216, 235, 252), coverage)
    ground = mix(ground, (255, 255, 251), (clouds - 1.38) * 1.6)
    return rgba(ground)


def space():
    rng = np.random.default_rng(121)
    row, column = np.mgrid[0:512, 0:896]
    across, down = column / 896, row / 512
    cloud = terrain(rng, across, down, 5, 7)
    trail = across + 0.57 * down - 0.48 + cloud * 0.075
    haze = np.exp(-22 * trail**2)
    sky = mix((3, 6, 19), (22, 46, 78), haze * (0.63 + cloud * 0.26))
    sky += np.array([21, 10, 26]) * ((cloud + 1.45) * haze * 0.39)[..., None]
    for _ in range(2500):
        left, top = rng.integers(3, 893), rng.integers(3, 509)
        power = 20 + rng.random() ** 5 * 245
        tint = np.array([1.0, 0.87, 0.64]) if rng.random() < 0.25 else np.array([0.73, 0.9, 1.0])
        sky[top, left] += tint * power
        if power > 195:
            sky[top - 1 : top + 2, left] += tint * 0.12 * power
            sky[top, left - 1 : left + 2] += tint * 0.12 * power
    return rgba(sky)
