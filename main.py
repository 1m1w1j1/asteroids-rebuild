from collections.abc import Iterable
from typing import cast

import pygame
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from logger import log_state
from player import Player
from logger import log_event
import sys

from shot import Shot

def main() -> None:
    pygame.init()
    # Pygame 2.6.1 group stubs require image/rect, which these custom sprites lack.
    updatable: pygame.sprite.Group = pygame.sprite.Group()
    drawable: pygame.sprite.Group = pygame.sprite.Group()
    asteroids: pygame.sprite.Group = pygame.sprite.Group()
    shots: pygame.sprite.Group = pygame.sprite.Group()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    Player.containers = (updatable, drawable,)
    Asteroid.containers = (asteroids, updatable, drawable,)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable,)
    asteroidfield = AsteroidField()

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        screen.fill("black")

        updatable.update(dt)
        # Each container is populated only by the corresponding sprite class.
        for sprite in cast(Iterable[CircleShape], drawable):
            sprite.draw(screen)
        for asteroid in cast(Iterable[Asteroid], asteroids):
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for asteroid in cast(Iterable[Asteroid], asteroids):
            for shot in cast(Iterable[Shot], shots):
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.display.flip()
        dt = clock.tick(60) / 1000
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
