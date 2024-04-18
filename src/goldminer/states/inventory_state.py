from goldminer import draw
from goldminer.gamepad import GamePadAction
from goldminer.inventory import Inventory
from goldminer.states.view_item_state import ViewItemState
from goldminer.states.game_state import GameState


class InventoryState(GameState):
    def __init__(self, inventory: Inventory):
        super().__init__()
        self.inventory = inventory
        self.selected_index = 0

    @property
    def selected_item(self):
        if self.inventory.has(self.selected_index):
            return self.inventory.get(self.selected_index)

    def handle_input(self, action: GamePadAction):
        if action.is_back:
            self.manager.show_game()
        elif action.is_up:
            self.up()
        elif action.is_down:
            self.down()
        elif action.is_a:
            item = self.selected_item
            if item:
                self.manager.add(
                    "view_item", ViewItemState(self.inventory, self.selected_item)
                )
        elif action.is_b:
            pass

    def up(self):
        if self.selected_index > 0:
            self.selected_index -= 1

    def down(self):
        if self.selected_index < len(self.inventory.items) - 1:
            self.selected_index += 1

    def render(self):
        draw.draw_inventory_window(self.inventory, self.selected_index)
