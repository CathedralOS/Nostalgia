"""Overlook. Build an original read-only XDVDFS scene for the Xbox 360 probe."""

import argparse
from math import cos, sin, tau
from pathlib import Path
from random import Random
import struct

from .disc import guest, mount

WIDTH, HEIGHT = 960, 540
HORIZON = 331


def shade(first, last, ratio):
    return sum(
        round(((first >> shift) & 255) * (1 - ratio) + ((last >> shift) & 255) * ratio) << shift
        for shift in (0, 8, 16)
    )


class Landscape:
    def __init__(self):
        self.vertices = bytearray()
        self.random = Random(458)

    def triangle(self, first, second, third, color):
        for point in (first, second, third):
            self.vertices.extend(
                struct.pack(">fffI", *point[:2], 0, 0xFF000000 | (point[2] if len(point) == 3 else color))
            )

    def band(self, left, top, right, bottom, color, end=None):
        last = color if end is None else end
        self.triangle((left, top), (right, top), (left, bottom, last), color)
        self.triangle((right, top), (left, bottom, last), (right, bottom, last), color)

    def disc(self, center, level, radius, color, edge):
        def point(index):
            phase = index * tau / 100
            return (center + cos(phase) * radius, level + sin(phase) * radius, edge)

        for index in range(100):
            self.triangle((center, level), point(index), point(index + 1), color)

    def sky(self):
        self.band(0, 0, WIDTH, 180, 0x080F34, 0x684794)
        self.band(0, 180, WIDTH, HORIZON, 0x684794, 0xFF946F)
        for _ in range(420):
            across = self.random.uniform(0, WIDTH)
            height = self.random.random() ** 1.55 * 230
            size = self.random.uniform(0.4, 1.7)
            self.band(
                across,
                height,
                across + size,
                height + size,
                shade(0x62559C, 0xFFE9E8, self.random.random()),
            )
        for across, height in [(88, 64), (343, 53), (551, 147), (704, 85), (852, 100), (411, 101)]:
            self.band(across - 3, height, across + 4, height + 1, 0xFFEEFF)
            self.band(across, height - 4, across + 1, height + 5, 0xFFEEFF)
        self.disc(628, 208, 83, 0xFFFAAD, 0xFFB18A)
        for index in range(7):
            level = 219 + index * 10
            self.band(538, level, 720, level + 1 + index * 0.63, shade(0xA66296, 0xF0847B, index / 8))
        for _ in range(47):
            across = self.random.uniform(0, WIDTH)
            level = self.random.uniform(174, 275)
            span = self.random.uniform(25, 155)
            self.triangle(
                (across, level),
                (across + span, level),
                (across + span * 0.71, level - self.random.uniform(0.6, 4)),
                shade(0xCC739F, 0xFF9B81, (level - 174) / 101),
            )

    def ridge(self, level, variation, top, base, offset):
        height = level
        for across in range(0, WIDTH, 12):
            next_height = level + variation * (
                0.42 * sin(across / 47 + offset)
                + 0.32 * sin(across / 119 + offset)
                + self.random.uniform(-0.22, 0.22)
            )
            next_height += max(0, 1 - abs(across - 620) / 260) * variation * 0.8
            right = min(HORIZON, next_height)
            color = shade(top, base, self.random.random() * 0.21)
            self.triangle((across, height), (across + 12, right), (across, HORIZON, base), color)
            self.triangle(
                (across + 12, right), (across, HORIZON, base), (across + 12, HORIZON, base), color
            )
            height = right

    def lake(self):
        self.band(0, HORIZON, WIDTH, HEIGHT, 0xF89A8A, 0x392D70)
        for index in range(950):
            level = self.random.uniform(HORIZON, HEIGHT)
            distance = (level - HORIZON) / (HEIGHT - HORIZON)
            across = self.random.uniform(0, WIDTH)
            width = self.random.uniform(2, 20 + 78 * distance)
            color = shade(0xDF769C, 0x42367A, distance)
            if abs(across + width * 0.5 - 628) < self.random.uniform(12, 90):
                color = shade(0xFFE4A0, 0xFF8793, distance)
            self.band(across, level, across + width, level + self.random.uniform(0.5, 2.6), color)
        self.triangle((960, 304), (563, 390), (960, 390), 0x33235B)
        self.triangle((960, 450), (720, 446), (960, 343), 0x211740)

    def pine(self, across, ground, height, color):
        self.band(across - height * 0.018, ground - height * 0.74, across + height * 0.018, ground, color)
        for layer in range(5):
            start = ground - height + height * 0.125 * layer
            width = height * (0.061 + 0.026 * layer)
            self.triangle(
                (across, start),
                (across - width, start + height * 0.28),
                (across + width, start + height * 0.28),
                color,
            )

    def lookout(self):
        dark = 0x100E2B
        self.triangle((0, 335), (0, 540), (717, 540), dark)
        self.band(0, 475, 365, 540, dark)
        for across in range(0, 420, 8):
            ground = 347 + across * 0.285
            self.pine(across, ground, self.random.uniform(19, 73), dark)
        for across in range(574, 972, 7):
            self.pine(across, 391 - (across - 564) * 0.211, self.random.uniform(9, 43), 0x33235B)
        for across in range(762, 980, 9):
            self.pine(across, 447 - (across - 720) * 0.42, self.random.uniform(15, 84), 0x211740)
        self.triangle((680, 540), (960, 418), (960, 540), 0x090C24)
        for across in range(717, 960, 10):
            self.pine(across, 542 - (across - 680) * 0.43, self.random.uniform(18, 59), 0x090C24)
        for across, level, span in [
            (473, 190, 10),
            (447, 179, 8),
            (494, 176, 7),
            (510, 166, 5),
            (426, 174, 4),
        ]:
            for side in (-1, 1):
                self.triangle(
                    (across, level),
                    (across + side * span, level - span * 0.45),
                    (across + side * span * 0.32, level - span * 0.4),
                    0x392256,
                )
        for across, height in [
            (2, 393),
            (65, 276),
            (126, 195),
            (910, 229),
            (955, 319),
            (848, 153),
            (818, 98),
        ]:
            self.pine(across, 564, height, 0x090C24)
        for left in (257, 349):
            self.band(left, 285, left + 10, 460, dark)
        for level in (300, 355, 410):
            self.band(257, level, 359, level + 6, dark)
            self.triangle((257, level), (269, level), (359, level + 55), dark)
            self.triangle((359, level), (347, level), (257, level + 55), dark)
        self.band(224, 280, 392, 292, dark)
        self.band(243, 229, 372, 280, dark)
        self.triangle((219, 231), (396, 231), (306, 193), dark)
        for index in range(6):
            left = 251 + index * 19.6
            self.band(left, 237, left + 15, 267, 0xFF804E, 0xFFE99D)
        self.band(313, 255, 324, 267, dark)
        self.band(315, 248, 322, 256, dark)
        self.band(275, 144, 279, 215, dark)
        self.band(262, 164, 292, 167, dark)
        self.disc(277, 144, 5, 0xFFDF9B, 0xFB4156)
        self.band(224, 264, 392, 267, dark)
        for across in range(224, 393, 14):
            self.band(across, 264, across + 2, 280, dark)


def build(path):
    scene = Landscape()
    scene.sky()
    scene.ridge(242, 66, 0x9F5286, 0xB86792, 1)
    scene.ridge(279, 48, 0x653A79, 0x754885, 4)
    scene.ridge(303, 39, 0x412865, 0x4B326F, 5)
    scene.lake()
    scene.lookout()
    length = len(scene.vertices)
    program = guest(render=True, create=True, width=WIDTH, height=HEIGHT, size=length)
    mount(path, program, vertices=scene.vertices)
    print(f"{path}: {length // 48:,} triangles, {length:,} vertex bytes on disc")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    if args.image.exists():
        parser.error("choose a new path")
    build(args.image)
