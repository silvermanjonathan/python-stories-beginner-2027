# Class survey: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:23  Draw one bar for six votes.
# STEP 1  1:17 to 1:20  Make the bar stand on the floor.
# STEP 2  2:15 to 3:00  Count the votes in a list, and draw a bar for each snack. The bars will all be in the same place.
# STEP 3  3:48 to 3:50  Take a step to the right after each bar.
# STEP 4  4:12 to 4:19  Print the name and the count of each snack.
# STEP 5  5:14 to 5:30  Ask the class for its votes.
# STEP 6  6:39 to 6:42  Clean each answer before it goes into the list.

import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
FPS = 60
BG = (244, 240, 230)
RED = (190, 60, 40)
FLOOR = 380
TALL = ____
WIDE = ____

# STEP 2: TAKE OUT this line.
count = ____
# STEP 2: PUT IN these 2 lines.  STEP 5: TAKE OUT these 2 lines.
# votes = ["chips", "fruit", "chips", "cookies", "chips", "fruit",
#          "chips", "cookies", "chips", "fruit", "chips"]
# STEP 5: PUT IN these 2 lines.
# votes = ____
# vote = input("Chips, fruit or cookies? ")
# STEP 5: PUT IN these 3 lines.  STEP 6: TAKE OUT these 3 lines.
# while vote ____ "stop":
#     votes.____(vote)
#     vote = input("Chips, fruit or cookies? ")
# STEP 6: PUT IN these 3 lines.
# while vote != "stop":
#     votes.append(vote.____().____())
#     vote = input("Chips, fruit or cookies? ")

# STEP 2: PUT IN these 3 lines.
# counts = ____
# for vote in ____:
#     counts[vote] = counts.____(vote, 0) ____

# STEP 4: PUT IN these 2 lines.
# for snack in counts:
#     print(f"{____}: {counts[____]}")

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(BG)
    x = 40
    # STEP 1: TAKE OUT this line.
    pygame.draw.rect(screen, RED, (x, 0, WIDE, ____))
    # STEP 1: PUT IN this line.  STEP 2: TAKE OUT this line.
    # pygame.draw.rect(screen, RED, (x, ____, WIDE, count * TALL))
    # STEP 2: PUT IN these 3 lines.
    # for snack in ____:
    #     count = counts[____]
    #     pygame.draw.rect(screen, RED, (x, FLOOR - count * TALL, WIDE, count * TALL))
        # STEP 3: PUT IN this line.
        # x = x + ____ + ____
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
