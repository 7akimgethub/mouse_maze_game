import pygame
import random
from settings import WHITE, BLACK, TILE_SIZE, MAZE_WIDTH, MAZE_HEIGHT, WALL_IMAGE, PATH_IMAGE, SCREEN_WIDTH, SCREEN_HEIGHT

class Maze:
    def __init__(self):
        self.width = MAZE_WIDTH
        self.height = MAZE_HEIGHT
        self.grid = self._generate_maze()
        # Load images once and store them
        try:
            self.wall_image = pygame.image.load(WALL_IMAGE).convert_alpha()
            self.wall_image = pygame.transform.scale(self.wall_image, (TILE_SIZE, TILE_SIZE))
            self.path_image = pygame.image.load(PATH_IMAGE).convert_alpha()
            self.path_image = pygame.transform.scale(self.path_image, (TILE_SIZE, TILE_SIZE))
        except pygame.error as e:
            print(f"Error loading maze images: {e}")
            print("Falling back to colored squares for maze.")
            self.wall_image = pygame.Surface((TILE_SIZE, TILE_SIZE))
            self.wall_image.fill(WHITE)
            self.path_image = pygame.Surface((TILE_SIZE, TILE_SIZE))
            self.path_image.fill(BLACK)

    def _generate_maze(self):
        # Initialize the grid with walls (1 = wall, 0 = path)
        grid = [[1 for _ in range(self.width)] for _ in range(self.height)]

        # Random starting point (ensure odd-numbered cells)
        start_x, start_y = random.randrange(1, self.width, 2), random.randrange(1, self.height, 2)
        grid[start_y][start_x] = 0

        # Stack for the maze generation algorithm
        stack = [(start_x, start_y)]

        while stack:
            cx, cy = stack[-1]
            neighbors = []

            # Check for available neighbors (up, down, left, right)
            for dx, dy in [(0, -2), (0, 2), (-2, 0), (2, 0)]:
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < self.width and 0 <= ny < self.height and grid[ny][nx] == 1:
                    neighbors.append((nx, ny))

            if neighbors:
                # Randomly choose a neighbor and carve a path
                nx, ny = random.choice(neighbors)
                # Carve a path in a wider area (e.g., 3x3 grid, adjust for larger corridors)
                self._carve_wide_path(grid, cx, cy, nx, ny)
                stack.append((nx, ny))
            else:
                # Backtrack if no unvisited neighbors
                stack.pop()

        return grid

    def _carve_wide_path(self, grid, cx, cy, nx, ny):
        """Carve a wider path, e.g., 3x3 grid, between two points"""
        # Determine the middle point between the two cells
        mx, my = (cx + nx) // 2, (cy + ny) // 2
        
        # Carve the main path with a wider corridor
        for dx in range(-1, 2):  # Creates a 3x3 or larger grid for each move
            for dy in range(-1, 2):
                if 0 <= mx + dx < self.width and 0 <= my + dy < self.height:
                    grid[my + dy][mx + dx] = 0

    def draw(self, screen):
        # Create a gradient background (you could also use a texture here)
        self._draw_gradient_background(screen)

        for row_idx, row in enumerate(self.grid):
            for col_idx, tile in enumerate(row):
                rect = pygame.Rect(col_idx * TILE_SIZE, row_idx * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                if tile == 1:  # Wall
                    screen.blit(self.wall_image, rect)
                else:  # Path
                    screen.blit(self.path_image, rect)

        # Draw start and cheese positions
        start_x, start_y = self.get_start_position()
        cheese_x, cheese_y = self.get_cheese_position()

        pygame.draw.circle(screen, (0, 255, 0), (start_x, start_y), TILE_SIZE // 4)  # Start
        pygame.draw.circle(screen, (255, 255, 0), (cheese_x, cheese_y), TILE_SIZE // 4)  # Cheese

    def _draw_gradient_background(self, screen):
        """Draw a gradient background behind the maze"""
        for y in range(SCREEN_HEIGHT):
            color = (0, 0, int(y * 255 / SCREEN_HEIGHT))  # Gradient from dark to light
            pygame.draw.line(screen, color, (0, y), (SCREEN_WIDTH, y))

    def get_start_position(self):
        """Find the starting position"""
        for r_idx, row in enumerate(self.grid):
            for c_idx, tile in enumerate(row):
                if tile == 0:
                    return c_idx * TILE_SIZE + TILE_SIZE // 2, r_idx * TILE_SIZE + TILE_SIZE // 2
        return TILE_SIZE // 2, TILE_SIZE // 2  # Default if no path found

    def get_cheese_position(self):
        """Find the cheese position"""
        for r_idx in range(len(self.grid) - 1, -1, -1):
            for c_idx in range(len(self.grid[0]) - 1, -1, -1):
                if self.grid[r_idx][c_idx] == 0:
                    return c_idx * TILE_SIZE + TILE_SIZE // 2, r_idx * TILE_SIZE + TILE_SIZE // 2
        return MAZE_WIDTH * TILE_SIZE - TILE_SIZE // 2, MAZE_HEIGHT * TILE_SIZE - TILE_SIZE // 2  # Default

    def is_collision(self, rect):
        # Check if the given rect collides with maze walls
        for row_idx, row in enumerate(self.grid):
            for col_idx, tile in enumerate(row):
                if tile == 1:  # Wall
                    wall_rect = pygame.Rect(col_idx * TILE_SIZE, row_idx * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                    if rect.colliderect(wall_rect):
                        return True
        return False
