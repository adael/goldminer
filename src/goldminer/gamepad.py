from enum import Enum
from bearlibterminal import terminal  # type: ignore


def key_to_action(key):
    if key in (terminal.TK_UP, terminal.TK_KP_8):
        return GamePad.UP
    elif key in (terminal.TK_DOWN, terminal.TK_KP_2):
        return GamePad.DOWN
    elif key in (terminal.TK_LEFT, terminal.TK_KP_4):
        return GamePad.LEFT
    elif key in (terminal.TK_RIGHT, terminal.TK_KP_6):
        return GamePad.RIGHT
    elif key == terminal.TK_A:
        return GamePad.BUTTON_1
    elif key in (terminal.TK_S,):
        return GamePad.BUTTON_2
    elif key in (terminal.TK_D,):
        return GamePad.BUTTON_3
    elif key in (terminal.TK_Z,):
        return GamePad.BUTTON_4
    elif key in (terminal.TK_X,):
        return GamePad.LEFT_TRIGGER
    elif key in (terminal.TK_C,):
        return GamePad.RIGHT_TRIGGER
    elif key in (terminal.TK_ENTER, terminal.TK_KP_ENTER):
        return GamePad.SELECT
    elif key in (terminal.TK_ESCAPE,):
        return GamePad.BACK


class GamePad(Enum):
    SELECT = 1
    BACK = 2
    UP = 3
    DOWN = 4
    LEFT = 5
    RIGHT = 6
    BUTTON_1 = 10
    BUTTON_2 = 11
    BUTTON_3 = 12
    BUTTON_4 = 13
    LEFT_TRIGGER = 14
    RIGHT_TRIGGER = 15


class GamePadAction:
    def __init__(self, key):
        self.key = key
        self.action = key_to_action(key)
        self.is_select = self.action == GamePad.SELECT
        self.is_back = self.action == GamePad.BACK
        self.is_up = self.action == GamePad.UP
        self.is_down = self.action == GamePad.DOWN
        self.is_left = self.action == GamePad.LEFT
        self.is_right = self.action == GamePad.RIGHT
        self.is_button_1 = self.action == GamePad.BUTTON_1
        self.is_button_2 = self.action == GamePad.BUTTON_2
        self.is_button_3 = self.action == GamePad.BUTTON_3
        self.is_button_4 = self.action == GamePad.BUTTON_4
        self.is_left_trigger = self.action == GamePad.LEFT_TRIGGER
        self.is_right_trigger = self.action == GamePad.RIGHT_TRIGGER
        self.is_movement = self.action in (
            GamePad.UP,
            GamePad.DOWN,
            GamePad.LEFT,
            GamePad.RIGHT,
        )

    @property
    def movement(self):
        if self.is_up:
            return 0, -1
        elif self.is_down:
            return 0, 1
        elif self.is_left:
            return -1, 0
        elif self.is_right:
            return 1, 0
