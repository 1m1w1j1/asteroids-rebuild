from typing import ClassVar, cast

import pygame
from spritegroup import SpriteGroup, SpriteInitializer

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: ClassVar[tuple[SpriteGroup[pygame.sprite.Sprite], ...]]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            initialize = cast(SpriteInitializer, pygame.sprite.Sprite.__init__)
            initialize(self, *self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity: pygame.Vector2 = pygame.Vector2(0, 0)
        self.radius: float = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass
    def collides_with(self, other: "CircleShape") -> bool:
        distance = self.position.distance_to(other.position)
        combined_radius = self.radius + other.radius
        return distance <= combined_radius