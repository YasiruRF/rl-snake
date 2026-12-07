import pygame
from setup import colors, size, snake
from logic import gameLoop
pygame.init()

dis = size()
white, black, red, green, blue = colors()
snake_block, snake_speed = snake()

# launch with AI enabled; set ai=False to play manually
gameLoop(dis, ai=True)