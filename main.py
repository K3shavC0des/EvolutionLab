import pygame
import numpy
from SETTINGS import *
from Animal import Animal
from Food import Food
from Background import create_background
from RandomMovement import RandomMovement

pygame.init()
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y))
clock = pygame.time.Clock()
running = True

background = create_background(SCREEN_X, SCREEN_Y)
spawn_point = (SCREEN_X / 2, SCREEN_Y / 2)

#Spawning players
for i in range(INTITAL_PLAYERS):
    Animal(name=i, position=(spawn_point), showDirection=True, movement_mode="orthogonal")

#Spawning Food
for i in range(INITIAL_FOOD):
    Food()
    print(Food.instances)

while running:
    player_list = Animal.instances
    food_list = Food.instances 
    dt = clock.tick(60) / 1000

    #keybinds
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            #enable/disable direction
            if event.key == pygame.K_w:
                for player in player_list:
                    if player.showDirection: player.showDirection = False
                    elif not player.showDirection: player.showDirection = True    


    #Random player movement
    RandomMovement(player_list=player_list, dt=dt)
    
    #Layer 0
    screen.blit(background, (0, 0)) 
    #Layer 1
    for food in food_list:
        food.place(screen)
    #Layer 2
    for player in player_list:
        player.draw(screen)

    
    pygame.display.flip()

pygame.quit()