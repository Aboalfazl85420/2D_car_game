"""
Author: ALDA 1405.9.27
"""

import pygame
import random


class Coin:
    def __init__(self):
        self.golden_coin_surface = pygame.image.load("images/Golden_coin.png")
        self.silver_coin_surface = pygame.image.load("images/Silver_coin.png")
        self.golden_coin_surface = pygame.transform.scale(
            self.golden_coin_surface, (50, 50)
        )
        self.silver_coin_surface = pygame.transform.scale(
            self.silver_coin_surface, (50, 50)
        )

        self.silver_coin_rect = self.silver_coin_surface.get_rect(
            center=(random.randint(80, 320), random.randint(50, 700))
        )

        self.golden_coin_rect = self.silver_coin_surface.get_rect(
            center=(random.randint(80, 320), random.randint(50, 700))
        )

    def spawn_silver_coin(self, screen):
        screen.blit(self.silver_coin_surface, self.silver_coin_rect)

    def spawn_golden_coin(self, screen):
        screen.blit(self.golden_coin_surface, self.golden_coin_rect)

    def is_picked_up(self, player, coin):
        return player.colliderect(coin)
