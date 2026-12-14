import pygame
from collections import deque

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
path = None
explored = []
shown = 0

def get_neighbours(grid,cell):
    r , c = cell
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 0:
            result.append((nr, nc))
    return result

def bfs(grid, start, goal):
    queue = deque([start])
    visited = {start}
    order = [start]
    parent = {start: None}

    while queue:
        current = queue.popleft()
        if current == goal:
            break
        for nb in get_neighbours(grid, current):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = current
                queue.append(nb)
                order.append(nb)

    if goal not in parent:
        return None, order

    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = parent[cell]
    path.reverse()
    return path , order

running = True

while running:

    buttons = pygame.mouse.get_pressed()
    keys = pygame.key.get_pressed()
    mx, my = pygame.mouse.get_pos()
    mouse_row = my // CELL    
    mouse_col = mx // CELL
    
    for event in pygame.event.get():
        #closing the window
        if event.type == pygame.QUIT:
            running = False

        #resetting the grid
        if event.type == pygame.KEYDOWN and event.key == pygame.K_c:
            grid = [[0] * COLS for _ in range(ROWS)]
            start = None
            goal = None
            path = None
            explored = []
            shown = 0


        if event.type == pygame.KEYDOWN and 0 <= mouse_row < ROWS and 0 <= mouse_col < COLS:
            #setting start
            if event.key == pygame.K_s:
                start = (mouse_row, mouse_col)
                grid[mouse_row][mouse_col] = 0

            #setting goal
            if event.key == pygame.K_g:
                goal = (mouse_row, mouse_col)
                grid[mouse_row][mouse_col] = 0

            #running the bfs algorithm
            if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                if start is not None and goal is not None:
                    path, explored = bfs(grid, start, goal)
                    shown = 0
                    if path is None:
                        print("No path found")

    if 0 <= mouse_row < ROWS and 0 <= mouse_col < COLS:
        if buttons[0]:
            if keys[pygame.K_LSHIFT]:
                grid[mouse_row][mouse_col] = 0
            else:
                if (mouse_row, mouse_col) != start and (mouse_row, mouse_col) != goal:
                    grid[mouse_row][mouse_col] = 1
        elif buttons[2]:  
            grid[mouse_row][mouse_col] = 0


    if shown < len(explored):
        shown += 1
    screen.fill((255, 255, 255))

    for r, c in explored[:shown]:
        pygame.draw.rect(screen, (173, 216, 230), (c * CELL, r * CELL, CELL, CELL))
    if path is not None and shown >= len(explored):
        for r, c in path:
            pygame.draw.rect(screen, (255, 215, 0), (c * CELL, r * CELL, CELL, CELL))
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