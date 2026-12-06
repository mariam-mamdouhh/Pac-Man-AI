
from collections import deque

from game.maze import MAZE


def bfs(start, goal, return_visited=False):

    queue = deque([start])

    discovered = {start}
    visited = set()

    parents = {start: None}

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:

        current = queue.popleft()
        visited.add(current)

        if current == goal:

            path = []
            position = goal

            while position is not None:
                path.append(position)
                position = parents[position]

            path.reverse()

            if return_visited:
                return path, visited

            return path

        row, col = current

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            neighbor = (new_row, new_col)

            if not (0 <= new_row < len(MAZE)):
                continue

            if not (0 <= new_col < len(MAZE[0])):
                continue

            if MAZE[new_row][new_col] == "#":
                continue

            if neighbor in discovered:
                continue

            discovered.add(neighbor)
            parents[neighbor] = current
            queue.append(neighbor)

    if return_visited:
        return [], visited

    return []
