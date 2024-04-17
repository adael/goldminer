"""
Goldminer Game
Main file to run the game
Author: Carlos Gant
Date: 2016-11-05
"""

import os
from goldminer.game import Game

if __name__ == "__main__":
    print("Initializing")
    print("Working directory: " + os.getcwd())
    game = Game()
    game.start()
