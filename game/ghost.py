
import pygame

from game.maze import MAZE, TILE_SIZE, SPEED_ZONES

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.astar import astar


class Ghost:

    def __init__(self):

        # Find ghost starting position
        for row in range(len(MAZE)):
            for col in range(len(MAZE[row])):

                if MAZE[row][col] == "G":
                    self.row = row
                    self.col = col

        self.color = (255, 50, 50)
        self.radius = 14

        # Difficulty settings
        self.algorithm = "DFS"
        self.move_delay = 350
        self.last_move_time = 0

        # Path information
        self.path = []
        self.visited = set()

        self.last_goal = None
        self.path_index = 0

    def set_difficulty(self, difficulty):

        settings = {
            "EASY": ("DFS", 350),
            "MEDIUM": ("BFS", 350),
            "HARD": ("A*", 350)
        }

        self.algorithm, self.move_delay = settings[difficulty]

        self.path = []
        self.visited = set()

        self.last_goal = None
        self.path_index = 0

        self.last_move_time = 0

    def calculate_path(self, start, goal):

        if self.algorithm == "DFS":

            self.path, self.visited = dfs(
                start,
                goal,
                return_visited=True
            )

        elif self.algorithm == "BFS":

            self.path, self.visited = bfs(
                start,
                goal,
                return_visited=True
            )

        elif self.algorithm == "A*":

            self.path, self.visited = astar(
                start,
                goal,
                return_visited=True
            )

        self.path_index = 0
        self.last_goal = goal

    def update(self, player_row, player_col, current_time):

        start = (self.row, self.col)
        goal = (player_row, player_col)

        # Recalculate when player changes position
        if goal != self.last_goal or not self.path:

            self.calculate_path(start, goal)

        # Check if a path exists
        if not self.path:
            return

        if self.path_index >= len(self.path) - 1:
            return

        # Get next cell
        next_position = self.path[self.path_index + 1]

        # Speed zone movement
        if next_position in SPEED_ZONES:
            current_delay = 200
        else:
            current_delay = self.move_delay

        # Wait before moving
        if current_time - self.last_move_time < current_delay:
            return

        self.last_move_time = current_time

        # Move one step
        self.path_index += 1

        self.row, self.col = self.path[self.path_index]

    def draw(self, screen, offset_x, offset_y):

        # Draw remaining path
        for row, col in self.path[self.path_index + 1:]:

            x = offset_x + col * TILE_SIZE + TILE_SIZE // 2
            y = offset_y + row * TILE_SIZE + TILE_SIZE // 2

            pygame.draw.circle(
                screen,
                (135, 105, 45),
                (x, y),
                3
            )

        # Draw ghost
        x = (
            offset_x
            + self.col * TILE_SIZE
            + TILE_SIZE // 2
        )

        y = (
            offset_y
            + self.row * TILE_SIZE
            + TILE_SIZE // 2
        )

        pygame.draw.circle(
            screen,
            self.color,
            (x, y),
            self.radius
        )
