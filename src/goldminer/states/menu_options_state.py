from goldminer import draw
from goldminer.gamepad import GamePadAction
from goldminer.states.game_state import GameState
from goldminer.ui import SelectBox, SelectItem


class MenuOptionsState(GameState):
    def __init__(self):
        super().__init__()
        self.select_box = SelectBox(
            [
                SelectItem("Normal"),
                SelectItem("Big"),
                SelectItem("Bigger"),
            ]
        )

    def handle_input(self, action: GamePadAction):
        if action.is_back:
            self.manager.show_menu()
        else:
            self.select_box.handle_input(action)

    def render(self):
        draw.draw_menu_option_state(self.select_box)
