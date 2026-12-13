import random
import pygame
import numpy
from settings import *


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


def move_randomly(animals, dt):
    for animal in animals.copy():
        move_animal_randomly(animal, dt)

#As of right now this is not efficent at all!! it checks with EVERY food, this could get slow fast
def find_nearest_food(animal, food_list, vision_range, screen):
    closest_food = None
    closest_distance = vision_range
    for food in food_list:
        distance = animal.position.distance_to(food.position)
        if distance < closest_distance:
            closest_distance = distance
            closest_food = food
    return closest_food

def point_at_food(animal, food, dt):
    orthogonal_heading = food.position - animal.position
    animal.direction_timer -= dt
    animal.movement_direction += orthogonal_heading * 0.1 * dt
    animal.direction_timer = MOVEMENT_CHANGE_INTERVAL

    #normalize the vector
    length = animal.movement_direction.length()
    if length > 0:
        animal.movement_direction.normalize_ip()

    #apply the change
    animal.change_position(
        animal.movement_direction * animal.speed * dt
    )

    animal.change_energy(-ENERGY_DRAIN_PER_SECOND * dt)
    if animal.alive and animal.energy <= 0:
        animal.kill()

def get_sensor_inputs(animal, closest_food, vision_range):
    energy = animal.energy / 100 #we divide it by 100 so we get a percentage

    if closest_food is None: #if no food we have no data and only send energy over
        return [0, 0, 0, energy]

    heading = numpy.array(animal.movement_direction) # get the direction and convert it into an numpy array
    heading_length = numpy.linalg.norm(heading) #get the length of the heading
    if heading_length > 0: # if its not 0, then just normalize the heading
        heading = heading / heading_length

    food_offset = numpy.array(closest_food.position - animal.position) # we get the relative position to the player so we can do dot and 2d cross product on them

    hx, hy = heading # unpacking the direction
    sideways_direction = numpy.array([-hy, hx]) # we need this for turning it 90 degrees so we can get both forward and sideways displacment

    forward = numpy.dot(heading, food_offset) / vision_range #dot product projects the food onto the players heading and tells us how much forward we need to go 
    sideways = numpy.dot(sideways_direction, food_offset) / vision_range #2d cross product is actually just the dot product but with the original player heading rotated 90 degrees (in this case that is clockwise) so as to get the other offset 

    return [1, float(forward), float(sideways), energy]

def move_from_network(animal, turn_output, speed_output, dt, *, energy_drain=ENERGY_DRAIN_PER_SECOND):
    animal.movement_direction = animal.movement_direction.rotate(turn_output * 120 * dt)
    #normalization
    animal.movement_direction = animal.movement_direction / numpy.linalg.norm(animal.movement_direction)
    animal.speed = (speed_output + 1)/2 * animal.max_speed
    animal.change_position(animal.movement_direction * animal.speed * dt)
    animal.change_energy(-energy_drain * dt)
    
    