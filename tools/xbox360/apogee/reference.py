"""Validate three full frames in double precision from the original mesh and linear texels.

This check never reads the PM4, GPU instructions, tiled bytes or the guest's
computed vertices. It solves barycentric coordinates for all covered pixels
in batches, then selects the nearest surface by sorting the depth samples.
"""

from math import cos, sin, tau
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np

from . import atlas, maps, satellite, world
from .build import build, satellite_pose

WIDTH, HEIGHT = 480, 270


def samples(vertices, indices):
    screen = vertices[:, :2] / vertices[:, 3:4]
    screen = np.rint((screen * [0.5, -0.5] + 0.5) * [WIDTH, HEIGHT] * 16) / 16
    corners = screen[indices]
    lower = np.maximum(np.ceil(corners.min(axis=1) - 0.5).astype(int), 0)
    upper = np.minimum(np.floor(corners.max(axis=1) - 0.5).astype(int) + 1, [WIDTH, HEIGHT])
    extents = np.maximum(upper - lower, 0)
    sizes = extents.prod(axis=1)
    faces = np.repeat(np.arange(len(indices)), sizes)
    offsets = np.arange(len(faces)) - np.repeat(sizes.cumsum() - sizes, sizes)
    row, column = np.divmod(offsets, extents[faces, 0])
    row += lower[faces, 1]
    column += lower[faces, 0]

    # Solve the two-dimensional system by determinants. Edge ties are
    # rare, and handled by the same tolerance as subpixel rounding.
    origin, second, third = corners[faces].transpose(1, 2, 0)
    side, other = second - origin, third - origin
    sample = np.array([column + 0.5, row + 0.5]) - origin

    def cross(first, last):
        return first[0] * last[1] - first[1] * last[0]

    determinant = cross(side, other)
    with np.errstate(divide="ignore", invalid="ignore"):
        along = cross(sample, other) / determinant
        across = cross(side, sample) / determinant
        weights = np.stack([1 - along - across, along, across], axis=1)
    inside = (weights >= -1e-10).all(axis=1) & (determinant != 0)
    weights = weights[inside]
    selected = vertices[indices[faces[inside]]]
    reciprocal = weights / selected[:, :, 3]
    depth = (reciprocal * selected[:, :, 2]).sum(axis=1)
    attributes = np.einsum("ij,ijk->ik", reciprocal, selected[:, :, 4:]) / reciprocal.sum(axis=1)[:, None]
    return (row * WIDTH + column)[inside], depth, attributes


def bilinear(texture, coordinates):
    height, width, _ = texture.shape
    scaled = np.clip(coordinates * [width, height] - 0.5, 0, [width - 1, height - 1])
    left, top = scaled.astype(int).T
    right, bottom = np.minimum(left + 1, width - 1), np.minimum(top + 1, height - 1)
    horizontal, vertical = (scaled - scaled.astype(int)).T
    upper = texture[top, left] * (1 - horizontal[:, None]) + texture[top, right] * horizontal[:, None]
    lower = texture[bottom, left] * (1 - horizontal[:, None]) + texture[bottom, right] * horizontal[:, None]
    return upper * (1 - vertical[:, None]) + lower * vertical[:, None]


def surface(model, texture, phase, name):
    mesh, triangles = model
    vertices = np.asarray(mesh, dtype=float)
    if name == "satellite":
        pose = np.asarray(satellite_pose(phase))
        vertices[:, :4] = vertices[:, :4] @ pose[:16].reshape(4, 4).T
        diffuse = np.clip(vertices[:, 12:15] @ pose[16:19], 0, 1)
        vertices[:, 8:11] *= diffuse[:, None] * pose[20:23] + pose[24:27]
        glow = np.array([[0.14, 0.72, 1], [1, 0.2, 0.1]])
    else:
        vertices[:, :2] *= [2 / world.WIDTH, 2]
        drift = (
            [0.078 * sin(phase), 0.018 * cos(phase)]
            if name == "planet"
            else [0.008 * cos(phase), 0.003 * sin(phase)]
        )
        vertices[:, 4:6] += drift
        glow = np.array([[0.16, 0.57, 1.02], [1.09, 0.56, 0.235]])
    slots, depth, attributes = samples(vertices, np.reshape(triangles, (-1, 3)))
    colors = bilinear(texture, attributes[:, :2]) * attributes[:, 4:7] + 255 * (attributes[:, 2:4] @ glow)
    return slots, depth, colors


def unpack(texture):
    data, width, height = texture
    return np.frombuffer(data, np.uint8).reshape(height, width, 4)[:, :, :3]


def compare(probe, guest):
    guest.write_bytes(build(WIDTH, 3))
    output = subprocess.check_output([probe, "--stream", "3", guest], timeout=240)
    header = f"P6\n{WIDTH} {HEIGHT}\n255\n".encode()
    layers = [
        (satellite.mesh(), unpack(atlas.atlas()), "satellite"),
        (world.globe(), unpack(maps.planet()), "planet"),
        (world.sky(), unpack(maps.space()), "sky"),
    ]
    for frame in range(3):
        start = frame * (len(header) + WIDTH * HEIGHT * 3)
        assert output[start : start + len(header)] == header
        pixels = np.frombuffer(output, np.uint8, WIDTH * HEIGHT * 3, start + len(header)).reshape(-1, 3)
        draws = [surface(mesh, texture, frame * tau / 3, name) for mesh, texture, name in layers]
        slots, depth, color = [np.concatenate(values) for values in zip(*draws)]
        # Stable ascending depth chooses the first primitive on equal Z.
        nearest = np.argsort(depth, kind="stable")
        addresses, first = np.unique(slots[nearest], return_index=True)
        expected = np.zeros_like(pixels, dtype=float)
        expected[addresses] = np.clip(np.floor(color[nearest[first]] + 0.5), 0, 255)
        error = np.abs(pixels - expected)
        different = (error.max(axis=1) > 2).sum()
        print(
            f"Frame {frame + 1}: {different}/{len(pixels)} pixels differ by over 2, mean channel error {error.mean():.5f}"
        )
        # Differences above two levels should be confined to a very small
        # fraction of the image, even near geometry edges and depth ties.
        if different > len(pixels) * 0.0006 or error.mean() > 0.05:
            raise AssertionError("Render diverged from the reference")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        compare(Path(sys.argv[1]).resolve(), Path(directory) / "apogee.xex")
