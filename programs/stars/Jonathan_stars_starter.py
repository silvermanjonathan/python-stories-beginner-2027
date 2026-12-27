# Starry night: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:43  Keep one star in a list and draw it.
# STEP 1  1:27 to 1:32  Take a little off the glow on every frame. The program will stop with an error.
# STEP 2  1:56 to 2:52  When the glow gets too low, make it go up. The program will still stop with an error.
# STEP 3  3:14 to 3:53  When the glow gets too high, make it go down.
# STEP 4  4:18 to 5:48  Make 150 stars and keep them all in one list.
# STEP 5  6:41 to 6:58  Let each star start with its own glow.

import pygame
# STEP 4: PUT IN this line.
# import random

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
# STEP 4: PUT IN this line.
# STAR_COUNT = ____
# STEP 2: PUT IN these 2 lines.
# FADE = 3
# DIMMEST = ____
# STEP 3: PUT IN this line.
# BRIGHTEST = ____

X = 0
Y = 1
SIZE = 2
GLOW = ____
# STEP 2: PUT IN this line.
# CHANGE = 4

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry night")
clock = pygame.time.Clock()

# STEP 2: TAKE OUT this line.
star = [400, 300, ____, ____]
# STEP 2: PUT IN this line.  STEP 4: TAKE OUT this line.
# star = [400, 300, 60, 250, ____]
# STEP 4: PUT IN this line.
# stars = ____
# STEP 4: PUT IN these 5 lines.  STEP 5: TAKE OUT these 5 lines.
# for i in range(STAR_COUNT):
#     x = random.randint(0, WIDTH)
#     y = random.randint(0, HEIGHT)
#     size = random.randint(____, ____)
#     stars.____([x, y, size, BRIGHTEST, -FADE])
# STEP 5: PUT IN these 7 lines.
# for i in range(STAR_COUNT):
#     x = random.randint(0, WIDTH)
#     y = random.randint(0, HEIGHT)
#     size = random.randint(1, 3)
#     glow = random.randint(____, ____)
#     change = random.____([-FADE, FADE])
#     stars.append([x, y, size, ____, ____])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    # STEP 1: PUT IN this line.  STEP 2: TAKE OUT this line.
    # star[GLOW] = star[GLOW] ____
    # STEP 2: PUT IN this line.  STEP 4: TAKE OUT this line.
    # star[GLOW] = star[GLOW] + star[____]

    # STEP 3: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
    # if star[GLOW] ____ BRIGHTEST:
    #     star[CHANGE] = ____
    # STEP 2: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
    # if star[GLOW] ____ DIMMEST:
    #     star[CHANGE] = FADE
    # STEP 4: PUT IN these 6 lines.
    # for star in ____:
    #     star[GLOW] = star[GLOW] + star[CHANGE]

    #     if star[GLOW] > BRIGHTEST:
    #         star[CHANGE] = -FADE
    #     if star[GLOW] < DIMMEST:
    #         star[CHANGE] = FADE

    # draw
    screen.fill(SKY)
    # STEP 4: TAKE OUT these 2 lines.
    color = (star[GLOW], star[GLOW], star[GLOW])
    pygame.draw.circle(screen, color, (star[____], star[____]), star[SIZE])
    # STEP 4: PUT IN these 3 lines.
    # for star in stars:
    #     color = (star[GLOW], star[GLOW], star[GLOW])
    #     pygame.draw.circle(screen, color, (star[X], star[Y]), star[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
