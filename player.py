import pygame
from settings import PLAYER_SIZE, PLAYER_SPEED, BROWN

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        try:
            # Load mouse image
            self.image = pygame.image.load("mouse.png").convert_alpha()
        except pygame.error as e:
            print(f"Error loading 'mouse.png': {e}")
            print("Using a fallback brown square for the player.")
            self.image = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE))
            self.image.fill(BROWN)

        self.image = pygame.transform.scale(self.image, (PLAYER_SIZE, PLAYER_SIZE))
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = PLAYER_SPEED

    def update(self, maze):
        keys = pygame.key.get_pressed()
        new_x, new_y = self.rect.x, self.rect.y

        if keys[pygame.K_LEFT]:
            new_x -= self.speed
        if keys[pygame.K_RIGHT]:
            new_x += self.speed
        if keys[pygame.K_UP]:
            new_y -= self.speed
        if keys[pygame.K_DOWN]:
            new_y += self.speed

        # Create a temporary rect for X-axis movement to check collision
        temp_rect_x = self.rect.copy()
        temp_rect_x.x = new_x
        if not maze.is_collision(temp_rect_x):
            self.rect.x = new_x

        # Create a temporary rect for Y-axis movement to check collision
        temp_rect_y = self.rect.copy()
        temp_rect_y.y = new_y
        if not maze.is_collision(temp_rect_y):
            self.rect.y = new_y

    def draw(self, screen):
        screen.blit(self.image, self.rect)
