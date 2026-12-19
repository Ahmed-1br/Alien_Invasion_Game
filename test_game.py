"""
Program Name: Milky-way Protectors - Track 2
Author: Ahmed Ibrahim
Purpose: Test game settings and statistics.
Date Updated: December 18, 2026
"""

import pytest
from types import SimpleNamespace
from settings import Settings
from game_stats import GameStats

def test_starting_lives():
    settings = Settings()
    assert settings.ship_limit == 3

def test_starting_score():
    game = SimpleNamespace(settings=Settings())
    stats = GameStats(game)
    assert stats.score == 0

def test_starting_level():
    game = SimpleNamespace(settings=Settings())
    stats = GameStats(game)
    assert stats.level == 1

def test_reset_stats():
    game = SimpleNamespace(settings=Settings())
    stats = GameStats(game)

    stats.score = 500
    stats.level = 3
    stats.ships_left = 1

    stats.reset_stats()

    assert stats.score == 0
    assert stats.level == 1
    assert stats.ships_left == 3

def test_increase_speed():
    settings = Settings()
    settings.increase_speed()

    assert settings.ship_speed == pytest.approx(1.65)
    assert settings.bullet_speed == pytest.approx(2.2)
    assert settings.alien_speed == pytest.approx(1.1)

def test_reset_speed():
    settings = Settings()
    settings.increase_speed()
    settings.initialize_dynamic_settings()

    assert settings.ship_speed == (1.5)
    assert settings.bullet_speed == (2.0)
    assert settings.alien_speed == (1.0)
