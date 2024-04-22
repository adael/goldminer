import os
from bearlibterminal import terminal  # type: ignore
from goldminer import settings
from goldminer import assets
from goldminer.audio import prepare_music
from goldminer.states.state_manager import StateManager
from goldminer.states.menu_state import MenuState


def start_game():
    try:
        setup_terminal()
        prepare_music()
        init_game()
    finally:
        terminal.close()


def init_game():
    manager = StateManager()
    manager.add("menu", MenuState())
    manager.game_loop()


def setup_terminal():
    title = "Gold Miner"
    size = f"{settings.INITIAL_SCREEN_WIDTH}x{settings.INITIAL_SCREEN_HEIGHT}"
    minimun_size = size
    font = assets.font_default
    font_size = 16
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

    # terminal_width = terminal.state(terminal.TK_WIDTH),
    # terminal_height = terminal.state(terminal.TK_HEIGHT)
    settings.init()
