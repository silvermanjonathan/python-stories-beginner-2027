import pygame

# ---- main variables ----
TILE = 60
WIDTH = 420
HEIGHT = 300
FPS = 60
FLOOR = (244, 240, 230)
WALL = (14, 77, 82)
PLAYER = (190, 60, 40)
COIN = (217, 155, 18)

level = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 2, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1],
    [1, 2, 0, 0, 0, 2, 1],
    [1, 1, 1, 1, 1, 1, 1],
]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

row = 1
col = 1
score = 0

running = 1
while running:
    want_row = row
    want_col = col
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            want_row = row - 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            want_row = row + 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            want_col = col - 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            want_col = col + 1

    if level[want_row][want_col] != 1:
        row = want_row
        col = want_col

    if level[row][col] == 2:
        score = score + 1
        level[row][col] = 2
        print(f"score {score}")

    screen.fill(FLOOR)
    for r in range(5):
        for c in range(7):
            if level[r][c] == 1:
                pygame.draw.rect(screen, WALL, (c * TILE, r * TILE, TILE, TILE))
            if level[r][c] == 2:
                pygame.draw.circle(screen, COIN, (c * TILE + 30, r * TILE + 30), 12)
    pygame.draw.circle(screen, PLAYER, (col * TILE + 30, row * TILE + 30), 20)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
