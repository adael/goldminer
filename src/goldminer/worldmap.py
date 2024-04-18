from goldminer import colors
from goldminer.tiles import Tile
from goldminer.inventory import Inventory
from goldminer.exceptions import OutOfBoundsException
from goldminer.geom import Rect


class WorldMap:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        # Almacena un array multidimensional de tiles en x e y
        self.tiles = [[Tile() for y in range(height)] for x in range(width)]

    def inside_map(self, x: int, y: int):
        return 0 <= x < self.width and 0 <= y < self.height

    def tile(self, x: int, y: int) -> Tile:
        try:
            return self.tiles[x][y]
        except IndexError as exc:
            print("Out of range: ", x, y)
            raise OutOfBoundsException(f"Out of range: {x}, {y}") from exc

    def set_tile(self, x: int, y: int, tile: Tile):
        self.tiles[x][y] = tile

    def is_walkable(self, x: int, y: int):
        return self.inside_map(x, y) and self.tile(x, y).is_walkable()

    def area_is_clear(self, area: Rect):
        for x, y in area:
            if not self.is_walkable(x, y):
                return False
        return True

    def find_empty_spaces(self, width: int, height: int, threshold: int = 5):
        spaces = []
        for y in range(0, self.height, threshold):
            for x in range(0, self.width, threshold):
                rect = Rect(x, y, width, height)
                if self.area_is_clear(rect):
                    spaces.append(rect.values)
                rect.swap_size()
                if self.area_is_clear(rect):
                    spaces.append(rect.values)
        return spaces


class Container:
    def __init__(
        self,
        description: str,
        capacity: int,
        char: str = "~",
        color: str = colors.CHESTS,
    ):
        self.char = char
        self.color = color
        self.inventory = Inventory(capacity)
        self.description = description

    def is_empty(self):
        return self.inventory.is_empty()
