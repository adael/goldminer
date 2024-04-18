from typing import List, Dict
import time
from bearlibterminal import terminal  # type: ignore
from goldminer import settings
from goldminer.exceptions import OutOfBoundsException
from goldminer.gamepad import GamePadAction
from goldminer.states.game_state import GameState
from goldminer.states.menu_state import MenuState


class StateManager:
    def __init__(self):
        self.running = True
        self.states: Dict[str, GameState] = {}
        self.ordered_states: List[str] = []
        self.current_state = None

    def add(self, name: str, state: GameState):
        state.manager = self
        self.states[name] = state
        self.enter_state(name)

    def get(self, name: str) -> GameState | None:
        return self.states.get(name)

    def has(self, name: str) -> bool:
        return name in self.states

    def show_menu(self):
        self.enter_state("menu")

    def show_playing(self):
        self.enter_state("playing")

    def enter_state(self, name: str):
        if name != self.current_state:
            self.ordered_states.append(name)

        self.current_state = self.states[name]
        self.current_state.enter()

    def leave_state(self):
        if len(self.ordered_states) > 1:
            name = self.states.pop()
            self.states[name].leave()
            self.current_state = self.states[self.ordered_states[-1]]
        else:
            raise OutOfBoundsException("It's the last state")

    def clear_states(self):
        first_state = self.ordered_states[0]
        self.ordered_states.clear()
        self.enter_state(first_state)

    def startup(self):
        self.add("menu", MenuState())

    def end_game(self):
        self.running = False

    def game_loop(self):
        while self.running:
            self.tick()

    def tick(self):
        automatic = self.current_state.automatic_mode
        state = self.current_state
        if state:
            if automatic:
                self.automatic_loop(state)
            else:
                self.manual_loop(state)

    def automatic_loop(self, state: GameState):
        ticks = 0
        while state.automatic_mode:
            if ticks % settings.FPS == 0:
                state.logic()
                state.render()
                ticks = 0

            if terminal.has_input():
                key = terminal.read()
                state.handle_input(self.convert_to_action(key))

            time.sleep(1 / settings.FPS)
            ticks += 1

    def manual_loop(self, state: GameState):
        state.logic()
        state.render()
        state.handle_input(self.convert_to_action(terminal.read()))

    def convert_to_action(self, key) -> GamePadAction:
        if key == terminal.TK_RESIZED:
            settings.update()
        elif key == terminal.TK_CLOSE:
            self.end_game()

        return GamePadAction(key)
