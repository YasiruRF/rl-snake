import pygame

def colors():
    white = (255, 255, 255)
    black = (0, 0, 0)
    red = (213, 50, 80)
    green = (0, 255, 0)
    blue = (50, 153, 213)
    return white, black, red, green, blue

def size():
    dis_width = 500
    dis_height = 500
    dis = pygame.display.set_mode((dis_width, dis_height))
    return dis

def snake():
    snake_block = 10
    snake_speed = 50
    return snake_block, snake_speed

def font():
    return pygame.font.SysFont("bahnschrift", 25)

def clock():
    return pygame.time.Clock()