from goldminer import colors
from goldminer.inventory import Inventory

class Chest:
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
