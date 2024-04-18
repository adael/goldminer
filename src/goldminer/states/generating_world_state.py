from goldminer import draw
from goldminer.states.game_state import GameState


class GeneratingWorldState(GameState):
    def __init__(self, manager):
        super().__init__(manager)
        self.generating = False

    def render(self):
        draw.draw_generate_world()
