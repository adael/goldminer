from goldminer import draw
from goldminer.gamepad import GamePadAction
from goldminer.inventory import Inventory
from goldminer.items import Item
from goldminer.ui import SelectBox, SelectItem, Separator
from goldminer.states.game_state import GameState


class ViewItemState(GameState):
    def __init__(self, inventory: Inventory, item: Item):
        super().__init__()
        self.inventory = inventory
        self.item = item
        self.selected_action = None
        self.select_box = SelectBox(
            [
                SelectItem("Examine"),
                SelectItem("Study"),
                SelectItem("Drop"),
                Separator(),
                SelectItem("Build", active=False),
                SelectItem("Use", active=False),
                SelectItem("Eat", active=False),
                SelectItem("Deconstruct", active=False),
                SelectItem("Throw", active=False),
            ]
        )

    def enter(self):
        self.selected_action = None

    def handle_input(self, action: GamePadAction):
        if action.is_back:
            self.manager.leave_state()
        else:
            self.select_box.handle_input(action)

    def logic(self):
        self.check_selected_item()

    def render(self):
        draw.draw_view_item_window(self.select_box, self.item)

    def check_selected_item(self):
        if self.select_box.is_selected():
            item = self.select_box.item_selected()
            if item.label == "Examine":
                pass
            elif item.label == "Study":
                pass
            elif item.label == "Drop":
                self.inventory.owner.drop_item(self.item)
                self.manager.leave_state()
