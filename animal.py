from itertools import count
from pathlib import Path
from neural_network import create_neural_network
import random
import pygame
from settings import *

class Animal:
    instances = []
    _name_numbers = count(1)
    _base_image = pygame.image.load(Path(__file__).parent / 'assets' / 'animal.png')

    @classmethod
    def reset_population(cls):
        cls.instances.clear()
        cls._name_numbers = count(1)

    def __init__(
        self,
        alive: bool = True,
        name: str | None = None,
        health: int = INITIAL_ANIMAL_HEALTH,
        speed: int = ANIMAL_SPEED,
        energy: int = INITIAL_ANIMAL_ENERGY,
        position: tuple = (0, 0),
        radius: int = ANIMAL_RADIUS,
        show_direction: bool = False,
        movement_mode: str = DEFAULT_MOVEMENT_MODE,
        generation: int = 0,
        parent = None
    ):
        self.alive = alive
        self.name = f"Animal {next(Animal._name_numbers)}" if name is None else name
        self.health = health
        self.max_speed = speed
        self.speed = self.max_speed * 0.5  #start the player moving at half speed  
        self.energy = energy
        self.radius = radius
        self.image = None
        self._image_radius = None
        self.movement_direction = pygame.Vector2(
            random.uniform(-20, 20),
            random.uniform(-20, 20),
        )
        self.turn_amount = 0
        self.direction_timer = MOVEMENT_CHANGE_INTERVAL
        self.position = pygame.Vector2(position[0], position[1])
        self.show_direction = show_direction
        self.movement_mode = movement_mode
        network = create_neural_network(NEURAL_NETWORK_DIMENSIONS)
        self.weights = network[1]
        self.biases = network[2]
        self.generation = generation
        self.parent = parent
        self.children = []
        
    
        

        #These three things are being called right now not for their normal actions
        #but actually because of the checks, it sets the health, energy and speed within their normal limtis

        self.change_health(0)
        self.change_energy(0)
        self.change_speed(0)

        Animal.instances.append(self)

    @property
    def x(self):
        return self.position.x

    @property
    def y(self):
        return self.position.y
    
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

            if self.show_direction:
                starting_point = self.position
                ending_point = starting_point + self.movement_direction * self.speed
                if self.movement_mode == "orthogonal": pygame.draw.aaline(screen, "blue", starting_point, ending_point)
                if self.movement_mode == "random": pygame.draw.aaline(screen, "red", starting_point, ending_point)

    def kill(self):
        self.health = 0
        self.alive = False
        self.instances.remove(self)

    def set_position(self, position):
        self.position = pygame.Vector2(position[0], position[1])

    def change_position(self, change_vector):
        new_position = self.position + pygame.Vector2(change_vector[0], change_vector[1])

        # Repeat the offset checks if a step crosses the map more than once.
        while new_position.x < 0 or new_position.x >= SCREEN_X:
            x_offset = SCREEN_X - new_position.x

            if new_position.x < 0:
                new_position.x = SCREEN_X + new_position.x
            else:
                new_position.x = -x_offset

        while new_position.y < 0 or new_position.y >= SCREEN_Y:
            y_offset = SCREEN_Y - new_position.y

            if new_position.y < 0:
                new_position.y = SCREEN_Y + new_position.y
            else:
                new_position.y = -y_offset

        self.position = new_position

    def change_health(self, amount):
        self.health += amount

        if self.health > 100:
            self.health = 100

        if self.health <= 0:
            self.kill()

    def change_energy(
        self, amount, screen=None, *,
        starting_energy=INITIAL_ANIMAL_ENERGY,
        mutation_rate=MUTATION_RATE,
        mutation_strength=MUTATION_STRENGTH,
    ):
        self.energy += amount

        if self.energy > 100:
            self.energy = 50
            if screen:
                child = Animal(position=ANIMAL_SPAWN_POINT, energy=starting_energy,
                       show_direction=SHOW_DIRECTION_ON_START,
                       generation=self.generation+1,
                       parent=self)
                child.weights = [layer.copy() for layer in self.weights]
                child.biases = [layer.copy() for layer in self.biases]

                for layer in child.weights + child.biases:
                    for index in range(layer.size):
                        if random.random() < mutation_rate:
                            layer.flat[index] += random.gauss(0, mutation_strength)

                self.children.append(child)

        if self.energy < 0:
            self.energy = 0
            self.kill()

    def change_speed(self, amount):
        self.speed += amount

    def remove(self):
        self.instances.remove(self)

    def print_stats(self):
        print(f"{self.name}, Energy: {self.energy}")

    