"""Differential test of a perspective quad, including two physical texture layouts."""

from pathlib import Path
import math
import subprocess
import sys
import tempfile

from ..xex import pack_guest
from ..copperwing.guest import VIDEO_IMPORTS
from .assemble import Pipeline, alu, assemble, fetch, move, sample, switch_pixel

WIDTH, HEIGHT = 79, 47
HEADER = f"P6\n{WIDTH} {HEIGHT}\n255\n".encode()
MATRIX = (1.5, 0, 0, 0.5, 0, 1, 0, 0, 0, 0, 1, 0, 0.5, 0, 0, 1.5)


def texel(column, row):
    return (column * 37 + row * 7) % 256, column * 4, row * 5, 255


def fixture(tiled, linear, clamp, fault=None, *, branch=None):
    scene = Pipeline(WIDTH, HEIGHT, 2)
    vertex = assemble(
        [
            [fetch(1, 6, 0), fetch(2, 6, 4, 2)],
            [alu("dp4", "o62", "r1", f"c{index}", mask=1 << index) for index in range(4)],
            [move("o0", "r2")],
        ]
    )
    pixel = assemble([[sample(2)], [alu("mad", "o0", "r2.zyxw", "c0", "c1", saturate=True)]], pixel=True)
    if branch is not None:
        pixel = switch_pixel(
            [[sample(2)], [alu("mad", "r4", "r2.zyxw", "c0", "c1", saturate=True)]], "r4", "r4.zyxw", 65
        )
    if fault == "opcode":
        pixel[-1] |= 31 << 24
    if fault == "address":
        vertex[3] |= 0xFFF
    if fault == "predicate":
        vertex[-2] |= 1 << 28
    scene.upload(vertex, immediate=not tiled)
    if fault != "missing":
        scene.upload(pixel, pixel=True, immediate=tiled)
    if branch is not None:
        scene.commands.extend([0x4902, int(branch) << 1])
    scene.constants([MATRIX] * 2)
    scene.constants(
        [(0.625, 0.75, 0.875, 1, 0.0625, 0.125, 0.25, 0), (0.25, 0.75, 1, 1, 0.125, 0.25, 0, 0)], pixel=True
    )
    data = bytes(component for row in range(48) for column in range(64) for component in texel(column, row))
    scene.bind(data, 64, 48, tiled=tiled, linear=linear, clamp=clamp)
    if fault == "texture":
        scene.commands[-5] |= 0xFFFFF000
    if fault == "pitch":
        scene.commands[-6] &= 0x803FFFFF
    scene.draw(
        [
            (-1, 1, 0.5, 1, -0.125, -0.123046875),
            (1, 2, 0.5, 1, 1.125, -0.123046875),
            (1, -2, 0.5, 1, 1.125, 1.126953125),
            (-1, -1, 0.5, 1, -0.125, 1.126953125),
        ],
        [0, 1, 2, 0, 2, 3],
    )
    if fault == "vertex":
        scene.commands[-6] = 18
    return pack_guest(scene.link(), imports=VIDEO_IMPORTS)


def reference(linear, clamp, frame):
    # After division the quad exactly covers the viewport. The clip w
    # doubles along the horizontal axis. Invert that mapping analytically.
    def address(index, extent):
        return max(0, min(index, extent - 1)) if clamp else index % extent

    scales, bias = ([(0.625, 0.75, 0.875), (0.0625, 0.125, 0.25)], [(0.25, 0.75, 1), (0.125, 0.25, 0)])[
        frame
    ]
    result = bytearray()
    for row in range(HEIGHT):
        down = (row + 0.5) / HEIGHT
        for column in range(WIDTH):
            projected = (column + 0.5) / WIDTH
            # The diagonal splits two planes. Above it the only bottom
            # corner is distant. Below it the only top corner is near.
            across = projected / (2 - projected)
            along = down / (2 - projected) if down <= projected else 1 - 2 * (1 - down) / (2 - projected)
            vertical = (along * 1.25 - 0.123046875) * 48 - 0.5 * linear
            horizontal = (across * 1.25 - 0.125) * 64 - 0.5 * linear
            left, top = math.floor(horizontal), math.floor(vertical)
            dx, dy = (horizontal - left) * linear, (vertical - top) * linear
            colors = [
                texel(address(left + step % 2, 64), address(top + step // 2, 48)) for step in range(4)
            ]
            weights = [(1 - dx) * (1 - dy), dx * (1 - dy), (1 - dx) * dy, dx * dy]
            for channel in range(3):
                value = sum(weight * color[2 - channel] for color, weight in zip(colors, weights))
                result.append(min(255, int(value * scales[channel] + 255 * bias[channel] + 0.5)))
    return bytes(result)


def verify(probe, folder):
    guest = folder / "quad.xex"
    capture = folder / "capture.ppm"
    for linear in (False, True):
        for clamp in (False, True):
            outputs = []
            for tiled in (False, True):
                guest.write_bytes(fixture(tiled, linear, clamp))
                run = subprocess.run([probe, "--stream", "2", guest], capture_output=True, timeout=60)
                if run.returncode:
                    subprocess.run([probe, "--capture", "1", guest, capture], check=True)
                    raise AssertionError(run.stderr)
                outputs.append(run.stdout)
            assert outputs[0] == outputs[1]
            for frame in range(2):
                expected = reference(linear, clamp, frame)
                start = frame * (len(HEADER) + len(expected))
                assert outputs[0][start : start + len(HEADER)] == HEADER
                actual = outputs[0][start + len(HEADER) : start + len(HEADER) + len(expected)]
                errors = [abs(first - second) for first, second in zip(actual, expected, strict=True)]
                print(
                    "linear",
                    linear,
                    "clamp",
                    clamp,
                    "frame",
                    frame,
                    "max error",
                    max(errors),
                    "different",
                    sum(bool(error) for error in errors),
                )
                assert max(errors) <= int(linear), (actual[:24], expected[:24])
    for branch in (False, True):
        guest.write_bytes(fixture(True, False, True, branch=branch))
        output = subprocess.check_output([probe, "--stream", "2", guest], timeout=45)
        expected = bytearray()
        for frame in range(2):
            colors = bytearray(reference(False, True, frame))
            if branch:
                colors[0::3], colors[2::3] = colors[2::3], colors[0::3]
            expected.extend(HEADER + colors)
        assert output == expected, branch
    print("Both boolean paths match, including call, return and jump")
    capture.write_bytes(b"unchanged")
    for fault in ("opcode", "address", "predicate", "missing", "texture", "pitch", "vertex"):
        guest.write_bytes(fixture(True, True, True, fault))
        result = subprocess.run([probe, "--capture", "1", guest, capture], capture_output=True, timeout=30)
        reason = "texture" if fault in ("texture", "pitch") else "vertex" if fault == "vertex" else "shader"
        assert result.returncode == 15 and f"invalid {reason}".encode() in result.stdout, (fault, result)
        assert capture.read_bytes() == b"unchanged"
    print("Both layouts match, seven failure paths preserved the output")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporary:
        verify(Path(sys.argv[1]).resolve(), Path(temporary))
