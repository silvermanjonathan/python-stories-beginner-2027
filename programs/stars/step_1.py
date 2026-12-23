import pygame

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)

X = 0
Y = 1
SIZE = 2
GLOW = 3

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry night")
clock = pygame.time.Clock()

star = [400, 300, 60, 250]

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    star[GLOW] = star[GLOW] - 2

    # draw
    screen.fill(SKY)
    color = (star[GLOW], star[GLOW], star[GLOW])
    pygame.draw.circle(screen, color, (star[X], star[Y]), star[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
