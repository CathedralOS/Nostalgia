"""Assemble the PPC64 loop and physical PM4 lists using only the Python standard library."""

import struct

ENTRY = 0x1000
COMMANDS = 0x2000
SCANOUT = 0x800000


def words(*values):
    return struct.pack(f">{len(values)}I", *values)


def d_form(opcode, target, base, offset):
    if not -32768 <= offset <= 65535:
        raise ValueError("D-form immediate out of range")
    return opcode << 26 | target << 21 | base << 16 | offset & 0xFFFF


def vmx128(opcode, dest, left, right):
    high = (dest >> 5) << 2 | (left & 32) | (left & 64) << 4 | right >> 5
    return opcode | (dest & 31) << 21 | (left & 31) << 16 | (right & 31) << 11 | high


def scalar(opcode, target, left, right):
    return 59 << 26 | target << 21 | left << 16 | right << (6 if opcode == 25 else 11) | opcode << 1


class Code:
    """r8 holds the virtual image base. r14 advances through the animation table."""

    def __init__(self):
        self.data = []
        self.labels = {}

    def emit(self, *values):
        self.data.extend(values)

    def label(self, name):
        self.labels[name] = len(self.data)

    def branch(self, name, opcode):
        delta = 4 * (self.labels[name] - len(self.data))
        if not -32768 <= delta < 32768:
            raise ValueError("branch out of range")
        mask = 0x03FFFFFC if opcode == 0x48000000 else 0xFFFC
        self.emit(opcode | delta & mask)

    def pointer(self, register, offset):
        self.emit(
            d_form(15, register, 8, (offset + 32768) >> 16), d_form(14, register, register, offset & 65535)
        )

    def move_layer(self, label, source, output, count, transform):
        # Translate every screen-space vertex using VMX128. Copy the color
        # separately because packed ARGB can be a NaN when read as binary32.
        self.emit(d_form(14, 9, 14, transform), vmx128(0x100000C3, 97, 0, 9))
        self.pointer(10, source)
        self.pointer(11, output)
        self.emit(d_form(14, 12, 0, count), 0x7D8903A6)
        self.label(label)
        self.emit(
            vmx128(0x100000C3, 96, 0, 10),
            vmx128(0x14000010, 127, 96, 97),
            vmx128(0x100001C3, 127, 0, 11),
            d_form(32, 12, 10, 12),
            d_form(36, 12, 11, 12),
            d_form(14, 10, 10, 16),
            d_form(14, 11, 11, 16),
        )
        self.branch(label, 0x42000000)

    def project(self, label, source, output, count, transform):
        # Load the three rows of a 3x4 projection matrix into v97..99.
        for row in range(3):
            self.emit(d_form(14, 9, 14, transform + row * 16), vmx128(0x100000C3, 97 + row, 0, 9))
        self.pointer(10, source)
        self.pointer(11, output)
        self.emit(d_form(14, 12, 0, count), 0x7D8903A6)  # li r12,count / mtctr r12
        self.label(label)
        self.emit(vmx128(0x100000C3, 96, 0, 10))  # lvx128 v96,0,r10
        for row in range(3):
            # The scalar FPU consumes one lane of each replicated dot product.
            self.emit(
                vmx128(0x140001D0, 127, 96, 97 + row),  # vmsum4fp128
                vmx128(0x100001C3, 127, 0, 1),  # stvx128 v127,0,r1
                d_form(48, 1 + row, 1, 0),
            )  # lfs
        self.emit(
            scalar(18, 4, 8, 3),  # fdivs f4,1,view_depth
            scalar(25, 1, 1, 4),
            scalar(25, 2, 2, 4),  # perspective divide
            scalar(20, 3, 8, 4),  # depth = 1 - reciprocal
            d_form(52, 1, 11, 0),
            d_form(52, 2, 11, 4),
            d_form(52, 3, 11, 8),
            d_form(32, 12, 10, 16),
            d_form(36, 12, 11, 12),  # copy packed color
            d_form(14, 10, 10, 32),
            d_form(14, 11, 11, 16),
        )
        self.branch(label, 0x42000000)  # bdnz


class Scene:
    """Link aligned data into the guest image. PM4 addresses are physical byte offsets."""

    def __init__(self, width, height, frame_count):
        self.width = width
        self.height = height
        self.transforms = [[] for _ in range(frame_count)]
        self.image = bytearray(COMMANDS + 0x1000)
        self.commands = [0x2000, width, 0x1200E, 0, height << 16 | width, 0x2200, 0]
        self.code = Code()
        self.animated = []

    def append(self, payload):
        self.image.extend(bytes(-len(self.image) % 16))
        address = len(self.image)
        self.image.extend(payload)
        return address

    def add(self, mesh, matrices=None, shifts=None):
        count = len(mesh.vertices)
        if not 0 < count <= 32767 or len(mesh.indices) > 65535:
            raise ValueError("mesh exceeds draw limits")
        if matrices is None:
            data = b"".join(
                struct.pack(">fffI", x * self.width / 960, y * self.height / 540, 0.99, color)
                for x, y, color in mesh.vertices
            )
            static = self.append(data)
            output = static
            if shifts is not None:
                output = self.append(bytes(count * 16))
                transform_offset = len(self.transforms[0]) * 4
                for row, (x, y) in zip(self.transforms, shifts, strict=True):
                    row.extend((x * self.width / 960, y * self.height / 540, 0, 0))
                self.animated.append((self.code.move_layer, static, output, count, transform_offset))
        else:
            data = b"".join(
                struct.pack(">ffffI12x", x, y, z, 1.0, color) for x, y, z, color in mesh.vertices
            )
            source = self.append(data)
            output = self.append(bytes(count * 16))
            transform_offset = len(self.transforms[0]) * 4
            for row, matrix in zip(self.transforms, matrices, strict=True):
                row.extend(matrix)
            self.animated.append((self.code.project, source, output, count, transform_offset))
        indices = self.append(struct.pack(f">{len(mesh.indices)}H", *mesh.indices))
        self.commands.extend(
            [
                0x2200,
                0 if matrices is None else 0x16,
                0xC0022D00,
                0x10000,
                output | 3,
                count * 16 | 2,
                0xC0032200,
                0,
                len(mesh.indices) << 16 | 4,
                indices,
                0x40000000 | len(mesh.indices),
            ]
        )

    def link(self):
        commands = words(*self.commands)
        if len(commands) > 4096:
            raise ValueError("command buffer too large")
        self.image[COMMANDS : COMMANDS + len(commands)] = commands
        stride = 4 * len(self.transforms[0])
        table = self.append(b"".join(struct.pack(f">{len(row)}f", *row) for row in self.transforms))
        unit = self.append(struct.pack(">f", 1.0))
        code = self.code
        code.emit(0x3D008200, 0x79080020, 0x3821FFF0)  # lis/zero extend r8, allocate 16 bytes
        code.pointer(9, unit)
        code.emit(d_form(48, 8, 9, 0))
        code.pointer(15, table + stride * len(self.transforms))
        code.label("cycle")
        code.pointer(14, table)
        code.label("frame")
        for index, (emit, *parameters) in enumerate(self.animated):
            emit(f"mesh{index}", *parameters)
        code.pointer(3, COMMANDS)
        code.pointer(5, SCANOUT)
        code.emit(
            d_form(14, 0, 0, 0x360),
            d_form(14, 4, 0, len(self.commands)),
            d_form(14, 6, 0, self.width),
            d_form(14, 7, 0, self.height),
            0x44000002,
            d_form(14, 14, 14, stride),
            0x7C0E7800,
        )  # sc / addi / cmpw r14,r15
        code.branch("frame", 0x40820000)  # bne
        code.branch("cycle", 0x48000000)
        program = words(*code.data)
        if ENTRY + len(program) > COMMANDS or len(self.image) > SCANOUT:
            raise ValueError("overlapping image sections")
        self.image[ENTRY : ENTRY + len(program)] = program
        return bytes(self.image[ENTRY:])
