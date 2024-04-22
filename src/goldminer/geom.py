import enum
import math


class Orientation:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Vector:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def set(self, x, y) -> None:
        self.x = x
        self.y = y

    def add(self, x, y) -> None:
        self.x += x
        self.y += y

    def subtract(self, other) -> None:
        self.x -= other.x
        self.y -= other.y

    def multiply(self, scalar) -> None:
        self.x *= scalar
        self.y *= scalar

    def divide(self, scalar) -> None:
        self.x /= scalar
        self.y /= scalar

    def magnitude(self) -> float:
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def normalize(self) -> None:
        mag = self.magnitude()
        if mag == 0:
            self.x = 0
            self.y = 0
        else:
            self.divide(mag)

    def dot(self, other):
        return self.x * other.x + self.y * other.y

    def distance_to(self, other: 'Vector'):
        return math.hypot(other.x - self.x, other.y - self.y)

    def distance(self, x: int, y: int):
        return math.hypot(x - self.x, y - self.y)

    def clone(self) -> 'Vector':
        return Vector(self.x, self.y)

    def __str__(self):
        return f"<Vector({self.x}, {self.y})>"


class Rect:
    def __init__(self, x: int = 0, y: int = 0, w: int = 0, h: int = 0):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def __iter__(self):
        for y in range(self.y, self.y + self.h):
            for x in range(self.x, self.x + self.w):
                yield x, y

    def __str__(self):
        return f"<Rect({self.x}, {self.y} {self.w}, {self.h})>"

    def set(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def expand_by(self, n: int):
        """
        Expands the rectangle by "n" points
        :param n: int
        """
        self.x -= n
        self.y -= n
        self.w += n
        self.h += n

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)

    def contains(self, x:int, y:int):
        return self.x <= x <= self.x + self.w and self.y <= y <= self.y + self.h

    def overlaps(self, other: 'Rect'):
        return (
            self.right > other.left
            and self.left < other.right
            and self.top < other.bottom
            and self.bottom > other.top
        )

    def set_position(self, x, y):
        self.x = x
        self.y = y

    def set_size(self, w, h):
        self.w = w
        self.h = h

    def swap_size(self):
        tmp = self.w
        self.w = self.h
        self.h = tmp

    def clone(self):
        return Rect(self.x, self.y, self.w, self.h)

    @property
    def position(self):
        return self.x, self.y

    @property
    def size(self):
        return self.w, self.h

    @property
    def width(self):
        return self.w

    @property
    def height(self):
        return self.h

    @property
    def left(self):
        return self.x

    @property
    def right(self):
        return self.x + self.w

    @property
    def top(self):
        return self.y

    @property
    def bottom(self):
        return self.y + self.h

    @property
    def center_x(self):
        return self.x + int(self.w / 2)

    @property
    def center_y(self):
        return self.y + int(self.h / 2)

    @property
    def values(self):
        return self.x, self.y, self.w, self.h


def create_orientation(from_x, from_y, to_x, to_y) -> Orientation:
    return Orientation(from_x - to_x, from_y - to_y)


class Direction(enum.IntEnum):
    LEFT = 180
    UP = 90
    RIGHT = 0
    DOWN = 270

    @property
    def is_horizontal(self):
        return self in (Direction.LEFT, Direction.RIGHT)

    @property
    def is_vertical(self):
        return self in (Direction.DOWN, Direction.UP)

    def as_vector(self):
        return {
            Direction.LEFT: (-1, 0),
            Direction.UP: (0, -1),
            Direction.RIGHT: (1, 0),
            Direction.DOWN: (0, 1),
        }.get(self)


def positions_in_radius(x, y, r):
    positions = []
    for cx in range(x - r, x + r + 1):
        for cy in range(y - r, y + r + 1):
            if cx >= 0 and cy >= 0:
                positions.append((cx, cy))
    return positions
