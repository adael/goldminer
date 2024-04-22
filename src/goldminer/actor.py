from goldminer.exceptions import TileBlockedException, OutOfBoundsException
from goldminer.geom import Vector, Orientation
from goldminer.fighter import Fighter
from goldminer.inventory import Inventory
from goldminer.traits import History, Think, See, Hear, Talk, Feel
from goldminer.items import Item


class Actor:

    def __init__(self, name: str, char: str):
        self.world = None
        self.name: str = name
        self.char: str = char
        self.color: str = "#FFFFFF"
        self.position = Vector(0, 0)
        self.orientation = Orientation(0, 0)
        self.fighter: Fighter | None = None
        self.inventory: Inventory | None = None
        self.resting: bool = False
        self.has_history = History(self)
        self.can_think = Think(self)
        self.can_see = See(self)
        self.can_hear = Hear(self)
        self.can_talk = Talk(self)
        self.can_feel = Feel(self)

    @property
    def dead(self):
        return self.can_feel and self.can_feel.dead

    def set_position(self, x:int, y:int):
        self.position.set(x, y)

    def set_world(self, world):
        self.world = world

    def distance_to(self, other: Vector):
        return self.distance_to(other)

    def distance(self, x, y):
        return self.position.distance(x, y)

    def move(self, x, y):
        self.move_position(x, y)
        self.waste()

    def move_position(self, x, y):
        self.position.add(x, y)

    def looking_position(self):
        (x, y) = self.position.x, self.position.y
        if self.orientation:
            (dx, dy) = self.orientation.x, self.orientation.y
            x += dx
            y += dy
        return x, y

    def heal(self, amount):
        if self.fighter:
            self.fighter.heal(amount)

    def damage(self, amount):
        if self.fighter:
            self.fighter.take_damage(amount)

    def waste(self, amount=1):
        if self.fighter:
            self.fighter.waste(amount)

    def restore(self, amount=1):
        if self.fighter:
            self.fighter.restore(amount)

    def can_attack(self, other):
        return self.fighter and other.fighter

    def attack(self, other):
        if self.can_attack(other):
            self.fighter.attack(other.figther)

    def drop_item(self, item: Item):
        try:
            if self.world:
                self.world.place_item(self.position, item)
            if self.inventory:
                self.inventory.drop(item)
        except TileBlockedException:
            self.can_think.thinks("I cannot place anything here, it's blocked")
        except OutOfBoundsException:
            self.can_think.thinks(
                "I cannot place anything here, it's in the outside world"
            )

    def current_tile(self):
        return self.world.tile(self.position.x, self.position.y)


def create_player():
    player = Actor("Player", "@")
    player.color = "orange"
    player.set_position(2, 2)
    player.fighter = Fighter(player)
    player.inventory = Inventory(player)
    return player
