import pygame

pygame.init()
screen = pygame.display.set_mode((600,600))
pygame.display.set_caption("Pathbot")
clock = pygame.time.Clock()

CELL = 24
ROWS = 25
COLS = 25
grid = [[0] * COLS for _ in range(ROWS)]

screen = pygame.display.set_mode((COLS * CELL, ROWS * CELL))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_c:
            grid = [[0] * COLS for _ in range(ROWS)]

    buttons = pygame.mouse.get_pressed()
    keys = pygame.key.get_pressed()
    mx, my = pygame.mouse.get_pos()

    row = my // CELL
    col = mx // CELL

    if 0 <= row < ROWS and 0 <= col < COLS:
        if buttons[0]:
            if keys[pygame.K_LSHIFT]:
                grid[row][col] = 0
            else:
                grid[row][col] = 1
        elif buttons[2]:  
            grid[row][col] = 0

    screen.fill((255, 255, 255))
    for row in range(ROWS):
        for col in range(COLS):
            x = col * CELL
            y = row * CELL
            if grid[row][col] == 1:
                pygame.draw.rect(screen, (0, 0, 0), (x, y, CELL, CELL))
            else:
                pygame.draw.rect(screen, (255, 255, 255), (x, y, CELL, CELL), 1)
            pygame.draw.rect(screen, (200,200,200), (x, y, CELL, CELL), 1)
            
    pygame.display.flip()
    clock.tick(60)

pygame.quit()