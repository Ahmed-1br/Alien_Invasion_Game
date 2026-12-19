"""
Program Name: Milky-Way Protectors - Track 2
Author: Ahmed Ibrahim
Purpose: Load, animate, and move enemy sprites for Milestone 2.
Date Updated: December 13, 2026"""

import pygame
from pygame.sprite import Sprite
from pathlib import Path


class Alien(Sprite):
    """Represent one alien in the fleet."""

    def __init__(self, ai_game):
        """Initialize the alien and its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        enemy_path = Path(__file__).resolve().parent / "images" / "enemy_4.png"
        self.image = pygame.image.load(str(enemy_path)).convert_alpha()
        self.rect = self.image.get_rect()

        purple_frame = self.image.copy()
        purple_frame.fill((165, 110, 255), special_flags=pygame.BLEND_RGB_MULT)
        self.animation_frames = (self.image, purple_frame)

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if the alien reaches either screen edge."""
        screen_rect = self.screen.get_rect()
        return (
            self.rect.right >= screen_rect.right
            or self.rect.left <= 0
        )

    def update(self):
        """Move the alien in the fleet's current direction."""
        self.x += (
            self.settings.alien_speed
            * self.settings.fleet_direction
        )
        self.rect.x = self.x
        frame_index = (pygame.time.get_ticks() // 200) % 2
        self.image = self.animation_frames[frame_index]