import sys

import pygame

class AllienInvasion:
    """Overall class to manage game assets and behavior."""

    def _init_(self):
        """Initialize the game, and create game resources."""
        pygame.init()

        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Allien Invasion")

    def _init_(self):
        """Start the main loop for the game."""
        while True:
            # Watch for keyboard