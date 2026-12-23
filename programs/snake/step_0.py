import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
TILE = 20
FPS = 8
BG = (244, 240, 230)
SNAKE = (29, 91, 57)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x = 100
y = 200
step_x = TILE
step_y = 0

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

    x = x + step_x
    y = y + step_y

    screen.fill(BG)
    pygame.draw.rect(screen, SNAKE, (x, y, TILE - 2, TILE - 2))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
