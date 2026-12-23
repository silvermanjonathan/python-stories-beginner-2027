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

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

snake = [[100, 200], [80, 200], [60, 200]]
step_x = TILE
step_y = 0
food = [300, 200]

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            step_x = 0
            step_y = -TILE
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            step_x = 0
            step_y = TILE
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            step_x = -TILE
            step_y = 0
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            step_x = TILE
            step_y = 0

    head = [snake[0][0] + step_x, snake[0][1] + step_y]
    snake.insert(0, head)
    if head == food:
        food = [random.randrange(0, WIDTH, TILE), random.randrange(0, HEIGHT, TILE)]
        print(f"length {len(snake)}")
    else:
        snake.pop()

    screen.fill(BG)
    pygame.draw.rect(screen, FOOD, (food[0], food[1], TILE - 2, TILE - 2))
    for part in snake:
        pygame.draw.rect(screen, SNAKE, (part[0], part[1], TILE - 2, TILE - 2))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
