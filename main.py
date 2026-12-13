import pygame

pygame.init()
pygame.display.set_caption("Pathbot")
clock = pygame.time.Clock()

CELL = 24
ROWS = 25
COLS = 25
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (200, 200, 200)
GREEN = (0, 200, 0)
RED = (220, 0, 0)

grid = [[0] * COLS for _ in range(ROWS)]

screen = pygame.display.set_mode((COLS * CELL, ROWS * CELL))

start = None
goal = None
running = True

while running:

    buttons = pygame.mouse.get_pressed()
    keys = pygame.key.get_pressed()
    mx, my = pygame.mouse.get_pos()
    mouse_row = my // CELL    
    mouse_col = mx // CELL
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_c:
            grid = [[0] * COLS for _ in range(ROWS)]
            start = None
            goal = None
        if event.type == pygame.KEYDOWN and 0 <= mouse_row < ROWS and 0 <= mouse_col < COLS:
            if event.key == pygame.K_s:
                start = (mouse_row, mouse_col)
                grid[mouse_row][mouse_col] = 0
            if event.key == pygame.K_g:
                goal = (mouse_row, mouse_col)
                grid[mouse_row][mouse_col] = 0

    if 0 <= mouse_row < ROWS and 0 <= mouse_col < COLS:
        if buttons[0]:
            if keys[pygame.K_LSHIFT]:
                grid[mouse_row][mouse_col] = 0
            else:
                if (mouse_row, mouse_col) != start and (mouse_row, mouse_col) != goal:
                    grid[mouse_row][mouse_col] = 1
        elif buttons[2]:  
            grid[mouse_row][mouse_col] = 0

    screen.fill((255, 255, 255))
    
    for row in range(ROWS):
        for col in range(COLS):
            x = col * CELL
            y = row * CELL
            if grid[row][col] == 1:
                pygame.draw.rect(screen, BLACK, (x, y, CELL, CELL))
            pygame.draw.rect(screen, GREY, (x, y, CELL, CELL), 1)

    if start is not None:
        r, c = start
        pygame.draw.rect(screen, GREEN, (c * CELL, r * CELL, CELL, CELL))

    if goal is not None:
        r, c = goal
        pygame.draw.rect(screen, RED, (c * CELL, r * CELL, CELL, CELL))    

    pygame.display.flip()
    clock.tick(60)

pygame.quit()