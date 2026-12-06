
import heapq
from game.maze import MAZE, COST_MAP


def heuristic(position, goal):
    return abs(position[0] - goal[0]) + abs(position[1] - goal[1])


def astar(start, goal, return_visited=False):
    priority_queue = []

    heapq.heappush(
        priority_queue,
        (heuristic(start, goal), 0, start)
    )

    parents = {start: None}
    costs = {start: 0}
    visited = set()

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while priority_queue:
        f_score, current_cost, current = heapq.heappop(
            priority_queue
        )

        if current in visited:
            continue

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

            # Get the cost of entering the next cell
            step_cost = COST_MAP.get(neighbor, 1)

            new_cost = current_cost + step_cost

            if new_cost < costs.get(neighbor, float("inf")):
                costs[neighbor] = new_cost
                parents[neighbor] = current

                priority = new_cost + heuristic(neighbor, goal)

                heapq.heappush(
                    priority_queue,
                    (priority, new_cost, neighbor)
                )

    if return_visited:
        return [], visited

    return []
