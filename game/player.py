
import pygame

from game.maze import MAZE, DOTS, TILE_SIZE


class Player:

    def __init__(self):

        for row in range(len(MAZE)):
            for col in range(len(MAZE[row])):
                if MAZE[row][col] == "P":
                    self.row = row
                    self.col = col

        self.color = (255, 220, 0)
        self.radius = 14
        self.score = 0

    def move(self, row_change, col_change):

        new_row = self.row + row_change
        new_col = self.col + col_change

        if not (0 <= new_row < len(MAZE)):
            return

        if not (0 <= new_col < len(MAZE[0])):
            return

        if MAZE[new_row][new_col] == "#":
            return

        self.row = new_row
        self.col = new_col

        if (self.row, self.col) in DOTS:
            DOTS.remove((self.row, self.col))
            self.score += 10

    def handle_key(self, key):

        if key == pygame.K_UP:
            self.move(-1, 0)

        elif key == pygame.K_DOWN:
            self.move(1, 0)

        elif key == pygame.K_LEFT:
            self.move(0, -1)

        elif key == pygame.K_RIGHT:
            self.move(0, 1)

    def draw(self, screen, offset_x, offset_y):

        x = offset_x + self.col * TILE_SIZE + TILE_SIZE // 2
        y = offset_y + self.row * TILE_SIZE + TILE_SIZE // 2

        pygame.draw.circle(
            screen,
            self.color,
            (x, y),
            self.radius
        )
