import sys
from cmath import log
from multiprocessing.pool import AsyncResult

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    pygame.init()
    fps = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    screen_width = SCREEN_WIDTH
    screen_height = SCREEN_HEIGHT
    print("Starting Asteroids with pygame version: ", pygame.version.ver)
    print("Screen width:", screen_width)
    print("Screen height:", screen_height)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    player = Player(x, y)
    asteroidfield = AsteroidField()

    while True:
        log_state()

        # fps.tick(60)  # do not need to call tick here
        dt = fps.tick(60) / 1000
        # the object we want to fill is the screen variable we made at the head of this main function, no need to call surface or pygame here.
        screen.fill("black")
        # player.draw(screen)
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen)
        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        for a in asteroids:
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(s)
                    a.split()

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


if __name__ == "__main__":
    main()
