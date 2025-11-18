import pygame
from settings import TRAP_SIZE, BLACK, RED

class Trap(pygame.sprite.Sprite):
    def __init__(self, x, y, trap_type="spike"):
        super().__init__()
        self.trap_type = trap_type
        
        try:
            if self.trap_type == "spike":
                self.image = pygame.image.load("spike.png").convert_alpha()
            elif self.trap_type == "spring":
                self.image = pygame.image.load("spring.png").convert_alpha()
            elif self.trap_type == "pit":
                self.image = pygame.Surface((TRAP_SIZE, TRAP_SIZE))
                self.image.fill((150, 75, 0))  # Pit trap (brown)
            else: # Default fallback
                self.image = pygame.Surface((TRAP_SIZE, TRAP_SIZE))
                self.image.fill(BLACK)
        except pygame.error as e:
            print(f"Error loading image for trap type '{self.trap_type}': {e}")
            print("Using a fallback colored square for the trap.")
            self.image = pygame.Surface((TRAP_SIZE, TRAP_SIZE))
            self.image.fill(RED if self.trap_type == "spike" else BLACK)


        self.image = pygame.transform.scale(self.image, (TRAP_SIZE, TRAP_SIZE))
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, player_rect):
        # Check for collision with player (you can add specific collision effects here)
        if self.rect.colliderect(player_rect):
            self.activate_trap()

    def activate_trap(self):
        # Implement the trap's activation (e.g., change color, trigger sound)
        print(f"Trap {self.trap_type} activated!")

