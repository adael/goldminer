"""
Goldminer Game
Main file to run the game
Author: Carlos Gant
Date: 2016-11-05
"""

import os
from bearlibterminal import terminal  # type: ignore
from goldminer import settings
from goldminer import assets
from goldminer.audio import prepare_music
from goldminer.states.state_manager import StateManager
from goldminer.states.menu_state import MenuState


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

    settings.SCREEN_RECT.set_size(
        terminal.state(terminal.TK_WIDTH), terminal.state(terminal.TK_HEIGHT)
    )
    settings.update()


def start():
    try:
        setup_terminal()
        if settings.MUSIC_ENABLED:
            prepare_music()
        manager = StateManager()
        manager.add("menu", MenuState())
        manager.game_loop()
    finally:
        terminal.close()


if __name__ == "__main__":
    print("Initializing")
    print("Working directory: " + os.getcwd())
    start()
