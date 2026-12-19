"""
Program Name: Milky-Way Protectors - Track 2
Author: Ahmed Ibrahim
Purpose: Initialize and reset game's ship count, score, and level.
Date Updated: December 13, 2026
"""

class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()
        self.high_score = 0

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
        