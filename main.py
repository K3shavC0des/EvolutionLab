from collections import deque
from pathlib import Path
from runpy import run_path

import pygame
from pygame_gui import UIManager, UI_BUTTON_PRESSED, UI_HORIZONTAL_SLIDER_MOVED
from settings import *
from animal import Animal
from food import Food
from gui import HISTORY_SECONDS, PANEL, TOOLBAR_HEIGHT, SimulationGraphs, create_gui, run_setup
from background import create_background
from movement import get_sensor_inputs, move_from_network
from neural_network import forward


def update_simulation(animals, food_items, dt, screen, parameters):
    targets = {}
    for animal in animals.copy():
        closest_food = None
        closest_distance = parameters.vision_range

        for food in food_items.copy():
            distance = animal.position.distance_to(food.position)
            if distance <= animal.radius + food.radius:
                food.remove()
                animal.change_energy(
                    food.nutrition_value,
                    screen=screen,
                    starting_energy=parameters.starting_energy,
                    mutation_rate=parameters.mutation_rate,
                    mutation_strength=parameters.mutation_strength,
                )
            elif distance < closest_distance:
                closest_distance = distance
                closest_food = food

        if closest_food is not None:
            targets[animal] = closest_food

        inputs = get_sensor_inputs(animal, closest_food, parameters.vision_range)
        turn_output, speed_output = forward(inputs, animal.weights, animal.biases)
        move_from_network(animal, turn_output, speed_output, dt, energy_drain=parameters.energy_drain)

    return targets


def run_simulation(screen, background, clock, parameters):
    world_surface = pygame.Surface((SCREEN_X, SCREEN_Y))
    world_area = pygame.Rect(0, TOOLBAR_HEIGHT, screen.get_width(), screen.get_height() - TOOLBAR_HEIGHT)
    world_view = world_surface.get_rect().fit(world_area)
    scaled_world = pygame.Surface(world_view.size)

    dt = 1 / FPS  # Simulated seconds per update
    running = True
    return_to_setup = False
    settings_path = Path(__file__).with_name("settings.py")
    settings_modified = settings_path.stat().st_mtime_ns
    simulation_speed = parameters.initial_speed

    manager = UIManager(screen.get_size())
    pause_button, speed_slider, speed_label, graphs_button, setup_button = create_gui(
        screen.get_size(), manager, simulation_speed
    )
    graphs = SimulationGraphs()
    paused = False
    Animal.reset_population()
    Food.instances.clear()
    for _ in range(parameters.initial_animal_count):
        Animal(position=ANIMAL_SPAWN_POINT, energy=parameters.starting_energy, show_direction=SHOW_DIRECTION_ON_START)
    for _ in range(parameters.initial_food_count):
        Food(nutrition_value=parameters.food_nutrition)

    animals = Animal.instances
    food_items = Food.instances
    food_to_spawn = 0.0
    targets = {}
    simulated_steps = 0
    history = deque([(0, len(animals), len(food_items))], maxlen=HISTORY_SECONDS + 1)

    while running:
        frame_dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if event.type == pygame.KEYDOWN:
                #enable/disable direction
                if event.key == pygame.K_w:
                    for animal in animals:
                        if animal.show_direction: animal.show_direction = False
                        elif not animal.show_direction: animal.show_direction = True

            manager.process_events(event)
            if event.type == UI_BUTTON_PRESSED and event.ui_element is pause_button:
                paused = not paused
                pause_button.set_text("Play" if paused else "Pause")
            elif event.type == UI_BUTTON_PRESSED and event.ui_element is graphs_button:
                graphs.open()
            elif event.type == UI_BUTTON_PRESSED and event.ui_element is setup_button:
                return_to_setup = True
                running = False
                break

            if event.type == UI_HORIZONTAL_SLIDER_MOVED and event.ui_element is speed_slider:
                simulation_speed = round(event.value)
                speed_label.set_text(f"Speed: {simulation_speed}x")

        if not running:
            break

        # Read the new speed when the settings file is saved.
        try:
            modified = settings_path.stat().st_mtime_ns
            if modified != settings_modified:
                settings_modified = modified
                saved_speed = run_path(str(settings_path)).get("SIMULATION_SPEED")
                if type(saved_speed) is int and saved_speed >= 0:
                    simulation_speed = min(saved_speed, MAX_INTERACTIVE_SPEED)
                    speed_slider.set_current_value(simulation_speed, warn=False)
                    speed_label.set_text(f"Speed: {simulation_speed}x")
        except (OSError, SyntaxError):
            pass

        for _ in range(0 if paused else simulation_speed):
            food_to_spawn += parameters.food_spawn_rate * dt
            # Spawn on time even if floating-point rounding leaves the credit just below 1.
            while food_to_spawn >= 1 - 1e-9:
                Food(nutrition_value=parameters.food_nutrition)
                food_to_spawn = max(0.0, food_to_spawn - 1)

            targets = update_simulation(animals, food_items, dt, screen, parameters)
            simulated_steps += 1
            if simulated_steps % FPS == 0:
                history.append((simulated_steps // FPS, len(animals), len(food_items)))

        world_surface.blit(background, (0, 0))
        for food in food_items:
            food.draw(world_surface)
        for animal in animals:
            closest_food = targets.get(animal)
            if closest_food is not None and closest_food in food_items:
                pygame.draw.aaline(world_surface, "red", animal.position, closest_food.position)
            animal.draw(world_surface)
            animal.print_stats()
        screen.fill(PANEL)
        pygame.transform.smoothscale(world_surface, world_view.size, scaled_world)
        screen.blit(scaled_world, world_view)
        graphs.update(history)
        manager.update(frame_dt)
        manager.draw_ui(screen)
        pygame.display.flip()

    graphs.close()
    return return_to_setup


def main():
    pygame.init()
    desktop_width, desktop_height = pygame.display.get_desktop_sizes()[0]
    window_size = (min(SCREEN_X, desktop_width - 32), min(SCREEN_Y + TOOLBAR_HEIGHT, desktop_height - 84))
    screen = pygame.display.set_mode(window_size)
    pygame.display.set_caption("Evolution Simulation")
    clock = pygame.time.Clock()
    background = create_background(SCREEN_X, SCREEN_Y)
    defaults = RunParameters()
    parameters = defaults

    try:
        while True:
            parameters = run_setup(screen, background, clock, defaults, parameters)
            if parameters is None or not run_simulation(screen, background, clock, parameters):
                break
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
