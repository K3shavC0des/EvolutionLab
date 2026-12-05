import pygame
import numpy
from SETTINGS import SCREEN_X, SCREEN_Y, CHANGE_SPEED, CHANGE_INTERVAL
from Animal import Animal
from Background import create_background


pygame.init()
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y))
clock = pygame.time.Clock()
running = True

background = create_background(SCREEN_X, SCREEN_Y)
spawn_point = (SCREEN_X / 2, SCREEN_Y / 2)




i = Animal(name="i", position=(spawn_point), showDirection=True)
for i in range(100):
    Animal(name=i, position=(spawn_point), showDirection=True, movement_mode="orthogonal")
    
while running:
    player_list = Animal.instances
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                for player in player_list:
                    if player.showDirection: player.showDirection = False
                    elif not player.showDirection: player.showDirection = True    

    for player in player_list:
        player.direction_timer -= dt

        # Choose a turning rate when the timer expires.
        if player.direction_timer <= 0:
            if player.movement_mode == "orthogonal":
                player.turn_amount = numpy.random.uniform(-2, 2)
            elif player.movement_mode == "random":
                change_vector = numpy.random.uniform(-CHANGE_SPEED, CHANGE_SPEED, size=2)
                player.movement_direction += change_vector

            player.direction_timer = CHANGE_INTERVAL

        # Apply a small perpendicular turn every frame.
        if player.movement_mode == "orthogonal":
            direction = player.movement_direction
            orthogonal = numpy.array([-direction[1], direction[0]])
            player.movement_direction += orthogonal * player.turn_amount * dt

        # Normalize before moving, including on the first frame.
        length = numpy.linalg.norm(player.movement_direction)
        if length > 0:
            player.movement_direction /= length

        #apply the change
        player.change_position(
            player.movement_direction * player.speed * dt
        )
                

        
    screen.blit(background, (0, 0))
    for player in player_list:
        player.draw(screen)

    pygame.display.flip()

pygame.quit()