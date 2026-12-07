import pygame
import random
from setup import colors, font, snake, clock
from agent import get_move

white, black, red, green, blue = colors()

def score(dis, score_value):
    value = font().render("Score: " + str(score_value), True, white)
    dis.blit(value, [0, 0])

def draw_snake(dis, snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, green, [x[0], x[1], snake_block, snake_block])

def gameLoop(dis, ai=True):
    dis_width = dis.get_width()
    dis_height = dis.get_height()
    snake_block, snake_speed = snake()
    font_style = font()
    my_clock = clock()

    game_over = False
    game_close = False

    x1 = dis_width // 2
    y1 = dis_height // 2

    x1_change = 0
    y1_change = 0

    snake_List = []
    Length_of_snake = 1

    foodx = random.randrange(0, dis_width - snake_block, snake_block)
    foody = random.randrange(0, dis_height - snake_block, snake_block)

    while not game_over:
        # AI posts a synthetic KEYDOWN so the existing keyboard handler will run
        if ai:
            dx, dy = get_move(int(x1), int(y1), foodx, foody, x1_change, y1_change, snake_block)
            key_map = {
                (-snake_block, 0): pygame.K_a,
                (snake_block, 0): pygame.K_d,
                (0, -snake_block): pygame.K_w,
                (0, snake_block): pygame.K_s,
            }
            key = key_map.get((dx, dy))
            if key is not None:
                evt = pygame.event.Event(pygame.KEYDOWN, {"key": key, "is_ai": True})
                pygame.event.post(evt)

        while game_close:
            message = font_style.render("You Lost! Press C-Play or Q-Quit", True, red)
            dis.blit(message, [dis_width / 6, dis_height / 3])
            score(dis, Length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        x1 = dis_width // 2
                        y1 = dis_height // 2
                        x1_change = 0
                        y1_change = 0
                        snake_List = []
                        Length_of_snake = 1
                        foodx = random.randrange(0, dis_width - snake_block, snake_block)
                        foody = random.randrange(0, dis_height - snake_block, snake_block)
                        game_close = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            # allow real player keys (ai=False) OR synthetic AI keydowns (is_ai=True)
            if event.type == pygame.KEYDOWN and (not ai or getattr(event, "is_ai", False)):
                if event.key == pygame.K_a:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_d:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_w:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_s:
                    y1_change = snake_block
                    x1_change = 0

        if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:
            game_close = True
        x1 += x1_change
        y1 += y1_change

        dis.fill(black)
        pygame.draw.rect(dis, red, [foodx, foody, snake_block, snake_block])
        snake_Head = [int(x1), int(y1)]

        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        draw_snake(dis, snake_block, snake_List)
        score(dis, Length_of_snake - 1)
        pygame.display.update()

        if int(x1) == foodx and int(y1) == foody:
            foodx = random.randrange(0, dis_width - snake_block, snake_block)
            foody = random.randrange(0, dis_height - snake_block, snake_block)
            Length_of_snake += 1

        my_clock.tick(snake_speed)

    pygame.quit()
    quit()