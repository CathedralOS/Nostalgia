"""Build Apogee, an original Xenos shader and texture workload."""

import argparse
from math import sin, cos, tau
from pathlib import Path

from ..copperwing.guest import VIDEO_IMPORTS
from ..xenos.assemble import Pipeline, alu, assemble, fetch, move, sample, switch_pixel
from ..xenos.resolve import Resolve, ALTERNATE, IMPORTS
from ..xex import pack_guest
from . import atlas, maps, satellite, world


def programs(scene, lit):
    stride = 16 if lit else 12
    inputs = [fetch(index + 1, stride, 4 * index) for index in range(stride // 4)]
    position = [alu("dp4", "o62", "r1", f"c{index}", mask=1 << index) for index in range(4)]
    if lit:
        # Transform the lighting into object space on the guest constant path.
        shading = [
            alu("dp3", "r5", "r4", "c4", saturate=True),
            alu("mad", "r6", "r5", "c5", "c6"),
            alu("mul", "o1", "r6", "r3"),
            move("o0", "r2"),
        ]
    else:
        shading = [alu("add", "o0", "r2", "c4"), move("o1", "r3")]
    scene.upload(assemble([inputs, position, shading], parameters=2), immediate=True)
    fragment = [
        alu("mul", "r3", "r0.zzzz", "c0"),
        alu("mad", "r4", "r0.wwww", "c1", "r3"),
        alu("mad", "o0", "r2", "r1", "r4", saturate=True),
    ]
    if isinstance(scene, Resolve):
        fragment[-1] = alu("mad", "r5", "r2", "r1", "r4", saturate=True)
        shader = switch_pixel([[sample(2)], fragment], "r5", "r5.zyxw", ALTERNATE)
    else:
        shader = assemble([[sample(2)], fragment], pixel=True)
    scene.upload(shader, pixel=True)


def satellite_pose(phase):
    yaw = -0.58 + 0.47 * sin(phase)
    pitch = 0.27 + 0.24 * cos(phase)
    roll = 0.25 + 0.235 * sin(phase - 0.28)
    distance = 11.6 + 0.65 * sin(phase - 0.7)
    focal = 1.86

    def rotate(horizontal, vertical, forward):
        horizontal, forward = (
            cos(yaw) * horizontal + sin(yaw) * forward,
            -sin(yaw) * horizontal + cos(yaw) * forward,
        )
        vertical, forward = (
            cos(pitch) * vertical - sin(pitch) * forward,
            sin(pitch) * vertical + cos(pitch) * forward,
        )
        return (
            cos(roll) * horizontal - sin(roll) * vertical,
            sin(roll) * horizontal + cos(roll) * vertical,
            forward,
        )

    axes = [rotate(1, 0, 0), rotate(0, 1, 0), rotate(0, 0, 1)]
    # Slightly track the center of the two wing tips to compensate for
    # foreshortening. Keep the entire vehicle inside the visible frame.
    corners = [rotate(side, edge, 0) for side in (-4.7, 4.7) for edge in (-0.89, 0.89)]
    projected = [
        (focal * across / (distance - forward), focal * rise / (distance - forward))
        for across, rise, forward in corners
    ]
    horizontal, vertical = zip(*projected)
    center = 0.01 + 0.025 * cos(phase) - 0.47 * (min(horizontal) + max(horizontal))
    rise = 0.018 + 0.028 * sin(phase * 2 + 0.17) - 0.46 * (min(vertical) + max(vertical))
    columns = [
        (
            2 * (focal * horizontal - center * forward) / world.WIDTH,
            2 * (focal * vertical - rise * forward),
            -forward,
            -forward,
        )
        for horizontal, vertical, forward in axes
    ]
    columns.append((2 * center * distance / world.WIDTH, 2 * rise * distance, distance - 1, distance))
    projection = [value for row in zip(*columns) for value in row]
    light = [
        -0.63 * horizontal + 0.52 * vertical + 0.575 * forward for horizontal, vertical, forward in axes
    ]
    return (*projection, *light, 0, 1.04, 0.83, 0.67, 0, 0.34, 0.445, 0.58, 1)


def build(width, frames, *, resolve=False):
    scene = (Resolve if resolve else Pipeline)(width, width * 9 // 16, frames)
    phases = [index * tau / frames for index in range(frames)]
    scene.commands.extend([0x2200, 0x16])
    # Draw front to back so the early depth test avoids hidden texture reads.
    programs(scene, True)
    scene.constants([satellite_pose(phase) for phase in phases])
    scene.constants([(0.14, 0.72, 1, 0, 1, 0.2, 0.1, 0)] * frames, pixel=True)
    scene.bind(*atlas.atlas())
    scene.draw(*satellite.mesh())

    programs(scene, False)
    view = (2 / world.WIDTH, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
    scene.constants([(0.16, 0.57, 1.02, 0, 1.09, 0.56, 0.235, 0)] * frames, pixel=True)
    scene.constants([(*view, 0.078 * sin(phase), 0.018 * cos(phase), 0, 0) for phase in phases])
    scene.bind(*maps.planet())
    scene.draw(*world.globe())
    scene.constants([(*view, 0.008 * cos(phase), 0.003 * sin(phase), 0, 0) for phase in phases])
    scene.bind(*maps.space())
    scene.draw(*world.sky())
    if resolve:
        return pack_guest(scene.finish(), imports=IMPORTS)
    return pack_guest(scene.link(), imports=VIDEO_IMPORTS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--width", type=int, choices=(480, 640, 960, 1280, 1920), default=960)
    parser.add_argument("--frames", type=int, choices=range(2, 361), metavar="2..360", default=120)
    parser.add_argument(
        "--resolve",
        action="store_true",
        help="use eDRAM and a guest-allocated tiled texture up to 1280 pixels wide",
    )
    args = parser.parse_args()
    if args.resolve and args.width > 1280:
        parser.error("the resolve variant fits up to 1280 pixels wide")
    data = build(args.width, args.frames, resolve=args.resolve)
    args.output.write_bytes(data)
    print(f"{args.output}  {len(data):,} bytes, {args.width}x{args.width * 9 // 16}, {args.frames} frames")
