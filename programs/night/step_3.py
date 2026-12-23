import pygame

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
MOON = (255, 255, 224)
HILL = (34, 139, 34)
GROUND = (1, 50, 32)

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

    pygame.draw.circle(screen, MOON, (650, 120), 50)
    pygame.draw.circle(screen, HILL, (200, 500), 180)
    pygame.draw.rect(screen, GROUND, (0, 480, WIDTH, 120))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
