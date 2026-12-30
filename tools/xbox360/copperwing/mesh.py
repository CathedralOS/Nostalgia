"""Original triangle meshes for Copperwing. No pre-rendered image inputs."""

from math import cos, pi, sin, sqrt


def mix(start, end, amount):
    amount = min(1.0, max(0.0, amount))
    result = 0
    for shift in (16, 8, 0):
        low = (start >> shift) & 255
        high = (end >> shift) & 255
        result |= round(low + (high - low) * amount) << shift
    return result


class Mesh:
    """Keep vertex colors at hard edges, share identical vertex records."""

    def __init__(self):
        self.vertices = {}
        self.indices = []

    def triangle(self, first, second, third, colors):
        if isinstance(colors, int):
            colors = (colors,) * 3
        for point, color in zip((first, second, third), colors):
            key = (*point, 0xFF000000 | color)
            self.indices.append(self.vertices.setdefault(key, len(self.vertices)))

    def quad(self, first, second, third, last, colors):
        if isinstance(colors, int):
            colors = (colors,) * 4
        self.triangle(first, second, third, colors[:3])
        self.triangle(first, third, last, (colors[0], colors[2], colors[3]))

    def polygon(self, points, color):
        for index in range(2, len(points)):
            self.triangle(points[0], points[index - 1], points[index], color)

    def rod(self, start, end, radius, color, sides=5):
        def unit(vector):
            length = sqrt(sum(component * component for component in vector))
            return tuple(item / length for item in vector)

        def cross(left, right):
            return tuple(
                left[axis - 2] * right[axis - 1] - left[axis - 1] * right[axis - 2] for axis in range(3)
            )

        axis = unit(tuple(finish - begin for begin, finish in zip(start, end)))
        first = unit(cross(axis, (1, 0, 0) if abs(axis[0]) < 0.9 else (0, 1, 0)))
        second = cross(axis, first)

        def ring(center):
            points = []
            for index in range(sides):
                phase = 2 * pi * index / sides
                points.append(
                    tuple(
                        origin + radius * (cos(phase) * tangent + sin(phase) * normal)
                        for origin, tangent, normal in zip(center, first, second)
                    )
                )
            return points

        front, back = ring(start), ring(end)
        for index in range(sides):
            self.quad(
                front[index - 1],
                front[index],
                back[index],
                back[index - 1],
                mix(color, 0xFFF2C0, 0.14 * index / sides),
            )
        self.polygon(front, color)
        self.polygon(back, color)
