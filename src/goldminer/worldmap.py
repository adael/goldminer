from goldminer import colors
from goldminer.tiles import Tile
from goldminer.inventory import Inventory
from goldminer.exceptions import OutOfBoundsException


class WorldMap:
    def __init__(self, width, height):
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

    def set_tile(self, x, y, tile: Tile):
        self.tiles[x][y] = tile

    def is_walkable(self, x, y):
        return self.inside_map(x, y) and self.tile(x, y).is_walkable()


class Container:
    def __init__(self, description, capacity, char="~", color=colors.CHESTS):
        self.char = char
        self.color = color
        self.inventory = Inventory(capacity)
        self.description = description

    def is_empty(self):
        return self.inventory.is_empty()
