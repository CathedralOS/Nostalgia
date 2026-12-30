"""Guest-managed memory and an explicit Xenos color resolve."""

import struct

from ..copperwing.guest import COMMANDS, ENTRY, SCANOUT, VIDEO_IMPORTS, d_form
from .assemble import Pipeline, texture_address

ALLOCATE = (0xB9, 0x1A60, 0x1A70)
PHYSICAL = (0xBE, 0x1A64, 0x1A80)
IMPORTS = [*VIDEO_IMPORTS, ALLOCATE, PHYSICAL]
ALTERNATE = 29


class Resolve(Pipeline):
    def __init__(self, width, height, frames):
        super().__init__(width, height, frames)
        self.pitch = (width + 31) & ~31
        self.size = self.pitch * ((height + 31) & ~31) * 4
        if SCANOUT + width * height * 4 + self.size + 0x20000 > 0x1000000:
            raise ValueError("resolve and primary exceed the probe's 16 MiB window")
        self.commands.extend([0x2001, 7, 0x2208, 4, 0x4900, 0])
        self.boolean = COMMANDS + 4 * (len(self.commands) - 1)
        # Store the boolean bank as a word in the per-pose table.
        for index, row in enumerate(self.transforms):
            row.extend((float(2 * index >= frames), 0, 0, 0))

    def finish(self):
        corners = self.append(struct.pack(">6f", 0, 0, self.width, 0, 0, self.height))
        self.commands.extend([0x14800, corners | 3, 24 | 2, 0x2208, 6, 0x32318, 0])
        self.destination = COMMANDS + len(self.commands) * 4
        self.commands.extend([0, self.pitch | self.height << 16, 6 << 7, 0xC0003600, 0x30088])
        return self.link()

    def start_ring(self):
        super().start_ring()
        code = self.code
        code.emit(
            d_form(14, 3, 0, 0),
            d_form(15, 4, 0, self.size >> 16),
            d_form(24, 4, 4, self.size & 65535),
            d_form(14, 5, 0, 4),
        )
        code.emit(0x48000001 | (ALLOCATE[2] - ENTRY - 4 * len(code.data)))
        code.emit(d_form(14, 21, 3, 0))
        code.emit(0x48000001 | (PHYSICAL[2] - ENTRY - 4 * len(code.data)))
        code.emit(d_form(36, 3, 8, self.destination))

    def queue_frame(self):
        code = self.code
        code.emit(d_form(32, 19, 14, 0), d_form(36, 19, 8, self.boolean))
        super().queue_frame()
        # Load the previous result before submitting another frame. Compare
        # both layouts on the guest CPU and stop on any inconsistent word.
        for column, line in [(0, 0), (79, 15), (80, 16), (self.width - 1, self.height - 1)]:
            offset = texture_address(column, line, self.pitch) * 4
            code.pointer(22, SCANOUT + 4 * (line * self.width + column))
            code.emit(
                d_form(15, 23, 21, (offset + 32768) >> 16),
                d_form(32, 24, 23, offset & 65535),
                d_form(32, 25, 22, 0),
                0x7C18C800,
                0x41820008,
                0x44000002,
            )
