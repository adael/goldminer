from enum import Enum
from bearlibterminal import terminal  # type: ignore


class GamePad(Enum):
    SELECT = 1
    BACK = 2
    UP = 3
    DOWN = 4
    LEFT = 5
    RIGHT = 6
    BUTTON_A = 10
    BUTTON_B = 11
    BUTTON_X = 12
    BUTTON_Z = 13
    LEFT_TRIGGER = 14
    RIGHT_TRIGGER = 15


def key_to_action(key):
    if key  == terminal.TK_UP or key == terminal.TK_KP_8:
        return GamePad.UP
    elif key == terminal.TK_DOWN or key == terminal.TK_KP_2:
        return GamePad.DOWN
    elif key == terminal.TK_LEFT or key == terminal.TK_KP_4:
        return GamePad.LEFT
    elif key == terminal.TK_RIGHT or key == terminal.TK_KP_6:
        return GamePad.RIGHT
    elif key == terminal.TK_A:
        return GamePad.BUTTON_A
    elif key == terminal.TK_S:
        return GamePad.BUTTON_B
    elif key == terminal.TK_D:
        return GamePad.BUTTON_X
    elif key == terminal.TK_F:
        return GamePad.BUTTON_Z
    elif key == terminal.TK_Q:
        return GamePad.LEFT_TRIGGER
    elif key == terminal.TK_E:
        return GamePad.RIGHT_TRIGGER
    elif key == terminal.TK_ENTER or key == terminal.TK_KP_ENTER:
        return GamePad.SELECT
    elif key == terminal.TK_ESCAPE:
        return GamePad.BACK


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
        self.is_button_a = self.action == GamePad.BUTTON_A
        self.is_button_b = self.action == GamePad.BUTTON_B
        self.is_button_x = self.action == GamePad.BUTTON_X
        self.is_button_z = self.action == GamePad.BUTTON_Z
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
