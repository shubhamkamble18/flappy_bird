

import os
import sys

# Change working directory so assets load correctly when run from anywhere
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from src.game import Game

if __name__ == "__main__":
    game = Game()
    game.run()
