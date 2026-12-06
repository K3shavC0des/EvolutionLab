from pathlib import Path

import numpy
import pygame
import time
from SETTINGS import *

class Animal:
    instances = []
    _base_image = pygame.image.load(Path(__file__).parent / 'assets' / 'animal.png')

    def __init__(
        self,
        alive: bool = True,
        name: str = "",
        health: int = 100,
        speed: int = PLAYER_SPEED,
        energy: int = 100,
        position: tuple = (0, 0),
        radius: int = 25,
        showDirection: bool = False,
        movement_mode: str = "orthogonal"
    ):
        self.alive = alive
        self.name = name
        self.health = health
        self.speed = speed
        self.energy = energy
        self.radius = radius
        self.image = None
        self._image_radius = None
        self.movement_direction = numpy.random.uniform(-20, 20, size=2)
        self.turn_amount = 0
        self.direction_timer = CHANGE_INTERVAL
        self.position = numpy.array(position, dtype=float)
        self.showDirection = showDirection
        self.movement_mode = movement_mode
    
        

        #These three things are being called right now not for their normal actions
        #but actually because of the checks, it sets the health, energy and speed within their normal limtis

        self.change_health(0)
        self.change_energy(0)
        self.change_speed(0)

        Animal.instances.append(self)

    @property
    def x(self):
        return self.position[0]

    @property
    def y(self):
        return self.position[1]

    
    def draw(self, screen):
        if self.alive:
            radius = round(self.radius)
            if self._image_radius != radius:
                # The PNG was drawn with a body radius of 25 pixels.
                size = self._base_image.get_width() * radius / 25
                size = round(size)
                if size < 1:
                    size = 1
                source_image = self._base_image.copy()
                # Make the baked-in green shadow transparent before scaling.
                with pygame.PixelArray(source_image) as pixels:
                    pixels.replace((117, 145, 89, 255), (0, 0, 0, 0))
                self.image = pygame.transform.smoothscale(source_image, (size, size))
                self._image_radius = radius

            rect = self.image.get_rect(center=(round(self.x), round(self.y)))
            screen.blit(self.image, rect)

            if self.showDirection:
                starting_point = self.position
                ending_point = starting_point + self.movement_direction * self.speed
                if self.movement_mode == "orthogonal": pygame.draw.aaline(screen, "blue", starting_point, ending_point)
                if self.movement_mode == "random": pygame.draw.aaline(screen, "red", starting_point, ending_point)

    def kill(self):
        self.health = 0
        self.alive = False

    def set_position(self, position):
        self.position = numpy.array(position, dtype=float)

    def change_position(self, change_vector):
        new_position = numpy.add(self.position, change_vector)

        # Repeat the offset checks if a step crosses the map more than once.
        while new_position[0] < 0 or new_position[0] >= SCREEN_X:
            x_offset = SCREEN_X - new_position[0]

            if new_position[0] < 0:
                new_position[0] = SCREEN_X + new_position[0]
            else:
                new_position[0] = -x_offset

        while new_position[1] < 0 or new_position[1] >= SCREEN_Y:
            y_offset = SCREEN_Y - new_position[1]

            if new_position[1] < 0:
                new_position[1] = SCREEN_Y + new_position[1]
            else:
                new_position[1] = -y_offset

        self.position = new_position

    def change_health(self, amount):
        self.health += amount

        if self.health > 100:
            self.health = 100

        if self.health <= 0:
            self.kill()

    def change_energy(self, amount):
        self.energy += amount

        if self.energy > 100:
            self.energy = 100

        if self.energy < 0:
            self.energy = 0

    def change_speed(self, amount):
        self.speed += amount



        

