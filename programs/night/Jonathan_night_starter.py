# Night scene: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:07  Open a window and paint it dark blue.
# STEP 1  0:23 to 1:07  Put a moon near the top right corner.
# STEP 2  1:23 to 1:32  Draw a hill. Its middle is far below the window.
# STEP 3  1:56 to 2:37  Draw a darker hill in front of the first one.
# STEP 4  2:58 to 3:51  Draw 100 stars in random places. Watch them jump.
# STEP 5  4:17 to 5:17  Pick the places one time and keep them in a list, so the stars stay still.
# STEP 6  5:41 to 6:45  Build a house from a wall, a roof and a window.

import pygame
# STEP 4: PUT IN this line.
# import ____

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
# STEP 1: PUT IN this line.
# MOON = (____, ____, ____)
# STEP 2: PUT IN this line.
# HILL = (40, 110, 60)
# STEP 3: PUT IN this line.
# NEAR_HILL = (12, 62, 40)
# STEP 4: PUT IN this line.
# WHITE = (255, 255, 255)
# STEP 6: PUT IN these 3 lines.
# WALL = (165, 42, 42)
# ROOF = (101, 67, 33)
# LIT = (255, 255, 0)
# STEP 4: PUT IN this line.
# STAR_COUNT = ____

# STEP 5: PUT IN these 2 lines.
# X = 0
# Y = 1

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Night scene")
clock = pygame.time.Clock()

# STEP 5: PUT IN these 5 lines.
# stars = ____
# for i in range(STAR_COUNT):
#     x = random.randint(0, WIDTH)
#     y = random.randint(0, 470)
#     stars.____([x, y])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(____)

    # STEP 4: PUT IN these 4 lines.  STEP 5: TAKE OUT these 4 lines.
    # for i in range(____):
    #     x = random.randint(0, WIDTH)
    #     y = random.randint(0, ____)
    #     pygame.draw.circle(screen, WHITE, (x, y), 2)
    # STEP 5: PUT IN these 2 lines.
    # for star in ____:
    #     pygame.draw.circle(screen, WHITE, (star[____], star[____]), 2)

    # STEP 1: PUT IN this line.
    # pygame.draw.circle(screen, MOON, (____, ____), ____)
    # STEP 2: PUT IN this line.
    # pygame.draw.circle(screen, HILL, (____, ____), 640)
    # STEP 3: PUT IN this line.
    # pygame.draw.circle(screen, ____, (600, 1300), ____)

    # STEP 6: PUT IN these 3 lines.
    # pygame.draw.rect(screen, ____, (480, 400, ____, ____))
    # pygame.draw.____(screen, ROOF, [(460, 400), (620, 400), (540, 330)])
    # pygame.draw.rect(screen, ____, (520, 425, 40, 35))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
