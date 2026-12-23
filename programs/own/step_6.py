# My program
# The idea:
# There are many:
# There is one:
# At the edge:
# When they touch:

import random
import pygame

WIDTH = 800
HEIGHT = 600
BG = (47, 79, 79)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)
THING_COUNT = 20
PLAYER_R = 25
PLAYER_SPEED = 5

X = 0
Y = 1
SIZE = 2
SPEED = 3


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My program")
clock = pygame.time.Clock()

things = []
for i in range(THING_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(10, 30)
    speed = random.randint(1, 5)
    things.append([x, y, size, speed])

player = [400, 300]
score = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    for thing in things:
        thing[X] = thing[X] + thing[SPEED]
        if thing[X] > WIDTH:
            thing[X] = 0
        gap = distance(thing[X], thing[Y], player[X], player[Y])
        if gap < thing[SIZE] + PLAYER_R:
            score = score + 1
            print(f"score: {score}")
            thing[X] = -100

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player[X] = player[X] - PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player[X] = player[X] + PLAYER_SPEED
    if keys[pygame.K_UP]:
        player[Y] = player[Y] - PLAYER_SPEED
    if keys[pygame.K_DOWN]:
        player[Y] = player[Y] + PLAYER_SPEED

    # draw
    screen.fill(BG)
    for thing in things:
        pygame.draw.circle(screen, ORANGE, (thing[X], thing[Y]), thing[SIZE])
    pygame.draw.circle(screen, WHITE, (player[X], player[Y]), PLAYER_R)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
