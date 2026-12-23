import random
import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
TILE = 20
FPS = 8
BG = (244, 240, 230)
SNAKE = (29, 91, 57)
FOOD = (190, 60, 40)
DEAD = (120, 120, 120)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

snake = [[100, 200], [80, 200], [60, 200]]
step_x = TILE
step_y = 0
food = [300, 200]
playing = 1
color = SNAKE

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP and step_y == 0:
            step_x = 0
            step_y = -TILE
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN and step_y == 0:
            step_x = 0
            step_y = TILE
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT and step_x == 0:
            step_x = -TILE
            step_y = 0
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT and step_x == 0:
            step_x = TILE
            step_y = 0

    head = [snake[0][0] + step_x, snake[0][1] + step_y]
    if head[0] < 0 or head[0] > WIDTH - TILE:
        playing = 0
    if head[1] < 0 or head[1] > HEIGHT - TILE:
        playing = 0
    if head in snake:
        playing = 0
    if playing == 0:
        color = DEAD

    if playing == 1:
        snake.insert(0, head)
    if playing == 1 and head == food:
        food = [random.randrange(0, WIDTH, TILE), random.randrange(0, HEIGHT, TILE)]
        print(f"length {len(snake)}")
    elif playing == 1:
        snake.pop()

    screen.fill(BG)
    pygame.draw.rect(screen, FOOD, (food[0], food[1], TILE - 2, TILE - 2))
    for part in snake:
        pygame.draw.rect(screen, color, (part[0], part[1], TILE - 2, TILE - 2))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
