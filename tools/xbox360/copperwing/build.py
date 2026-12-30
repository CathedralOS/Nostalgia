"""Build Copperwing, a looping floatplane flight for the Nostalgia XEX probe."""

import argparse
from math import cos, pi, sin
from pathlib import Path
import sys

from aircraft import airframe, propeller
import bay
from guest import Scene, VIDEO_IMPORTS

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from xex import pack_guest


def projection(phase, scale, spin=0):
    """Three homogeneous rows. The guest multiplies each vertex and divides by depth."""
    yaw = 0.65 + 0.18 * sin(phase)
    bank = 0.095 + 0.23 * sin(phase + 0.6)
    pitch = 0.045 + 0.07 * sin(phase * 2)
    elevation = 0.16
    center_x = 478 + 34 * sin(phase)
    center_y = 255 + 20 * sin(phase * 2 + 0.3)

    def project(horizontal, vertical, lateral):
        vertical, lateral = (
            cos(spin) * vertical - sin(spin) * lateral,
            sin(spin) * vertical + cos(spin) * lateral,
        )
        vertical, lateral = (
            cos(bank) * vertical + sin(bank) * lateral,
            -sin(bank) * vertical + cos(bank) * lateral,
        )
        horizontal, vertical = (
            cos(pitch) * horizontal + sin(pitch) * vertical,
            -sin(pitch) * horizontal + cos(pitch) * vertical,
        )
        across = horizontal * cos(yaw) - lateral * sin(yaw)
        forward = horizontal * sin(yaw) + lateral * cos(yaw)
        rise = vertical * cos(elevation) + forward * sin(elevation)
        depth = forward * cos(elevation) - vertical * sin(elevation)
        return (
            scale * (1020 * across + center_x * depth),
            scale * (-1020 * rise + center_y * depth),
            depth,
        )

    columns = [
        project(1, 0, 0),
        project(0, 1, 0),
        project(0, 0, 1),
        (center_x * 16 * scale, center_y * 16 * scale, 16),
    ]
    return [element for row in zip(*columns) for element in row]


def build(width=960, frames=180, ring=True):
    scene = Scene(width, width * 9 // 16, frames)
    phases = [2 * pi * frame / frames for frame in range(frames)]
    scale = width / 960
    scene.add(bay.sky())
    scene.add(bay.clouds(), shifts=[(21 * sin(phase), 2 * cos(phase)) for phase in phases])
    scene.add(bay.mountains(), shifts=[(7 * sin(phase), 0) for phase in phases])
    scene.add(bay.water())
    scene.add(bay.shoreline(), shifts=[(15 * sin(phase), 2 * sin(phase * 2)) for phase in phases])
    scene.add(bay.headlands(), shifts=[(37 * sin(phase), 10 * cos(phase)) for phase in phases])
    scene.add(bay.birds(), shifts=[(25 * cos(phase), 11 * sin(phase * 2)) for phase in phases])
    scene.add(airframe(), [projection(phase, scale) for phase in phases])
    scene.add(propeller(), [projection(phase, scale, 0.42 + phase * 16) for phase in phases])
    return pack_guest(scene.link(ring), imports=VIDEO_IMPORTS if ring else ())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--width", type=int, choices=[640, 960, 1280, 1920], default=960)
    parser.add_argument("--frames", type=int, choices=range(1, 601), metavar="1..600", default=180)
    parser.add_argument(
        "--direct", action="store_true", help="use the sc reference path instead of the GPU ring"
    )
    options = parser.parse_args()
    options.output.write_bytes(build(options.width, options.frames, ring=not options.direct))
