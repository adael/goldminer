from goldminer.gamepad import GamePadAction


class GameState:
    def __init__(self):
        self.manager = None
        self.automatic_mode = False

    def enter(self):
        pass

    def leave(self):
        pass

    def logic(self):
        pass

    def render(self):
        pass

    def handle_input(self, action: GamePadAction):
        pass
