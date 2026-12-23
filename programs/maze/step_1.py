import pygame

# ---- main variables ----
TILE = 60
WIDTH = 420
HEIGHT = 300
FPS = 60
FLOOR = (244, 240, 230)
WALL = (14, 77, 82)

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

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(FLOOR)
    for r in range(5):
        for c in range(7):
            if level[r][c] == 1:
                pygame.draw.rect(screen, WALL, (c * TILE, r * TILE, TILE, TILE))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
