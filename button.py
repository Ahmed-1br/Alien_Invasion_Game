import pygame.font

class Button:
    """Create a button for the game."""

    def __init__(self, ai_game, msg):
        """Initialize the button's appearance."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        self.width, self.height = 260, 65
        self.button_color = (85, 25, 150)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont("arial", 40, bold=True)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Render the message and center it on the button."""
        self.msg_image = self.font.render(
            msg, True, self.text_color, self.button_color
        )
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Draw the button and message."""
        pygame.draw.rect(self.screen, self.button_color, self.rect, border_radius=15)
        pygame.draw.rect(self.screen, (190, 100, 255), self.rect, width=3, border_radius=15)
        self.screen.blit(self.msg_image, self.msg_image_rect)