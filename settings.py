from dataclasses import dataclass

# Window
SCREEN_X = 1280
SCREEN_Y = 720
FPS = 60
SIMULATION_SPEED = 1  # Simulation updates per drawn frame
MAX_INTERACTIVE_SPEED = 200

# Initial population
INITIAL_ANIMAL_COUNT = 24
ANIMAL_SPAWN_POINT = (SCREEN_X / 2, SCREEN_Y / 2)
SHOW_DIRECTION_ON_START = True

# Animal defaults
INITIAL_ANIMAL_HEALTH = 100
INITIAL_ANIMAL_ENERGY = 70
VISION_RANGE = 220
ANIMAL_RADIUS = 10  # Pixels
ANIMAL_SPEED = 100  # Pixels per second
ENERGY_DRAIN_PER_SECOND = 3.0
NEURAL_NETWORK_DIMENSIONS = [4,2]

# Movement
DEFAULT_MOVEMENT_MODE = "orthogonal"
CHANGE_SPEED = 100
MOVEMENT_CHANGE_INTERVAL = 1.0  # Seconds between direction changes

# Mutation
MUTATION_RATE = 0.25  # Chance per inherited weight or bias
MUTATION_STRENGTH = 0.25  # Standard deviation of the random change

# Food
INITIAL_FOOD_COUNT = 140
FOOD_RADIUS = ANIMAL_RADIUS//2  # Radius in pixels
FOOD_NUTRITION = 25
FOOD_SPAWN_RATE = 2.8  # Pieces per simulated second


@dataclass(frozen=True)
class RunParameters:
    initial_animal_count: int = INITIAL_ANIMAL_COUNT
    initial_food_count: int = INITIAL_FOOD_COUNT
    starting_energy: int = INITIAL_ANIMAL_ENERGY
    vision_range: int = VISION_RANGE
    initial_speed: int = max(1, min(SIMULATION_SPEED, MAX_INTERACTIVE_SPEED))
    food_spawn_rate: float = FOOD_SPAWN_RATE
    food_nutrition: int = FOOD_NUTRITION
    energy_drain: float = ENERGY_DRAIN_PER_SECOND
    mutation_rate: float = MUTATION_RATE
    mutation_strength: float = MUTATION_STRENGTH
