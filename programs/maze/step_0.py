import pygame

# ---- main variables ----
TILE = 60
WIDTH = 420
HEIGHT = 300
FPS = 60
FLOOR = (244, 240, 230)
WALL = (14, 77, 82)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(FLOOR)
    pygame.draw.rect(screen, WALL, (0, 0, 420, 60))
    pygame.draw.rect(screen, WALL, (0, 240, 420, 60))
    pygame.draw.rect(screen, WALL, (0, 60, 60, 180))
    pygame.draw.rect(screen, WALL, (360, 60, 60, 180))
    pygame.draw.rect(screen, WALL, (120, 120, 60, 60))
    pygame.draw.rect(screen, WALL, (240, 120, 60, 60))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
