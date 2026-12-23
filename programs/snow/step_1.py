import pygame

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
WHITE = (255, 255, 255)
FALL = 2

X = 0
Y = 1
SIZE = 2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snowfall")
clock = pygame.time.Clock()

flake = [400, 0, 12]

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    flake[Y] = flake[Y] + FALL

    if flake[Y] > HEIGHT:
        flake[Y] = 0

    # draw
    screen.fill(SKY)
    pygame.draw.circle(screen, WHITE, (flake[X], flake[Y]), flake[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
