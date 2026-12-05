import random
import pygame

from SETTINGS import SCREEN_X, SCREEN_Y
class Food:
    def __init__(
        self,
        radius: int = 5,
        location: tuple = (random.randint(5 + SCREEN_X, 5+SCREEN_Y)),
        nutrition_value: int = 4
    ):
        self.radius = radius
        self.location = location
        self.nutrition_value = nutrition_value

    def place(self):
        pass