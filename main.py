from pathlib import Path
from runpy import run_path

import pygame
from settings import *
from animal import Animal
from food import Food
from background import create_background
from movement import get_sensor_inputs, move_from_network
from neural_network import forward


def update_simulation(animals, food_items, dt, screen):
    targets = {}
    for animal in animals.copy():
        closest_food = None
        closest_distance = VISION_RANGE

        for food in food_items.copy():
            distance = animal.position.distance_to(food.position)
            if distance <= animal.radius + food.radius:
                food.remove()
                animal.change_energy(food.nutrition_value, screen=screen)
            elif distance < closest_distance:
                closest_distance = distance
                closest_food = food

        if closest_food is not None:
            targets[animal] = closest_food

        inputs = get_sensor_inputs(animal, closest_food, VISION_RANGE)
        turn_output, speed_output = forward(inputs, animal.weights, animal.biases)
        move_from_network(animal, turn_output, speed_output, dt)

    return targets

pygame.init()
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y))
clock = pygame.time.Clock()
dt = 1 / FPS  # Simulated seconds per update
running = True
settings_path = Path(__file__).with_name("settings.py")
settings_modified = settings_path.stat().st_mtime_ns
simulation_speed = SIMULATION_SPEED

background = create_background(SCREEN_X, SCREEN_Y)
spawn_point = ANIMAL_SPAWN_POINT
animals = Animal.instances
food_items = Food.instances

# Spawn animals
for _ in range(INITIAL_ANIMAL_COUNT):
    animal = Animal(position=spawn_point, show_direction=SHOW_DIRECTION_ON_START)

#Spawning Food
for i in range(INITIAL_FOOD_COUNT):
    Food()

food_to_spawn = 0.0

while running:
    animals = Animal.instances
    food_items = Food.instances
    clock.tick(FPS)

    #keybinds
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            #enable/disable direction
            if event.key == pygame.K_w:
                for animal in animals:
                    if animal.show_direction: animal.show_direction = False
                    elif not animal.show_direction: animal.show_direction = True

    if not running:
        break

    # Read the new speed when the settings file is saved.
    try:
        modified = settings_path.stat().st_mtime_ns
        if modified != settings_modified:
            settings_modified = modified
            saved_speed = run_path(str(settings_path)).get("SIMULATION_SPEED")
            if type(saved_speed) is int and saved_speed >= 0:
                simulation_speed = saved_speed
    except (OSError, SyntaxError):
        pass

    targets = {}
    for _ in range(simulation_speed):
        food_to_spawn += FOOD_SPAWN_RATE * dt
        # Spawn on time even if floating-point rounding leaves the credit just below 1.
        while food_to_spawn >= 1 - 1e-9:
            Food()
            food_to_spawn = max(0.0, food_to_spawn - 1)

        targets = update_simulation(animals, food_items, dt, screen)

    screen.blit(background, (0, 0))
    for food in food_items:
        food.draw(screen)
    for animal in animals:
        closest_food = targets.get(animal)
        if closest_food is not None and closest_food in food_items:
            pygame.draw.aaline(screen, "red", animal.position, closest_food.position)
        animal.draw(screen)
        animal.print_stats()
    pygame.display.flip()


pygame.quit()
