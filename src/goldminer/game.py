import time
from typing import Dict
from bearlibterminal import terminal  # type: ignore
from goldminer import settings, filesave, assets
from goldminer.gamepad import GamePadAction
from goldminer.pgc import create_world
from goldminer.states import PlayingState, MenuState, StateManager, GameState

FPS = 4


class Game:

    def __init__(self):
        self.running = True
        self.manager = StateManager(self)
        self.menu_state = None
        self.playing_state = None

    def can_continue(self) -> bool:
        return self.game_started() or filesave.can_load()

    def game_started(self) -> bool:
        return self.playing_state is not None

    def enter_state(self, new_state) -> None:
        self.manager.enter_state(new_state)

    def leave_state(self) -> None:
        self.manager.leave_state()

    def show_menu(self):
        self.manager.replace_states(self.menu_state)

    def show_game(self):
        self.manager.replace_states(self.playing_state)

    def load_previous_game(self):
        if not self.game_started():
            self.load()

    def start_new_game(self) -> None:
        self.playing_state = PlayingState(self)
        self.playing_state.enter_world(create_world())

    def load(self):
        self.playing_state = PlayingState(self)
        self.playing_state.worlds = filesave.load_world()

    def save(self):
        filesave.save_world(self.playing_state.worlds)

    def end_game(self):
        self.running = False

    def game_loop(self):
        while self.running:
            state = self.manager.current_state
            if state.automatic_mode:
                self.automatic_loop(state)
            else:
                self.manual_loop(state)

    def automatic_loop(self, state: GameState):
        ticks = 0
        while state.automatic_mode:
            if ticks % FPS == 0:
                self.manager.current_state.logic()
                self.manager.current_state.render()
                ticks = 0

            if terminal.has_input():
                key = terminal.read()
                self.manager.current_state.handle_input(self.convert_to_action(key))

            time.sleep(1 / FPS)
            ticks += 1

    def manual_loop(self, state: GameState):
        state.logic()
        state.render()
        state.handle_input(self.convert_to_action(terminal.read()))

    def start(self):
        try:
            title = "Gold Miner"
            size = f"{settings.INITIAL_SCREEN_WIDTH}x{settings.INITIAL_SCREEN_HEIGHT}"
            minimun_size = size
            font = assets.font_default
            font_size = 12
            # cell_size = "7x11"
            cell_size = "auto"
            resizeable = "true" if settings.RESIZEABLE else "false"
            fullscreen = "true" if settings.FULLSCREEN else "false"

            terminal.open()
            terminal.set(f"window.size={size}")
            terminal.set(f"window.minimun-size={minimun_size}")
            terminal.set(f"window.resizeable={resizeable}")
            terminal.set(f"window.fullscreen={fullscreen}")
            terminal.set(f"window.cellsize={cell_size}")
            terminal.set(f"window.title='{title}'")
            terminal.set(f"font: {font}, size={font_size}")
            terminal.set("input: filter=[keyboard],alt-functions=false")

            settings.SCREEN_RECT.set_size(
                terminal.state(terminal.TK_WIDTH), terminal.state(terminal.TK_HEIGHT)
            )
            settings.update()

            self.menu_state = MenuState(self)
            self.show_menu()
            self.game_loop()
        finally:
            terminal.close()

    def convert_to_action(self, key):
        if key == terminal.TK_RESIZED:
            settings.update()
        elif key == terminal.TK_CLOSE:
            self.end_game()

        return GamePadAction(key)


