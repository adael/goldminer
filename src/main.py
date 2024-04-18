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
from goldminer.states.state_manager import StateManager

def start():
    try:
        manager = StateManager()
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
        manager.startup()
    finally:
        terminal.close()


if __name__ == "__main__":
    print("Initializing")
    print("Working directory: " + os.getcwd())
    start()
