"""
Program Name: Milky-way Protectors - Settings
Author: Ahmed Ibrahim
Purpose: Store the game's settings.
Starter Code: Excisting Alien invasion class tutorial project
Date Updated: November 15, 2026
"""

class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (10, 5, 25)

         #Ship lives.
        self.ship_limit = 3

        #Bullet settings
        self.bullet_width = 8
        self.bullet_height = 24
        self.bullet_color = (170, 40, 255)
        self.bullets_allowed = 3
        
        self.fleet_drop_speed = 10
        self.speedup_scale = 1.1

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Reset speeds and fleet direction for a new game."""
        self.ship_speed = 1.5
        self.bullet_speed = 2.0
        self.alien_speed = 1.0
        self.fleet_direction = 1
        self.alien_points = 50

    def increase_speed(self):
        """Increase the speeds by 10 percent."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale