"""Assemble Xenos instructions and PM4 uploads for test guests."""

import struct

from ..copperwing.guest import COMMANDS, Scene, d_form, vmx128, words


def fetch(destination, stride, offset, components=4):
    format_id = {2: 37, 4: 38}[components]
    return True, 0x80000 | destination << 12, format_id << 16 | 0x688, offset << 8 | stride


def sample(destination, source=0):
    # Normalized xy, texture constant 1, inherit filters, 2D base level.
    return True, 0x10100001 | destination << 12 | source << 5, 0x1FFFF688, 0x4000


def alu(operation, destination, left, right, third="r0", *, mask=15, saturate=False):
    opcode = {"add": 0, "mul": 1, "max": 2, "min": 3, "mad": 11, "dp4": 15, "dp3": 16}[operation]
    control = 50 << 26 | saturate << 24 | mask << 16
    if destination.startswith("o"):
        control |= 1 << 15
    control |= int(destination[1:])
    fields = 0
    operands = opcode << 24
    for slot, source in enumerate((third, right, left)):
        if source.startswith("-"):
            fields |= 1 << (24 + slot)
            source = source[1:]
        register, _, swizzle = source.partition(".")
        if register.startswith("r"):
            operands |= 1 << (29 + slot)
        operands |= int(register[1:]) << (8 * slot)
        if swizzle and len(swizzle) != 4:
            raise ValueError("expected four swizzle lanes")
        for lane, component in enumerate(swizzle):
            fields |= (("xyzw".index(component) - lane) & 3) << (slot * 8 + lane * 2)
    return False, control, fields, operands


def move(destination, source):
    return alu("max", destination, source, source)


def assemble(clauses, *, pixel=False, parameters=1):
    """Pack two 48-bit control-flow instructions into each 96-bit slot."""
    allocation = 12 << 44
    control = [allocation | 2 << 41 | (0 if pixel else parameters - 1)]
    if not pixel:
        control.insert(0, allocation | 1 << 41)
    return control_stream(
        [
            *control,
            *[(2 if index == len(clauses) - 1 else 1, clause) for index, clause in enumerate(clauses)],
        ]
    )


def control_stream(instructions):
    """Mix encoded control words with (EXEC opcode, clause) pairs."""
    slot = (len(instructions) + 1) // 2
    control = []
    body = []
    for instruction in instructions:
        if isinstance(instruction, int):
            control.append(instruction)
            continue
        opcode, clause = instruction
        if not 1 <= len(clause) <= 6:
            raise ValueError("expected 1 to 6 instructions per clause")
        sequence = 0
        for step, (is_fetch, first, second, third) in enumerate(clause):
            sequence |= (is_fetch | (2 if step == 0 else 0)) << (2 * step)
            body.extend((first, second, third))
        control.append(opcode << 44 | 1 << 43 | sequence << 16 | len(clause) << 12 | slot)
        slot += len(clause)
    if len(control) % 2:
        control.append(0)
    result = []
    for first, second in zip(control[::2], control[1::2]):
        packed = first | second << 48
        result.extend((packed >> shift) & 0xFFFFFFFF for shift in (0, 32, 64))
    return result + body


def switch_pixel(shared, default, alternate, boolean):
    """Call an alternate clause on true, then jump past the normal export."""
    if not 0 <= boolean < 256:
        raise ValueError("invalid boolean constant")
    condition = 1 << 43 | 1 << 42 | boolean << 34
    return control_stream(
        [
            12 << 44 | 2 << 41,
            *[(1, clause) for clause in shared],
            9 << 44 | condition | (len(shared) + 4),
            11 << 44 | condition | (len(shared) + 6),
            (2, [move("o0", default)]),
            (1, [move("r7", alternate)]),
            10 << 44 | 1 << 43,
            (2, [move("o0", "r7")]),
        ]
    )


def texture_address(column, row, pitch):
    # Independent page table in texel units. Bits 0..9 are x0 x1 y0 x2
    # x3 (x4 XOR y3) y1 y2 y3 y4. Higher bits select a 32 by 32 tile.
    page = row // 32 * (pitch // 32) + column // 32
    low = column & 3 | (row & 1) << 2 | (column & 12) << 1 | (row & 30) << 5
    return 1024 * page + low + ((column >> 4 ^ row >> 3) & 1) * 32


class Pipeline(Scene):
    def upload(self, code, *, pixel=False, immediate=False):
        if immediate:
            self.commands.extend([0xC0002B00 | (len(code) + 1) << 16, int(pixel), len(code), *code])
        else:
            self.commands.extend([0xC0012700, self.append(words(*code)) | int(pixel), len(code)])

    def bind(self, rgba, width, height, *, tiled=True, linear=True, clamp=True):
        if not 0 < width <= 8192 or not 0 < height <= 8192 or width % 32 or len(rgba) != width * height * 4:
            raise ValueError("expected complete rows and a 32-texel pitch")
        self.image.extend(bytes(-len(self.image) % 4096))
        if tiled:
            data = bytearray(width * ((height + 31) & ~31) * 4)
            for row in range(height):
                for column in range(width):
                    offset = texture_address(column, row, width) * 4
                    start = (row * width + column) * 4
                    data[offset : offset + 4] = rgba[start : start + 4]
        else:
            data = rgba
        address = self.append(data)
        flags = 2 | clamp * 0x4800 | (width // 32) << 22 | tiled << 31
        size = width - 1 | (height - 1) << 13
        filters = 0x688 << 1 | linear * (5 << 19) | 2 << 23
        self.commands.extend([0x54806, flags, address | 6, size, filters, 0, 0x200])

    def constants(self, rows, *, pixel=False):
        """Have the PPC loop copy the next row of constants into the indirect buffer."""
        if len(rows) != len(self.transforms) or not 4 <= len(rows[0]) <= 32 or len(rows[0]) % 4:
            raise ValueError("one through eight float4 constants per frame")
        while len(self.commands) % 4 != 3:
            self.commands.append(0x80000000)
        self.commands.append((len(rows[0]) - 1) << 16 | (0x4400 if pixel else 0x4000))
        offset = 4 * len(self.transforms[0])
        for frame, row in zip(self.transforms, rows, strict=True):
            if len(row) != len(rows[0]):
                raise ValueError("inconsistent constant layout")
            frame.extend(row)
        address = COMMANDS + 4 * len(self.commands)
        self.commands.extend([0] * len(rows[0]))
        self.animated.append((self._copy, address, offset, len(rows[0]) // 4))

    def _copy(self, label, destination, offset, count):
        for index in range(count):
            self.code.emit(
                d_form(14, 9, 14, offset + index * 16),
                vmx128(0x100000C3, 97, 0, 9),
                d_form(14, 10, 8, destination + index * 16),
                vmx128(0x100001C3, 97, 0, 10),
            )

    def draw(self, vertices, indices):
        if not indices or len(indices) > 65535 or len(indices) % 3 or max(indices) >= len(vertices):
            raise ValueError("invalid indexed triangle list")
        if min(indices) < 0 or len({len(vertex) for vertex in vertices}) != 1:
            raise ValueError("expected unsigned indices and one stride")
        data = b"".join(struct.pack(f">{len(vertex)}f", *vertex) for vertex in vertices)
        address = self.append(data)
        dma = self.append(struct.pack(f">{len(indices)}H", *indices))
        self.commands.extend(
            [
                0x14800,
                address | 3,
                len(data) | 2,
                0xC0032200,
                0,
                len(indices) << 16 | 4,
                dma,
                0x40000000 | len(indices),
            ]
        )
