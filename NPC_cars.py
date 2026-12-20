"""
Author: ALDA 1405.9.27
"""

import pygame
import random


class NpcCars:
    def __init__(self):
        self.HEIGHT = pygame.display.Info().current_h
        self.npc_car_speed = 5
        self.all_car_types = [
            "Ambulance.png",
            "Blue_nisan.png",
            "Blue_supra.png",
            "BMW.png",
            # "Green_supra.png",
            "Military_truck.png",
            "Police.png",
            "Purple_car.png",
            "Red_car.png",
            "Taxi.png",
            "Truck.png",
            "Van.png",
            "White_car.png",
            "Yellow_cAR.png",
        ]

        self.spawn_pos = [80, 160, 240, 320]

        self.npc_car_surface = pygame.image.load(
            f"images/{random.choice(self.all_car_types)}"
        )
        self.npc_car_surface = pygame.transform.scale(self.npc_car_surface, (50, 100))

        self.npc_car_rect = self.npc_car_surface.get_rect(
            center=(random.choice(self.spawn_pos), -100)
        )

    def spawn_npc_car(self, screen):
        screen.blit(self.npc_car_surface, self.npc_car_rect)

    def npc_car_moving_update(self):
        self.npc_car_rect.y += self.npc_car_speed

    def is_out_of_screen(self):
        return self.npc_car_rect.y > self.HEIGHT
