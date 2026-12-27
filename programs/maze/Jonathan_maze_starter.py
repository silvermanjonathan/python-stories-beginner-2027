# Maze: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:45  Draw the walls as six rectangles.
# STEP 1  1:08 to 2:19  Keep the maze as a grid of numbers. 1 is a wall and 0 is the floor.
# STEP 2  2:34 to 2:35  Change one number by hand: in the middle row, change the 0 in the middle to a 1. Run it.
# STEP 3  2:45 to 2:46  Change that number back to a 0.
# STEP 4  2:58 to 4:24  Add a player that moves with the arrow keys.
# STEP 5  5:14 to 5:41  Look at the square before you step into it.
# STEP 6  5:59 to 6:34  Put three coins in the maze and keep a score.
# STEP 7  7:20 to 7:23  Take a coin off the map after the player picks it up.

import pygame

# ---- main variables ----
TILE = 60
WIDTH = 420
HEIGHT = 300
FPS = 60
FLOOR = (244, 240, 230)
WALL = (14, 77, 82)
# STEP 4: PUT IN this line.
# PLAYER = (190, 60, 40)
# STEP 6: PUT IN this line.
# COIN = (217, 155, 18)

# STEP 1: PUT IN these 7 lines.  STEP 6: TAKE OUT these 7 lines.
# level = [
#     [1, 1, 1, 1, 1, 1, 1],
#     [1, 0, 0, 0, 0, 0, 1],
#     [1, 0, ____, 0, ____, 0, 1],
#     [1, 0, 0, 0, 0, 0, 1],
#     [1, 1, 1, 1, 1, 1, 1],
# ]
# STEP 6: PUT IN these 7 lines.
# level = [
#     [1, 1, 1, 1, 1, 1, 1],
#     [1, 0, 0, ____, 0, 0, 1],
#     [1, 0, 1, 0, 1, 0, 1],
#     [1, ____, 0, 0, 0, ____, 1],
#     [1, 1, 1, 1, 1, 1, 1],
# ]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# STEP 4: PUT IN these 2 lines.
# row = ____
# col = ____
# STEP 6: PUT IN this line.
# score = ____

running = 1
while running:
    # STEP 5: PUT IN these 2 lines.
    # want_row = ____
    # want_col = ____
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        # STEP 4: PUT IN these 8 lines.  STEP 5: TAKE OUT these 8 lines.
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
        #     row = row ____
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
        #     row = row ____
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
        #     col = col ____
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
        #     col = col ____
    # STEP 5: PUT IN these 11 lines.
    #     if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
    #         want_row = row - 1
    #     if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
    #         want_row = row + 1
    #     if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
    #         want_col = col - 1
    #     if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
    #         want_col = col + 1

    # if level[want_row][want_col] ____ 1:
    #     row = ____
    #     col = ____

    # STEP 6: PUT IN these 2 lines.
    # if level[row][col] == ____:
    #     score = score ____
        # STEP 7: PUT IN this line.
        # level[row][col] = ____
        # STEP 6: PUT IN this line.
        # print(f"score {score}")

    screen.fill(FLOOR)
    # STEP 1: TAKE OUT these 6 lines.
    pygame.draw.rect(screen, WALL, (0, 0, ____, ____))
    pygame.draw.rect(screen, WALL, (0, 240, ____, ____))
    pygame.draw.rect(screen, WALL, (0, 60, 60, 180))
    pygame.draw.rect(screen, WALL, (360, 60, 60, 180))
    pygame.draw.rect(screen, WALL, (120, 120, ____, ____))
    pygame.draw.rect(screen, WALL, (240, 120, 60, 60))
    # STEP 1: PUT IN these 4 lines.
    # for r in range(____):
    #     for c in range(____):
    #         if level[r][c] == ____:
    #             pygame.draw.rect(screen, WALL, (c * TILE, r * TILE, TILE, TILE))
            # STEP 6: PUT IN these 2 lines.
            # if level[r][c] == 2:
            #     pygame.draw.circle(screen, COIN, (c * TILE + 30, r * TILE + 30), 12)
    # STEP 4: PUT IN this line.
    # pygame.draw.circle(screen, PLAYER, (col * TILE + 30, row * TILE + 30), 20)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
