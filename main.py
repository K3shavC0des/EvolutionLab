import pygame
from SETTINGS import *
from Animal import Animal
from Food import Food
from Background import create_background
from Movement import move_animals_randomly

pygame.init()
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y))
clock = pygame.time.Clock()
running = True

background = create_background(SCREEN_X, SCREEN_Y)
spawn_point = ANIMAL_SPAWN_POINT
animals = Animal.instances
food_items = Food.instances
# Spawn animals

for _ in range(INITIAL_ANIMAL_COUNT):
    Animal(position=spawn_point, show_direction=SHOW_DIRECTION_ON_START)

#Spawning Food
for i in range(INITIAL_FOOD_COUNT):
    Food(position=ANIMAL_SPAWN_POINT)

while running:
    animals = Animal.instances
    food_items = Food.instances
    dt = clock.tick(FPS) / 1000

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


    #Random animal movement
    move_animals_randomly(animals=animals, dt=dt)

    #Layer 0
    screen.blit(background, (0, 0)) 
    #Layer 1
    for food in food_items:
        food.draw(screen)
    #Layer 2
    for animal in animals:
        animal.draw(screen)
        animal.print_stats()
        for food in food_items.copy():
            animal_position = pygame.Vector2(animal.x, animal.y)
            food_position = pygame.Vector2(food.x, food.y)

            distance = animal_position.distance_to(food_position)
            if distance <= animal.radius + food.radius:
                #delete object
                food.remove()
                #add energy
                animal.change_energy(food.nutrition_value, screen=screen)

    
    pygame.display.flip()

pygame.quit()