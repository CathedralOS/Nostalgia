"""Four quadrants for the two solar wings, gold insulation, metal and lens."""

import numpy as np

from .maps import rgba, noise

SOLAR, FOIL, WHITE, GLASS = range(4)


def corners(material):
    left = (material % 2) * 0.5
    top = (material // 2) * 0.5
    return [
        (left + 0.005 + 0.49 * across, top + 0.005 + 0.49 * down)
        for across, down in ((0, 0), (1, 0), (1, 1), (0, 1))
    ]


def atlas():
    rng = np.random.default_rng(3600)
    row, column = np.mgrid[:256, :256]
    horizontal, vertical = column / 256, row / 256
    tiles = np.ones((512, 512, 3))
    gloss = np.sin(6 * horizontal + 3 * vertical) ** 2
    solar = np.zeros((256, 256, 3)) + np.array([24, 51, 119])
    solar += gloss[..., None] * np.array([6, 44, 78])
    solar += rng.uniform(-0.12, 0.14, (8, 8))[row // 32, column // 32, None] * solar
    solar[column % 8 == 0] += [17, 34, 35]
    solar[(column % 32 <= 1) | (row % 32 <= 1)] = [106, 176, 220]
    solar[(column % 32 == 31) | (row % 32 == 31)] = [15, 23, 58]
    solar[(column % 128 <= 1) | (row % 128 <= 1)] = [249, 178, 92]
    tiles[:256, :256] = solar
    ridges = np.abs(noise(rng, horizontal, vertical, 14))
    crinkle = noise(rng, horizontal, vertical, 48) * 0.3
    foil = np.clip(np.gradient(ridges + crinkle, axis=1) * 3, -1, 1)
    tiles[:256, 256:] = np.array([230, 141, 44]) + foil[..., None] * [60, 81, 56]
    tiles[256:, :256] = np.array([240, 242, 242]) + rng.uniform(-8, 8, (256, 256, 1))
    radius = np.hypot(horizontal - 0.5, vertical - 0.5)
    reflection = np.exp(-14 * (vertical + horizontal * 0.62 - 0.54) ** 2)
    glass = np.array([4, 10, 28]) + np.exp(-(((radius - 0.42) * 30) ** 2))[..., None] * [4, 86, 124]
    glass += reflection[..., None] * [24, 60, 100]
    glass += np.exp(-(((radius - 0.21) * 33) ** 2))[..., None] * [76, 30, 70]
    glass += np.exp(-300 * ((horizontal - 0.32) ** 2 + (vertical - 0.31) ** 2))[..., None] * [140, 175, 183]
    tiles[256:, 256:] = glass
    return rgba(tiles)
