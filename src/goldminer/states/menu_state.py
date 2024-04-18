from goldminer import audio
from goldminer import draw
from goldminer.states.game_state import GameState
from goldminer.gamepad import GamePadAction
from goldminer.states.menu_options_state import MenuOptionsState
from goldminer.ui import SelectBox, SelectItem
from goldminer import filesave
from goldminer.states.playing_state import PlayingState


class MenuState(GameState):
    def handle_input(self, action: GamePadAction):
        if action.is_back:
            if self.can_continue():
                self.show_game()
            else:
                self.manager.end_game()
        else:
            self.select_box.handle_input(action)

        self.check_selected_item()

    def enter(self):
        if not audio.playing:
            audio.play_music()

        self.select_box = SelectBox(
            [
                SelectItem("Continue", active=self.can_continue()),
                SelectItem("New Game"),
                SelectItem("", active=False),
                SelectItem("Options"),
                SelectItem("Quit Game"),
            ]
        )

        self.select_box.items[0].active = self.can_continue()
        # self.select_box.items[1].active = not self.manager.can_continue()

    def leave(self):
        audio.stop_music()

    def render(self):
        draw.draw_menu_state(self.select_box)

    def check_selected_item(self):
        if self.select_box.is_selected():
            item = self.select_box.item_selected()
            if item.label == "Continue":
                self.manager.load_previous_game()
                self.show_game()
            elif item.label == "New Game":
                self.start_new_game()
                self.show_game()
            elif item.label == "Options":
                if not self.manager.has("options"):
                    self.manager.add("options", MenuOptionsState())
                self.manager.enter_state("options")
            elif item.label == "Quit Game":
                if self.game_started():
                    self.save()
                self.manager.end_game()

    def can_continue(self) -> bool:
        return self.game_started() or filesave.can_load()

    def game_started(self) -> bool:
        return self.manager.has("playing")

    def load_previous_game(self):
        if not self.game_started():
            self.load()

    def start_new_game(self) -> None:
        self.manager.add("playing", PlayingState())

    def show_game(self) -> None:
        self.manager.enter_state("playing")

    def load(self):
        state = PlayingState()
        state.worlds = filesave.load_world()
        self.manager.add("playing", state)

    def save(self):
        state = self.manager.get("playing")
        if state:
            filesave.save_world(state.worlds)
