import random
from goldminer import settings, geom, texts, audio
from goldminer.camera import Camera
from goldminer.geom import Orientation, Vector
from goldminer.items import Item
from goldminer.tiles.tile import Tile
from goldminer.tiles.door import Door
from goldminer.actor import Actor
from goldminer.tiles.tileset import Tileset
from goldminer.history import History


class Worlds:
    def __init__(self):
        self.worlds: list[World] = []
        self.current_world = None

    def enter(self, world):
        self.worlds.append(world)
        self.current_world = world

    def leave(self):
        if self.worlds:
            self.worlds.pop()
            self.current_world = self.worlds[-1]
            self.current_world.restore_player_position()


worlds = Worlds()

class House:
    def __init__(self, tileset: Tileset):
        pass


class World:
    def __init__(self, tileset: Tileset):
        self.tileset: Tileset = tileset
        self.actors: list[Actor] = []
        self.player: Actor | None = None
        self.history = History()
        self.houses = Dict[str, House] = {}

        self.camera = Camera(
            width=settings.MAP_RECT.w,
            height=settings.MAP_RECT.h,
            map_width=self.tileset.width,
            map_height=self.tileset.height,
        )
        self.camera.set_offset(settings.MAP_RECT.x, settings.MAP_RECT.y)
        self.stored_player_position = None

    def is_inside(self, x, y):
        return self.tileset.is_inside(x, y)

    def get_tile(self, x, y) -> Tile:
        return self.tileset.get_tile(x, y)

    def set_tile(self, x, y, tile):
        self.tileset.set_tile(x, y, tile)

    def add_player(self, player):
        self.player = player
        self.camera.update(self.player.position)
        self.stored_player_position = self.player.position.clone()

    def add(self, actor):
        actor.set_world(self)
        self.actors.append(actor)
        return actor

    def is_walkable(self, x, y):
        return self.tileset.is_walkable(x, y)

    def actor_move(self, actor, x, y):
        (dx, dy) = actor.x + x, actor.y + y

        if self.is_walkable(dx, dy):
            actor.move(x, y)

    def player_move(self, x, y):

        if self.player.resting:
            return

        (dx, dy) = self.player.position.x + x, self.player.position.y + y

        self.player.orientation = Orientation(x, y)

        if self.is_walkable(dx, dy):
            self.player.move(x, y)
            # Currently fov is computed in each logic update
            # self.compute_fov()
            return

        tile = self.get_tile(dx, dy)
        if tile.door:
            if tile.door.opened:
                if tile.door.leave:
                    self.leave_room()
                else:
                    self.enter_room(dx, dy)
            else:
                door_action = "closed" if tile.door.closed else "opened"
                self.player.can_see.sees(f"a door ({door_action})")
        elif tile.resource:
            self.player.can_see.sees(
                f"{tile.resource.item.description} ({tile.resource.quantity})"
            )

    def player_primary_action(self):
        (x, y) = self.player.looking_position()
        tile = self.tile(x, y)
        if tile.resource:
            self.player_gather_resource(tile)
        elif tile.door:
            self.player_handle_door(tile.door)

    def player_handle_door(self, door: Door):
        if door.closed:
            door.open()
        else:
            door.close()

    def player_gather_resource(self, tile):

        if self.player.inventory.is_full():
            self.player.can_think.thinks(texts.inventory_is_full)
            return

        audio.pick_axe.play()

        tile.resource.health -= 1
        self.player.waste(tile.resource.hardness)

        if tile.resource.health <= 0:
            if tile.resource.item:
                self.player.inventory.add(tile.resource.item)

            if tile.resource.quantity > 0:
                tile.resource.quantity -= 1
                tile.resource.restore_health()

        if tile.resource.depleted:
            self.player.can_see.sees("This resource is depleted")
            tile.resource = None

    def actor_heal(self, actor, amount):
        actor.heal(amount)

    def actor_say(self, actor, messages):
        if actor is self.player or actor.distance_to(self.player) < 10:
            self.player.can_hear.hears(actor.name + " says: " + random.choice(messages))

    def logic(self):
        if self.player.resting:
            self.player.can_think.thinks("Zzz ...")
            self.player.restore()
        self.camera.update(self.player.position)

    def enter_room(self, x, y):
        self.stored_player_position = self.player.position

        if not self.house_created(x, y):
            self.create_house(x, y)

        self.enter_house(x, y)

    def house_created(self, x, y):
        hseed = f"room_{x}x{y}"
        return hseed in self.houses

    def create_house(self, x, y):
        door_orientation = geom.create_orientation(
            self.player.position.x, self.player.position.y, x, y
        )

        print(f"Door orientation: {door_orientation.x}, {door_orientation.y}")
        hseed = f"roomHouse_{x}x{y}"
        (house, door_x, door_y) = create_house(
            hseed, door_orientation.x, door_orientation.y
        )

    def enter_house(self, door, house):
        self.player.position = Vector(
            door_x - door_orientation.x, door_y - door_orientation.y
        )
        new_world = World(house)
        worlds.enter(new_world)

    def leave_room(self):
        worlds.leave()

    def restore_player_position(self):
        self.player.position = self.stored_player_position

    def compute_fov(self):
        positions = geom.positions_in_radius(self.player.position.x, self.player.position.y, 6)
        for x, y in positions:
            if self.tileset.is_inside(x, y):
                tile : Tile = self.get_tile(x, y)
                dist = self.player.distance(x, y)
                tile.set_in_sight(dist < 4)

    def place_item(self, position: Vector, item: Item):
        self.tile(position.x, position.y).place_item(item)
