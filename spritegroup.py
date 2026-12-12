"""Typed views of the group operations used by this game's custom sprites.

Pygame's Group type parameter requires image/rect, even when Group.draw is
never used. These protocols describe the smaller interface we actually use.
"""
from collections.abc import Callable, Iterator
from typing import Protocol, cast

import pygame


class SpriteGroup[T: pygame.sprite.Sprite](Protocol):
    def __iter__(self) -> Iterator[T]: ...

    def update(self, dt: float) -> None: ...


class SpriteInitializer(Protocol):
    def __call__(
        self, sprite: pygame.sprite.Sprite, *groups: SpriteGroup[pygame.sprite.Sprite]
    ) -> None: ...


def make_group[T: pygame.sprite.Sprite](_sprite_type: type[T]) -> SpriteGroup[T]:
    # Only the type view changes; the runtime object is an ordinary pygame Group.
    factory = cast(Callable[[], SpriteGroup[T]], pygame.sprite.Group)
    return factory()
