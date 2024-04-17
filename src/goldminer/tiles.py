from goldminer import colors
from goldminer.exceptions import TileBlockedException


class Tile:
    def __init__(self, char="·", color="gray", walkable=True):
        self._char = char
        self._color = color
        self.walkable = walkable
        self.resource = None
        self.door = None
        self.chest = None
        self.item = None
        self._in_sight = False
        self.explored = False

    @property
    def blocked(self):
        return bool(
            not self.walkable or self.resource or self.door or self.chest or self.item
        )

    @property
    def color(self):
        if self.resource:
            return self.resource.color
        elif self.door:
            return self.door.color
        elif self.chest:
            return self.chest.color
        elif self.item:
            return self.item.color
        else:
            return self._color

    @property
    def char(self):
        if self.resource:
            return self.resource.char
        elif self.door:
            return self.door.char
        elif self.chest:
            return self.chest.char
        elif self.item:
            return self.item.char
        else:
            return self._char

    @property
    def in_sight(self):
        return self._in_sight

    @in_sight.setter
    def in_sight(self, value: bool):
        if value:
            self.explored = value
        self._in_sight = value

    def is_walkable(self):
        if self.door and self.door.closed:
            return False

        if self.resource:
            return self.resource.walkable

        return self.walkable

    def place_item(self, item):
        if self.blocked:
            raise TileBlockedException
        self.item = item

    def modify(self, char, color):
        self._char = char
        self._color = color


class Door:
    def __init__(self, color=colors.DOORS, closed=True, leave=False):
        self.color = color
        self.closed = closed
        self.leave = leave

    @property
    def char(self):
        return "+" if self.closed else "/"

    @property
    def opened(self):
        return not self.closed

    def open(self):
        self.closed = False

    def close(self):
        self.closed = True
