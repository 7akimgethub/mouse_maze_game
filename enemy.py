import pygame
import random
import math
from settings import CAT_SIZE, CAT_SPEED, RED, TILE_SIZE, CAT_DETECTION_RANGE, CAT_IDLE_IMAGE, CAT_MOVE_IMAGE

class Cat(pygame.sprite.Sprite):
    def __init__(self, x, y, maze):
        super().__init__()
        
        try:
            # Load images for idle and moving states
            self.idle_image = pygame.image.load(CAT_IDLE_IMAGE).convert_alpha()
            self.idle_image = pygame.transform.scale(self.idle_image, (CAT_SIZE, CAT_SIZE))
            self.moving_image = pygame.image.load(CAT_MOVE_IMAGE).convert_alpha()
            self.moving_image = pygame.transform.scale(self.moving_image, (CAT_SIZE, CAT_SIZE))
        except pygame.error as e:
            print(f"Error loading cat images: {e}")
            print("Using a fallback red square for the cat.")
            self.idle_image = pygame.Surface((CAT_SIZE, CAT_SIZE))
            self.idle_image.fill(RED)
            self.moving_image = pygame.Surface((CAT_SIZE, CAT_SIZE))
            self.moving_image.fill(RED)

        # Initially set to idle state
        self.image = self.idle_image
        self.rect = self.image.get_rect(center=(x, y))

        self.speed = CAT_SPEED
        self.maze = maze
        self.state = "patrol"  # "patrol" or "chase"
        self.target_pos = self._get_random_patrol_target()

    def _get_random_patrol_target(self):
        """Get a random walkable tile in the maze."""
        while True:
            col = random.randint(0, self.maze.width - 1)
            row = random.randint(0, self.maze.height - 1)
            if self.maze.grid[row][col] == 0:  # If it's a path
                return col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2

    def _move_towards(self, target_x, target_y):
        """Move the cat smoothly towards the target."""
        dx, dy = target_x - self.rect.centerx, target_y - self.rect.centery
        dist = math.hypot(dx, dy)

        if dist < self.speed:  # If close enough, just snap to target
            self.rect.center = (target_x, target_y)
            return

        # Normalize and scale by speed
        dx_norm = dx / dist
        dy_norm = dy / dist

        new_x = self.rect.x + dx_norm * self.speed
        new_y = self.rect.y + dy_norm * self.speed

        # Check for collision with maze walls before moving
        temp_rect_x = self.rect.copy()
        temp_rect_x.x = new_x
        if not self.maze.is_collision(temp_rect_x):
            self.rect.x = new_x
        
        temp_rect_y = self.rect.copy()
        temp_rect_y.y = new_y
        if not self.maze.is_collision(temp_rect_y):
            self.rect.y = new_y

    def update(self, player_rect):
        """Update the cat's state based on distance to the player."""
        # Calculate distance from the player
        distance_to_player = math.hypot(self.rect.centerx - player_rect.centerx, self.rect.centery - player_rect.centery)

        # If within detection range, switch to "chase" state
        if distance_to_player < CAT_DETECTION_RANGE:
            self.state = "chase"
        else:
            self.state = "patrol"

        # Handle chase and patrol states
        if self.state == "chase":
            self.image = self.moving_image  # Switch to the moving image when chasing
            self._move_towards(player_rect.centerx, player_rect.centery)
        elif self.state == "patrol":
            dist_to_target = math.hypot(self.rect.centerx - self.target_pos[0], self.rect.centery - self.target_pos[1])
            if dist_to_target < self.speed:
                self.image = self.idle_image # Display idle image when at target
                self.target_pos = self._get_random_patrol_target()
            else:
                self.image = self.moving_image  # Display moving image when patrolling
            self._move_towards(self.target_pos[0], self.target_pos[1])


