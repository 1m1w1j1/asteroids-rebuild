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
from spritegroup import SpriteGroup, make_group

def main() -> None:
    pygame.init()
    updatable: SpriteGroup[pygame.sprite.Sprite] = make_group(pygame.sprite.Sprite)
    drawable: SpriteGroup[CircleShape] = make_group(CircleShape)
    asteroids: SpriteGroup[Asteroid] = make_group(Asteroid)
    shots: SpriteGroup[Shot] = make_group(Shot)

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
        for sprite in drawable:
            sprite.draw(screen)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for asteroid in asteroids:
            for shot in shots:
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
