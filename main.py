"""Main window and map grid (Nabil)."""
import pygame

from movement import SIZE, create_map

CELL = 30


def main():
    pygame.init()
    screen = pygame.display.set_mode((SIZE * CELL, SIZE * CELL))
    pygame.display.set_caption("Flood Relief Boat Planner")
    grid = create_map()
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                rect = (col * CELL, row * CELL, CELL, CELL)
                pygame.draw.rect(screen, (120, 180, 230), rect)
                pygame.draw.rect(screen, (255, 255, 255), rect, 1)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()

