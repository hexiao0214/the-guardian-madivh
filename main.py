__author__ = "guardian_team"

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "source"))

import tool
import constants as c
from state import mainmenu, screen, level


def main():
    game = tool.Control()
    state_dict = {
        c.MAIN_MENU: mainmenu.Menu(),
        c.GAME_VICTORY: screen.GameVictoryScreen(),
        c.GAME_LOSE: screen.GameLoseScreen(),
        c.LEVEL: level.Level(),
    }
    game.setup_states(state_dict, c.MAIN_MENU)
    game.main()


if __name__ == "__main__":
    main()
