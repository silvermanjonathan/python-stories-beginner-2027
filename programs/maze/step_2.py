import pygame

# ---- main variables ----
TILE = 60
WIDTH = 420
HEIGHT = 300
FPS = 60
FLOOR = (244, 240, 230)
WALL = (14, 77, 82)
PLAYER = (190, 60, 40)

level = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1],
]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

row = 1
col = 1

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            row = row - 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            row = row + 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            col = col - 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            col = col + 1

    screen.fill(FLOOR)
    for r in range(5):
        for c in range(7):
            if level[r][c] == 1:
                pygame.draw.rect(screen, WALL, (c * TILE, r * TILE, TILE, TILE))
    pygame.draw.circle(screen, PLAYER, (col * TILE + 30, row * TILE + 30), 20)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
