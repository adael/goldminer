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

    def is_explored(self) -> bool:
        return self.explored

    def is_blocked(self) -> bool:
        return not self.walkable or self.resource or self.door or self.chest or self.item

    def get_display_color(self):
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

    def get_display_char(self):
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

    def is_in_sight(self) -> bool:
        return self._in_sight

    def set_in_sight(self, value: bool):
        self._in_sight = value
        if value:
            self.explored = True

    def is_walkable(self):
        if self.door and self.door.closed:
            return False

        if self.resource:
            return self.resource.walkable

        return self.walkable

    def place_item(self, item):
        if self.is_blocked():
            raise TileBlockedException
        self.item = item

    def modify(self, char, color):
        self._char = char
        self._color = color
