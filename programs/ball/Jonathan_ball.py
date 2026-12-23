import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
R = 20
FPS = 60
BG = (244, 240, 230)
BALL = (190, 60, 40)
GRAVITY = 0.5
KEEP = 0.8
ROLL = 0.98

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x = 100
y = 100
vx = 4
vy = 3
frame = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    vy = vy + GRAVITY
    x = x + vx
    y = y + vy

    if x < R or x > WIDTH - R:
        vx = -vx
    if y > HEIGHT - R:
        y = HEIGHT - R
        vy = -vy * KEEP
        vx = vx * ROLL

    frame = frame + 1
    if frame % 60 == 0:
        print(f"frame {frame}: x = {round(x)}, y = {round(y)}")

    screen.fill(BG)
    pygame.draw.circle(screen, BALL, (x, y), R)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
