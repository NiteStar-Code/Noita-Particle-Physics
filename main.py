import pygame, sys, random
pygame.init()



#Fix water moving all the directions. The error is in update_water, it picks random out of diagonal

# --- Screen setup ---
CELL_SIZE = 4
GRID_WIDTH, GRID_HEIGHT = 200, 150  # grid size
WIDTH, HEIGHT = GRID_WIDTH * CELL_SIZE, GRID_HEIGHT * CELL_SIZE
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Noita-like Sand Simulation")
clock = pygame.time.Clock()

# --- Colors ---
BLACK = (0, 0, 0)
SAND  = (255, 230, 120)
WALL  = (180, 60, 40)
WATER = (0,0,255)

# --- Grid initialization ---
EMPTY, SAND_ID, WALL_ID, WATER_ID = 0, 1, 2, 3
grid = [[EMPTY for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

# --- Add a wall at the bottom ---
for x in range(GRID_WIDTH):
    grid[GRID_HEIGHT - 1][x] = WALL_ID

def draw_grid():
    """Draw the grid on screen."""
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            cell = grid[y][x]
            if cell == SAND_ID:
                pygame.draw.rect(screen, SAND, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            elif cell == WALL_ID:
                pygame.draw.rect(screen, WALL, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            elif cell == WATER_ID:
                pygame.draw.rect(screen, WATER, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
def update_sand():
    """Update the sand physics from bottom to top."""
    for y in range(GRID_HEIGHT - 2, -1, -1):  # bottom-up
        for x in range(GRID_WIDTH):
            if grid[y][x] == SAND_ID:
                # Try to move down
                if grid[y + 1][x] == EMPTY:
                    grid[y + 1][x] = SAND_ID
                    grid[y][x] = EMPTY
                else:
                    # Try diagonal
                    dirs = [(-1, 1), (1, 1)]
                    random.shuffle(dirs)
                    moved = False
                    for dx, dy in dirs:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < GRID_WIDTH and 0 <= ny < GRID_HEIGHT:
                            if grid[ny][nx] == EMPTY:
                                grid[ny][nx] = SAND_ID
                                grid[y][x] = EMPTY
                                moved = True
                                break
                    if not moved:
                        pass  # stays still


def update_water():
    for y in range(GRID_HEIGHT - 2, -1, -1):  # bottom-up
        for x in range(GRID_WIDTH):
            if grid[y][x] == WATER_ID:
                # Try to move down
                if grid[y + 1][x] == EMPTY:
                    grid[y + 1][x] = WATER_ID
                    grid[y][x] = EMPTY
                else:
                    # Try diagonal
                    dirs = [(-1, 1), (1, 1),(1,0),(-1,0)]
                    random.shuffle(dirs)
                    moved = False
                    for dx, dy in dirs:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < GRID_WIDTH and 0 <= ny < GRID_HEIGHT:
                            if grid[ny][nx] == EMPTY and grid[ny][nx] != WALL_ID:
                                grid[ny][nx] = WATER_ID
                                grid[y][x] = EMPTY
                                moved = True
                                break
                    
                    if not moved:
                        pass  # stays still

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Place sand or wall with mouse
        if pygame.mouse.get_pressed()[0]:  # left click = sand
            mx, my = pygame.mouse.get_pos()
            gx, gy = mx // CELL_SIZE, my // CELL_SIZE
            if 0 <= gx < GRID_WIDTH and 0 <= gy < GRID_HEIGHT:
                grid[gy][gx] = WATER_ID
        if pygame.mouse.get_pressed()[2]:  # right click = wall
            mx, my = pygame.mouse.get_pos()
            gx, gy = mx // CELL_SIZE, my // CELL_SIZE
            if 0 <= gx < GRID_WIDTH and 0 <= gy < GRID_HEIGHT:
                grid[gy][gx] = WALL_ID

    update_sand()
    update_water()
    screen.fill(BLACK)
    draw_grid()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
