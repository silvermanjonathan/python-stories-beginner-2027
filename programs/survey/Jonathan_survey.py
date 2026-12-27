import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
FPS = 60
BG = (244, 240, 230)
RED = (190, 60, 40)
FLOOR = 380
TALL = 20
WIDE = 80

votes = []
vote = input("Chips, fruit or cookies? ")
while vote != "stop":
    votes.append(vote.strip().lower())
    vote = input("Chips, fruit or cookies? ")

counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1

for snack in counts:
    print(f"{snack}: {counts[snack]}")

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
    for snack in counts:
        count = counts[snack]
        pygame.draw.rect(screen, RED, (x, FLOOR - count * TALL, WIDE, count * TALL))
        x = x + WIDE + 20
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
