import numpy
from SETTINGS import *

def RandomMovement(player_list, dt):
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