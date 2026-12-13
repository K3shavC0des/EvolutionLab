from pathlib import Path
import random
import pygame
from settings import *



class Food:
    _base_image = pygame.image.load(Path(__file__).parent / 'assets' / 'food.png')
    _image_bounds = _base_image.get_bounding_rect()
    _base_image = _base_image.subsurface(_image_bounds).copy()
    instances=[]
    def __init__(
        self,
        radius: int = FOOD_RADIUS,
        position: tuple = None,
        nutrition_value: int = FOOD_NUTRITION
    ):
        self.radius = radius
        diameter = radius * 2
        diameter = round(diameter)
        if diameter < 1:
            diameter = 1
        self.image = pygame.transform.smoothscale(self._base_image, (diameter, diameter))
        if position is None:
            position = pygame.Vector2(
                random.randrange(radius, SCREEN_X - radius),
                random.randrange(radius, SCREEN_Y - radius),
            )
        self.position = pygame.Vector2(position[0], position[1])
        self.nutrition_value = nutrition_value
        self.instances.append(self)

    @property
    def x(self):
        return self.position.x
    
    @property
    def y(self):
        return self.position.y

    def draw(self, screen):
        rect = self.image.get_rect(center=(round(self.x), round(self.y)))
        screen.blit(self.image, rect)

    def remove(self):
        self.instances.remove(self)

    