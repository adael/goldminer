from goldminer.geom import Rect

FPS = 2

MUSIC_ENABLED = True

# MAP SETTINGS
DEFAULT_WORLD_WIDTH = 60
DEFAULT_WORLD_HEIGHT = 40

# GAME SETTINGS
RESIZEABLE = False
FULLSCREEN = False
INITIAL_SCREEN_WIDTH = 120
INITIAL_SCREEN_HEIGHT = 60

# GUI SETTINGS
GUI_WIDTH = 40
STATUS_HEIGHT = 10
SCREEN_RECT = Rect()
MAP_WINDOW_RECT = Rect()
MAP_RECT = Rect()
GUI_RECT = Rect()
STATUS_RECT = Rect()


def init():
    SCREEN_RECT.set_size(INITIAL_SCREEN_WIDTH, INITIAL_SCREEN_HEIGHT)
    SCREEN_RECT.set_position(0, 0)
    MAP_WINDOW_RECT.set_position(0, 0)
    MAP_WINDOW_RECT.set_size(SCREEN_RECT.w - GUI_WIDTH, SCREEN_RECT.h - STATUS_HEIGHT)
    MAP_RECT.set_position(MAP_WINDOW_RECT.x + 1, MAP_WINDOW_RECT.y + 1)
    MAP_RECT.set_size(MAP_WINDOW_RECT.w - 1, MAP_WINDOW_RECT.h - 1)
    GUI_RECT.set_position(MAP_WINDOW_RECT.right, 0)
    GUI_RECT.set_size(GUI_WIDTH, MAP_WINDOW_RECT.height)
    STATUS_RECT.set_position(0, MAP_WINDOW_RECT.bottom)
    STATUS_RECT.set_size(SCREEN_RECT.width, STATUS_HEIGHT)

    print(f"Screen: {SCREEN_RECT}")
    print(f"MapWindow: {MAP_WINDOW_RECT}")
    print(f"Map: {MAP_RECT}")
    print(f"Gui: {GUI_RECT}")
    print(f"Status: {STATUS_RECT}")

def resized(width: int, height: int) -> None:
    SCREEN_RECT.set_size(width, height)
