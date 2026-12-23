import pygame

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Night scene")
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(SKY)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
