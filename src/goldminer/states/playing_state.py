from typing import List
from goldminer import draw
from goldminer import settings
from goldminer import texts
from goldminer.gamepad import GamePadAction
from goldminer.states.inventory_state import InventoryState
from goldminer.states.game_state import GameState
from goldminer.world import World
from goldminer.worldgenerator import WorldGenerator
from goldminer.worldmap import WorldMap
from goldminer.actor import create_player


class PlayingState(GameState):
    def __init__(self):
        super().__init__()
        self.worlds: List[World] = []
        self.show_inventory = False

    @property
    def world(self) -> World:
        return self.worlds[-1]

    def enter(self):
        self.enter_world(self.create_world())

    def handle_input(self, action: GamePadAction):
        if action.is_back:
            self.manager.show_menu()
            return

        if not self.world.player.dead and not self.world.player.resting:
            if action.is_left_trigger and self.world.player.inventory:
                self.manager.add(
                    "inventory", InventoryState(self.world.player.inventory)
                )
            elif action.is_movement:
                (x, y) = action.movement
                self.world.player_move(x, y)
            elif action.is_button_1:
                self.world.player_primary_action()

    def logic(self):
        self.world.logic()
        self.world.compute_fov()
        self.automatic_mode = self.world.player.resting

    def render(self):
        draw.draw_world(self.world)

    def enter_world(self, world):
        self.worlds.append(world)

    def leave_world(self):
        if self.worlds:
            self.worlds.pop()
            self.world.restore_player_position()

    def create_world(self):
        seed = 1234
        world_map = WorldMap(
            settings.DEFAULT_WORLD_WIDTH, settings.DEFAULT_WORLD_HEIGHT
        )
        world_generator = WorldGenerator(world_map, seed)
        world_generator.generate_complete_world()
        player = create_player()
        world = World(world_map, player, seed)
        player.can_think.thinks(texts.im_back)
        return world
