# Fish tank
# The idea: a diver says hello to the fish in a tank.
# There are many: fish. Each one has an x, a y, a size and a speed.
# There is one: a diver. The arrow keys move the diver.
# At the edge: a fish that leaves on the right comes back on the left.
# When they touch: 1 more hello, and the fish starts again on the left.

import random
import pygame

WIDTH = 800
HEIGHT = 600
BG = (20, 90, 140)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
FISH_COUNT = 12
DIVER_R = 25
DIVER_SPEED = 5

X = 0
Y = 1
SIZE = 2
SPEED = 3


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fish tank")
clock = pygame.time.Clock()

school = []
for i in range(FISH_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(10, 25)
    speed = random.randint(1, 5)
    school.append([x, y, size, speed])

diver = [400, 300]
hellos = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    for fish in school:
        fish[X] = fish[X] + fish[SPEED]
        if fish[X] > WIDTH:
            fish[X] = 0
        gap = distance(fish[X], fish[Y], diver[X], diver[Y])
        if gap < fish[SIZE] + DIVER_R:
            hellos = hellos + 1
            print(f"hellos: {hellos}")
            fish[X] = -100

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        diver[X] = diver[X] - DIVER_SPEED
    if keys[pygame.K_RIGHT]:
        diver[X] = diver[X] + DIVER_SPEED
    if keys[pygame.K_UP]:
        diver[Y] = diver[Y] - DIVER_SPEED
    if keys[pygame.K_DOWN]:
        diver[Y] = diver[Y] + DIVER_SPEED

    # draw
    screen.fill(BG)
    for fish in school:
        pygame.draw.circle(screen, ORANGE, (fish[X], fish[Y]), fish[SIZE])
        tail = fish[X] - 2 * fish[SIZE]
        pygame.draw.polygon(screen, ORANGE, [(fish[X], fish[Y]), (tail, fish[Y] - fish[SIZE]), (tail, fish[Y] + fish[SIZE])])
    pygame.draw.circle(screen, YELLOW, (diver[X], diver[Y]), DIVER_R)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
