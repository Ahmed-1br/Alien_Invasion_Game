"""
Program Name: Milky-way Protectors - Track 2
Author: Ahmed Ibrahim
Purpose: Demostrate the cutom ship, galaxy background, purple laser, and firing sound for Milestone 1.
Starter Code: Excisting Alien invasion class tutorial project
Date Updated: November 15, 2026
"""

import sys
import pygame
from settings import Settings
from ship import Ship
from pygame.sprite import Group
from bullet import Bullet
from alien import Alien
from time import sleep
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard
from pathlib import Path



class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game and create game resources."""
        pygame.init()
        pygame.mixer.init()
        laser_path = Path(__file__).resolve().parent / "sounds" / "laser.wav"
        self.laser_sound = pygame.mixer.Sound(str(laser_path))
        self.laser_sound.set_volume(0.35)
        explosion_path = Path(__file__).resolve().parent / "sounds" / "explosion.wav"
        self.explosion_sound = pygame.mixer.Sound(str(explosion_path))
        self.explosion_sound.set_volume(0.45)

        #Load additional game sounds
        sound_dir = Path(__file__).resolve().parent / "sounds"
        play_button_path = sound_dir / "play_button.wav"
        self.play_button_sound = pygame.mixer.Sound(str(play_button_path))
        self.play_button_sound.set_volume(0.50)
        background_music_path = sound_dir / "background_music.wav"
        self.background_music = pygame.mixer.Sound(str(background_music_path))
        self.background_music.set_volume(0.25)
        game_over_path = sound_dir / "game_over.wav"
        self.game_over_sound = pygame.mixer.Sound(str(game_over_path))
        self.game_over_sound.set_volume(0.50)

        self.settings = Settings()
        self.stats = GameStats(self)
        self.game_active = False
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Milky-way Protectors - Track 2")
        background_path = Path(__file__).resolve().parent / "images" / "galaxy.png"
        self.background = pygame.image.load(str(background_path)).convert()
        self.background = pygame.transform.smoothscale(
            self.background, self.screen.get_size()
        )
        self.bg_color = (230, 230, 230)
        self.ship = Ship(self)
        self.bullets = Group()
        self.aliens = Group()
        self._create_fleet()
        self.play_button = Button(self, "Play")
        self.sb = Scoreboard(self)

    def run_game(self):
        """Run the main game loop."""
        clock = pygame.time.Clock()

        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                
            self._update_screen()
            clock.tick(60)


    def _update_bullets(self):
        """Move bullets, remove old bullets, and check collisions."""
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        """Remove lasers and enemies when they collide."""
        hits = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )
        if hits:
            self.explosion_sound.play()

            for aliens in hits.values():
                self.stats.score += 50 * len(aliens)

            self.sb.prep_score()

            if self.stats.score > self.stats.high_score:
                self.stats.high_score = self.stats.score
                self.sb.prep_high_score()

        if not self.aliens:
            self.bullets.empty()
            self.stats.level += 1
            self.sb.prep_level()
            self._create_fleet()



    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:  # Limit the number of bullets on screen
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.laser_sound.play()


    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._check_play_button(event.pos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
                elif event.key == pygame.K_SPACE:
                    self._fire_bullet()
                elif event.key == pygame.K_q:
                    sys.exit()
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = False
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = False

    def _check_play_button(self, mouse_pos):
        """Start a fresh game when Play is clicked."""
        if not self.game_active and self.play_button.rect.collidepoint(mouse_pos):
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_high_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            self.ship.moving_left = False
            self.ship.moving_right = False
            self.game_active = True
            self.game_over_sound.stop()
            self.play_button_sound.play()
            self.background_music.stop()
            self.background_music.play(-1)

    def _update_aliens(self):
        """Move aliens and check for collisions with the ship."""
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        else:
            self._check_aliens_bottom()

    def _ship_hit(self):
        """Respond to the ship being hit by an alien."""
        
        self.stats.ships_left -= 1
        self.sb.prep_ships()


        self.aliens.empty()
        self.bullets.empty()

        self.ship.moving_right = False
        self.ship.moving_left = False

        if self.stats.ships_left > 0:
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)
            self.background_music.stop()
            self.game_over_sound.play()

    def _check_aliens_bottom(self):
        """Check whether any aliens have reached the screen bottom."""
        screen_rect = self.screen.get_rect()
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit()
                break

    def _check_fleet_edges(self):
        """Change direction when any alien reaches an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the fleet and reverse its direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _create_fleet(self):
        """Create a V-shaped fleet with it point toward the player."""
        alien_width = Alien(self).rect.width
        center_x = (self.screen.get_width() - alien_width) // 2

        self._create_alien(center_x, 215)

        for step in range(1, 4):
            offset = step * (alien_width + 30)
            y_position = 215 - step * 45
            self._create_alien(center_x - offset, y_position)
            self._create_alien(center_x + offset, y_position)


    def _create_alien(self, x_position, y_position):
        """Create an alien and add it to the fleet."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _update_screen(self):
        """Draw the background, player ship, and active lasers."""
        self.screen.blit(self.background, (0, 0))
        self.ship.blitme()

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()

        self.aliens.draw(self.screen)
        self.sb.show_score()


        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()