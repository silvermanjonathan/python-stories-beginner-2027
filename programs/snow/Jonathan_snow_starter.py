# Snowfall: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:44  Make one flake fall.
# STEP 1  1:28 to 1:33  When the flake is below the window, put it back at the top.
# STEP 2  2:01 to 3:16  Make 200 flakes and keep them in a list.
# STEP 3  3:40 to 4:26  Give each flake its own size, and let the big ones fall faster.
# STEP 4  4:51 to 5:42  Let the arrow keys blow the snow.
# STEP 5  6:33 to 6:41  When a flake leaves one side, bring it back on the other side.

import pygame
# STEP 2: PUT IN this line.
# import random

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
WHITE = (255, 255, 255)
# STEP 3: TAKE OUT this line.
FALL = ____
# STEP 2: PUT IN this line.
# FLAKE_COUNT = ____
# STEP 4: PUT IN this line.
# WIND = ____

X = 0
Y = 1
SIZE = 2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snowfall")
clock = pygame.time.Clock()

# STEP 2: TAKE OUT this line.
flake = [____, ____, 12]
# STEP 2: PUT IN this line.
# flakes = ____
# STEP 2: PUT IN these 4 lines.  STEP 3: TAKE OUT these 4 lines.
# for i in range(FLAKE_COUNT):
#     x = random.randint(0, ____)
#     y = random.randint(0, HEIGHT)
#     flakes.____([x, y, 3])
# STEP 3: PUT IN these 5 lines.
# for i in range(FLAKE_COUNT):
#     x = random.randint(0, WIDTH)
#     y = random.randint(0, HEIGHT)
#     size = random.randint(____, ____)
#     flakes.append([x, y, size])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    # STEP 4: PUT IN this line.
    # keys = pygame.key.get_pressed()
    # STEP 2: TAKE OUT this line.
    flake[Y] = flake[Y] ____ FALL

    # STEP 1: PUT IN these 2 lines.  STEP 2: TAKE OUT these 2 lines.
    # if flake[Y] > ____:
    #     flake[Y] = ____
    # STEP 2: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
    # for flake in ____:
    #     flake[Y] = flake[Y] + FALL
    # STEP 3: PUT IN these 2 lines.
    # for flake in flakes:
    #     flake[Y] = flake[Y] + flake[____]

        # STEP 4: PUT IN these 4 lines.
        # if keys[pygame.____]:
        #     flake[X] = flake[X] ____ WIND
        # if keys[pygame.K_RIGHT]:
        #     flake[X] = flake[X] ____ WIND

        # STEP 2: PUT IN these 2 lines.
        # if flake[Y] > HEIGHT:
        #     flake[Y] = 0
        # STEP 5: PUT IN these 4 lines.
        # if flake[X] < 0:
        #     flake[X] = ____
        # if flake[X] > WIDTH:
        #     flake[X] = ____

    # draw
    screen.fill(SKY)
    # STEP 2: TAKE OUT this line.
    pygame.draw.circle(screen, WHITE, (flake[X], flake[Y]), flake[SIZE])
    # STEP 2: PUT IN these 2 lines.
    # for flake in flakes:
    #     pygame.draw.circle(screen, WHITE, (flake[X], flake[Y]), flake[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
