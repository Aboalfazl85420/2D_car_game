"""
Author: ALDA 1405.9.27
"""

import pygame
from save import SaveScore

class StartMenu:
    def __init__(self):
        self.HEIGHT = pygame.display.Info().current_h
        self.saved_score = SaveScore()
        self.road_surface = pygame.image.load("images/road.png").convert_alpha()
        self.road_surface = pygame.transform.scale(self.road_surface, (400, self.HEIGHT))
        self.text_font = pygame.font.Font(None, 40)
        self.score_font = pygame.font.Font(None, 40)
        self.text_surface = self.text_font.render(F"Press Space to Start", False, "Green")
        self.score_surface = self.text_font.render(F"Top Score: {self.saved_score.top_score['score']}", False, "Gold")
        self.text_rect = self.text_surface.get_rect(center=(200, 400))
        self.score_rect = self.text_surface.get_rect(center=(200, 450))

    def display_start_text(self, screen):
        screen.blit(self.road_surface, (0, 0))
        screen.blit(self.text_surface, self.text_rect)
        screen.blit(self.score_surface, self.score_rect)
