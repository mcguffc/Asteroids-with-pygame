import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    screen_width = SCREEN_WIDTH
    screen_height = SCREEN_HEIGHT
    print("Starting Asteroids with pygame version: ", pygame.version.ver)
    print("Screen width:", screen_width)
    print("Screen height:", screen_height)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black") # the object we want to fill is the screen variable we made at thead of this main function, no need to call surface or pygame here.
        pygame.display.flip()


if __name__ == "__main__":
    main()
