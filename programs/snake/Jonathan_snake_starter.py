# Snake: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:44  Move a square with the arrow keys.
# STEP 1  0:57 to 1:52  Give the snake a list, so it remembers where it has been.
# STEP 2  2:41 to 2:43  Take the last square off, so the snake stops growing.
# STEP 3  2:58 to 4:07  Add food. The snake grows only when it eats.
# STEP 4  4:24 to 6:31  End the game when the snake hits a wall or itself.
# STEP 5  7:21 to 7:38  Stop the snake from turning straight back into itself.

# STEP 3: PUT IN this line.
# import random
import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
TILE = 20
FPS = 8
BG = (244, 240, 230)
SNAKE = (29, 91, 57)
# STEP 3: PUT IN this line.
# FOOD = (190, 60, 40)
# STEP 4: PUT IN this line.
# DEAD = (120, 120, 120)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# STEP 1: TAKE OUT these 2 lines.
x = 100
y = 200
# STEP 1: PUT IN this line.
# snake = [[100, 200], [80, 200], [60, 200]]
step_x = ____
step_y = 0
# STEP 3: PUT IN this line.
# food = [____, ____]
# STEP 4: PUT IN these 2 lines.
# playing = 1
# color = SNAKE

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        # STEP 5: TAKE OUT these 12 lines.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            step_x = 0
            step_y = -TILE
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            step_x = 0
            step_y = TILE
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            step_x = -TILE
            step_y = 0
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            step_x = TILE
            step_y = 0
        # STEP 5: PUT IN these 12 lines.
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_UP and ____ == 0:
        #     step_x = 0
        #     step_y = -TILE
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN and ____ == 0:
        #     step_x = 0
        #     step_y = TILE
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT and ____ == 0:
        #     step_x = -TILE
        #     step_y = 0
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT and ____ == 0:
        #     step_x = TILE
        #     step_y = 0

    # STEP 1: TAKE OUT these 4 lines.
    x = x + ____
    y = y + ____

    screen.fill(BG)
    pygame.draw.rect(screen, SNAKE, (x, y, TILE - 2, TILE - 2))
    # STEP 1: PUT IN this line.
    # head = [snake[____][0] + step_x, snake[0][1] + step_y]
    # STEP 1: PUT IN this line.  STEP 4: TAKE OUT this line.
    # snake.____(0, head)
    # STEP 2: PUT IN this line.  STEP 3: TAKE OUT this line.
    # snake.____()
    # STEP 3: PUT IN these 5 lines.  STEP 4: TAKE OUT these 5 lines.
    # if head ____ food:
    #     food = [random.randrange(0, WIDTH, TILE), random.randrange(0, HEIGHT, TILE)]
    #     print(f"length {____(snake)}")
    # else:
    #     snake.pop()
    # STEP 4: PUT IN these 15 lines.
    # if head[0] < 0 ____ head[0] > WIDTH - TILE:
    #     playing = 0
    # if head[1] < 0 or head[1] > HEIGHT - TILE:
    #     playing = 0
    # if head ____ snake:
    #     playing = 0
    # if playing == 0:
    #     color = ____

    # if playing == 1:
    #     snake.insert(0, head)
    # if playing == 1 ____ head == food:
    #     food = [random.randrange(0, WIDTH, TILE), random.randrange(0, HEIGHT, TILE)]
    #     print(f"length {len(snake)}")
    # elif playing == 1:
    #     snake.pop()

    # STEP 1: PUT IN this line.
    # screen.fill(BG)
    # STEP 3: PUT IN this line.
    # pygame.draw.rect(screen, FOOD, (food[0], food[1], TILE - 2, TILE - 2))
    # STEP 1: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
    # for part in ____:
    #     pygame.draw.rect(screen, SNAKE, (part[0], part[1], TILE - 2, TILE - 2))
    # STEP 4: PUT IN these 2 lines.
    # for part in snake:
    #     pygame.draw.rect(screen, color, (part[0], part[1], TILE - 2, TILE - 2))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
