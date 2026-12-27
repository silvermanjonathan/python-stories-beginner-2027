import pygame

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
MOON = (255, 255, 224)
HILL = (40, 110, 60)
NEAR_HILL = (12, 62, 40)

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
    pygame.draw.circle(screen, HILL, (0, 1000), 640)
    pygame.draw.circle(screen, NEAR_HILL, (600, 1300), 830)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
