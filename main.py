import os
import pygame
from controller.game_controller import GameController

os.environ["SDL_AUDIODRIVER"] = "dummy"

def main():
    pygame.init()
    pygame.mixer.init()
    pygame.display.set_caption("Projet Python - Jeu de course 2D")

    controller = GameController()
    controller.run()

    pygame.quit()


if __name__ == "__main__":
    main()
