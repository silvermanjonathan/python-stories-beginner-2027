# Bouncing ball: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:26  Move a ball across the window.
# STEP 1  1:16 to 1:25  Turn the ball around when it touches an edge.
# STEP 2  1:50 to 2:28  Pull the ball down with gravity.
# STEP 3  3:20 to 3:26  Set the ball back on top of the floor.
# STEP 4  4:19 to 4:22  Keep only a part of the speed at each bounce.
# STEP 5  4:52 to 5:00  Slow the ball down as it rolls along the floor.

import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
R = ____
FPS = 60
BG = (244, 240, 230)
BALL = (190, 60, 40)
# STEP 2: PUT IN this line.
# GRAVITY = ____
# STEP 4: PUT IN this line.
# KEEP = ____
# STEP 5: PUT IN this line.
# ROLL = ____

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x = 100
y = 100
vx = ____
vy = ____
frame = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # STEP 2: PUT IN this line.
    # vy = vy ____
    x = x + ____
    y = y + ____

    # STEP 1: PUT IN these 2 lines.
    # if x < R ____ x > WIDTH - R:
    #     vx = ____
    # STEP 1: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
    # if y < R or y > ____ - R:
    #     vy = -vy
    # STEP 3: PUT IN these 3 lines.  STEP 4: TAKE OUT these 3 lines.
    # if y > HEIGHT - R:
    #     y = ____
    #     vy = -vy
    # STEP 4: PUT IN these 3 lines.
    # if y > HEIGHT - R:
    #     y = HEIGHT - R
    #     vy = -vy * ____
        # STEP 5: PUT IN this line.
        # vx = vx * ____

    frame = frame + 1
    if frame % 60 == 0:
        print(f"frame {frame}: x = {round(x)}, y = {round(y)}")

    screen.fill(BG)
    pygame.draw.circle(screen, BALL, (x, y), R)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
