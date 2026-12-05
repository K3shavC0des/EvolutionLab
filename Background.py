from pathlib import Path

import pygame


def create_background(width, height):
    image_path = Path(__file__).parent / "assets" / "background.png"
    background = pygame.image.load(image_path)
    if pygame.display.get_surface() is not None:
        background = background.convert()

    if background.get_size() != (width, height):
        background = pygame.transform.smoothscale(background, (width, height))

    return background
