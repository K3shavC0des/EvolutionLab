import random
import pygame
from SETTINGS import *


def move_animal_randomly(animal, dt):
    animal.direction_timer -= dt
    # Choose a turning rate when the timer expires.
    if animal.direction_timer <= 0:
        if animal.movement_mode == "orthogonal":
            animal.turn_amount = random.uniform(-2, 2)
        elif animal.movement_mode == "random":
            change_vector = pygame.Vector2(
                random.uniform(-CHANGE_SPEED, CHANGE_SPEED),
                random.uniform(-CHANGE_SPEED, CHANGE_SPEED),
            )
            animal.movement_direction += change_vector

        animal.direction_timer = MOVEMENT_CHANGE_INTERVAL

    # Apply a small perpendicular turn every frame.
    if animal.movement_mode == "orthogonal":
        direction = animal.movement_direction
        orthogonal = pygame.Vector2(-direction.y, direction.x)
        animal.movement_direction += orthogonal * animal.turn_amount * dt

    # Normalize before moving, including on the first frame.
    length = animal.movement_direction.length()
    if length > 0:
        animal.movement_direction.normalize_ip()

    #apply the change
    animal.change_position(
        animal.movement_direction * animal.speed * dt
    )

    #remove a little bit of energy
    animal.change_energy(-ENERGY_DRAIN_PER_SECOND * dt)
    if animal.alive and animal.energy <= 0:
        animal.kill()


def move_animals_randomly(animals, dt):
    for animal in animals.copy():
        move_animal_randomly(animal, dt)