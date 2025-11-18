# settings.py

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors (R, G, B)
WHITE = (255, 255, 255)  # Walls color
BLACK = (0, 0, 0)        # Paths color
BROWN = (139, 69, 19)    # Brown color (for traps or the mouse)
RED = (255, 0, 0)        # Red color (for traps like spikes)
YELLOW = (255, 255, 0)   # Cheese color
GREY = (169, 169, 169)   # For neutral elements or background
GREEN = (0, 255, 0)      # Start color (green for the mouse start position)

# Player settings
PLAYER_SIZE = 32  # Size of the mouse sprite
PLAYER_SPEED = 4  # Movement speed of the mouse

# Cat settings
# settings.py
CAT_SIZE = 32  # Size of the cat sprite
CAT_SPEED = 1  # Speed at which the cat moves
CAT_DETECTION_RANGE = 150  # Range in which the cat detects the player
CAT_IDLE_IMAGE = "cat_idle.png"  # Image for the cat when idle (e.g., resting pose)
CAT_MOVE_IMAGE = "cat_move.png"  # Image for the cat when moving (e.g., running pose)


# Trap settings
TRAP_SIZE = 25               # Size of each trap
TRAP_TYPES = ["spike", "pit", "spring"] # Available trap types

# Cheese settings
CHEESE_SIZE = 25  # Size of the cheese sprite

# Maze settings
TILE_SIZE = 64    # Size of each tile in the maze (used for collision detection)
# Ensure MAZE_WIDTH and MAZE_HEIGHT are odd for proper DFS maze generation
MAZE_WIDTH = (SCREEN_WIDTH // TILE_SIZE) if (SCREEN_WIDTH // TILE_SIZE) % 2 != 0 else (SCREEN_WIDTH // TILE_SIZE) - 1
MAZE_HEIGHT = (SCREEN_HEIGHT // TILE_SIZE) if (SCREEN_HEIGHT // TILE_SIZE) % 2 != 0 else (SCREEN_HEIGHT // TILE_SIZE) - 1

# Score settings
INITIAL_SCORE = 1000  # Starting score
SCORE_DECREMENT_PER_SECOND = 10  # Score reduction per second

# Start and Cheese colors
START_COLOR = (0, 255, 0)   # Green for the start position
CHEESE_COLOR = (255, 255, 0)  # Yellow for the cheese

# Image paths
WALL_IMAGE = "wall.png"
PATH_IMAGE = "path.png"


# Image files for walls and paths
WALL_IMAGE = "wall_texture.png"  # Image for walls
PATH_IMAGE = "path_texture.png"  # Image for paths


