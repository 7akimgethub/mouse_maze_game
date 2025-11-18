# main.py
import pygame
import sys
import random
from settings import *
from maze import Maze
from player import Player
from enemy import Cat
from trap import Trap

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Mouse Maze Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)

        self.maze = Maze()
        self.player = Player(*self.maze.get_start_position())
        self.cats = pygame.sprite.Group()
        self.traps = pygame.sprite.Group()
        self.cheese_pos = self.maze.get_cheese_position()

        self.game_state = "start" # "start", "playing", "won", "lost"
        self.score = INITIAL_SCORE
        self.start_time = pygame.time.get_ticks()

        self._spawn_entities()

    def _spawn_entities(self):
        # Spawn cats
        num_cats = 3
        for _ in range(num_cats):
            while True:
                col = random.randint(0, self.maze.width - 1)
                row = random.randint(0, self.maze.height - 1)
                if self.maze.grid[row][col] == 0 and \
                   (col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2) != self.maze.get_start_position() and \
                   (col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2) != self.cheese_pos:
                    self.cats.add(Cat(col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2, self.maze))
                    break
        
        # Spawn traps
        num_traps = 5
        for _ in range(num_traps):
            while True:
                col = random.randint(0, self.maze.width - 1)
                row = random.randint(0, self.maze.height - 1)
                if self.maze.grid[row][col] == 0 and \
                   (col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2) != self.maze.get_start_position() and \
                   (col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2) != self.cheese_pos and \
                   not any(trap.rect.collidepoint(col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2) for trap in self.traps):
                    trap_type = random.choice(TRAP_TYPES)
                    self.traps.add(Trap(col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2, trap_type=trap_type))
                    break

    def _reset_game(self):
        self.maze = Maze()
        self.player = Player(*self.maze.get_start_position())
        self.cats.empty()
        self.traps.empty()
        self.cheese_pos = self.maze.get_cheese_position()
        self._spawn_entities()
        self.score = INITIAL_SCORE
        self.start_time = pygame.time.get_ticks()
        self.game_state = "playing"

    def _draw_text(self, text, font, color, x, y):
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect(center=(x, y))
        self.screen.blit(text_surface, text_rect)

    def _handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if self.game_state == "start" and event.key == pygame.K_RETURN:
                    self.game_state = "playing"
                elif self.game_state in ["won", "lost"] and event.key == pygame.K_r:
                    self._reset_game()

    def _update_game_state(self):
        if self.game_state == "playing":
            self.player.update(self.maze)
            self.cats.update(self.player.rect)

            # Score decrement
            elapsed_time = (pygame.time.get_ticks() - self.start_time) / 1000
            self.score = max(0, INITIAL_SCORE - int(elapsed_time * SCORE_DECREMENT_PER_SECOND))

            # Check for cat collision
            if pygame.sprite.spritecollideany(self.player, self.cats):
                self.game_state = "lost"
            
            # Check for trap collision
            if pygame.sprite.spritecollideany(self.player, self.traps):
                self.game_state = "lost"

            # Check for cheese collision
            cheese_rect = pygame.Rect(self.cheese_pos[0] - CHEESE_SIZE // 2, self.cheese_pos[1] - CHEESE_SIZE // 2, CHEESE_SIZE, CHEESE_SIZE)
            if self.player.rect.colliderect(cheese_rect):
                self.game_state = "won"

    def _draw_game_elements(self):
        self.screen.fill(BLACK)
        self.maze.draw(self.screen)
        self.player.draw(self.screen)
        self.cats.draw(self.screen)
        self.traps.draw(self.screen)

        # Draw cheese
        pygame.draw.circle(self.screen, YELLOW, self.cheese_pos, CHEESE_SIZE // 2)

        # Draw score
        self._draw_text(f"Score: {self.score}", self.font, WHITE, SCREEN_WIDTH - 100, 20)

    def _draw_start_screen(self):
        self.screen.fill(BLACK)
        self._draw_text("Mouse Maze Game", self.font, WHITE, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        self._draw_text("Press ENTER to Start", self.font, WHITE, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10)

    def _draw_game_over_screen(self):
        self.screen.fill(BLACK)
        if self.game_state == "won":
            self._draw_text("YOU WON!", self.font, GREEN, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
            self._draw_text(f"Final Score: {self.score}", self.font, WHITE, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        else:
            self._draw_text("GAME OVER!", self.font, RED, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        self._draw_text("Press 'R' to Play Again", self.font, WHITE, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)

    def run(self):
        while True:
            self._handle_input()

            if self.game_state == "playing":
                self._update_game_state()
                self._draw_game_elements()
            elif self.game_state == "start":
                self._draw_start_screen()
            elif self.game_state in ["won", "lost"]:
                self._draw_game_over_screen()

            pygame.display.flip()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = Game()
    game.run()
