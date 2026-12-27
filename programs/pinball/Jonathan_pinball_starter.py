# Pinball: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:51  Drop a ball and pull it down with gravity.
# STEP 1  1:38 to 1:58  Turn the ball around at the walls and at the top.
# STEP 2  2:18 to 3:22  Write a function that drops in a new ball.
# STEP 3  3:47 to 5:19  Add four bumpers that kick the ball away.
# STEP 4  5:42 to 7:28  Add two flippers with a gap between them.
# STEP 5  7:53 to 9:12  Make the flippers work with the arrow keys.
# STEP 6  9:36 to 10:15  Add 10 points for each bumper.
# STEP 7  10:40 to 11:30  Give the player three balls, and then end the game.

import pygame
# STEP 2: PUT IN this line.
# import random

WIDTH = 500
HEIGHT = 700
SKY = (25, 25, 112)
SILVER = (192, 192, 192)
# STEP 3: PUT IN this line.
# ORANGE = (255, 165, 0)
# STEP 4: PUT IN this line.
# WHITE = (255, 255, 255)
BALL_R = 10
GRAVITY = ____
# STEP 3: PUT IN this line.
# KICK = ____
# STEP 5: PUT IN this line.
# FLIP = ____
# STEP 4: PUT IN these 2 lines.
# FLIPPER_Y = 640
# GAP = ____
# STEP 6: PUT IN this line.
# POINTS = ____

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3
# STEP 3: PUT IN these 3 lines.
# RADIUS = 2


# def distance(ax, ay, bx, by):
#     ____ ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


# STEP 2: PUT IN these 5 lines.
# def ____():
#     ball[X] = random.randint(____, ____)
#     ball[Y] = 50
#     ball[SPEED_X] = random.choice([-3, -2, 2, 3])
#     ball[SPEED_Y] = 0


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pinball")
clock = pygame.time.Clock()

# STEP 2: TAKE OUT this line.
ball = [250, 50, ____, ____]
# STEP 2: PUT IN this line.
# ball = [0, 0, 0, 0]
# STEP 3: PUT IN this line.
# bumpers = [[150, 250, 30], [350, 250, 30], [250, 140, 40], [250, 400, 25]]
# STEP 6: PUT IN this line.
# score = ____
# STEP 7: PUT IN this line.
# balls = ____
# STEP 2: PUT IN this line.
# new_ball()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    # STEP 5: PUT IN this line.
    # keys = pygame.key.get_pressed()
    ball[SPEED_Y] = ball[SPEED_Y] + ____
    ball[X] = ball[X] + ball[____]
    ball[Y] = ball[Y] + ball[SPEED_Y]

    # STEP 1: PUT IN these 6 lines.
    # if ball[X] < BALL_R:
    #     ball[SPEED_X] = ____(ball[SPEED_X])
    # if ball[X] > ____ - BALL_R:
    #     ball[SPEED_X] = ____(ball[SPEED_X])
    # if ball[Y] < BALL_R:
    #     ball[SPEED_Y] = abs(ball[SPEED_Y])

    # STEP 3: PUT IN these 5 lines.
    # for bumper in ____:
    #     gap = distance(ball[X], ball[Y], bumper[X], bumper[Y])
    #     if gap ____ BALL_R + bumper[RADIUS]:
    #         ball[SPEED_X] = (ball[X] - bumper[X]) / gap * ____
    #         ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK
            # STEP 6: PUT IN these 2 lines.
            # score = score + ____
            # print(f"Score: {score}")

    # STEP 4: PUT IN these 10 lines.
    # on_left = ball[X] < WIDTH / 2 - GAP / 2
    # on_right = ball[X] > WIDTH / 2 + GAP / 2
    # falling = ball[SPEED_Y] ____ 0
    # at_flipper = falling and ball[Y] > FLIPPER_Y - BALL_R and ball[Y] < FLIPPER_Y + BALL_R

    # if at_flipper ____ on_left:
    #     ball[SPEED_X] = ____
    #     ball[SPEED_Y] = -2
    # if at_flipper and on_right:
    #     ball[SPEED_X] = -2
    #     ball[SPEED_Y] = -2
    # STEP 5: PUT IN these 6 lines.
    # if at_flipper and on_left and keys[pygame.____]:
    #     ball[SPEED_X] = random.randint(1, 4)
    #     ball[SPEED_Y] = ____
    # if at_flipper and on_right and keys[pygame.K_RIGHT]:
    #     ball[SPEED_X] = -random.randint(1, 4)
    #     ball[SPEED_Y] = -FLIP

    # STEP 2: PUT IN this line.
    # if ball[Y] > ____ + BALL_R:
        # STEP 7: PUT IN these 4 lines.
        # balls = balls ____
        # print(f"Balls left: {balls}")
        # if balls == ____:
        #     print("____")
        # STEP 2: PUT IN this line.
        # new_ball()
    # STEP 7: PUT IN these 3 lines.
    # if balls == 0:
    #     ball[Y] = -100
    #     ball[SPEED_Y] = 0

    # draw
    screen.fill(SKY)

    # STEP 3: PUT IN these 2 lines.
    # for bumper in bumpers:
    #     pygame.draw.circle(screen, ORANGE, (bumper[X], bumper[Y]), bumper[RADIUS])

    # STEP 4: PUT IN these 2 lines.
    # left_tip = FLIPPER_Y + 15
    # right_tip = FLIPPER_Y + 15
    # STEP 5: PUT IN these 4 lines.
    # if keys[pygame.K_LEFT]:
    #     left_tip = FLIPPER_Y ____
    # if keys[pygame.K_RIGHT]:
    #     right_tip = FLIPPER_Y - 15
    # STEP 4: PUT IN these 2 lines.
    # pygame.draw.line(screen, WHITE, (0, FLIPPER_Y), (WIDTH / 2 ____ GAP / 2, left_tip), 10)
    # pygame.draw.line(screen, WHITE, (WIDTH, FLIPPER_Y), (WIDTH / 2 + GAP / 2, right_tip), 10)

    pygame.draw.circle(screen, SILVER, (ball[X], ball[Y]), BALL_R)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
