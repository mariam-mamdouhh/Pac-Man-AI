
# Pac-Man AI
### Intelligent Ghost Pathfinding Using Search Algorithms

**Course:** CS313 – Artificial Intelligence

A Pac-Man game where you control Pac-Man while an intelligent ghost chases you using a search algorithm selected according to the difficulty level.

## How to Run

You need Python 3 and Pygame.

From the project folder, run:

```bash
pip install -r requirements.txt
python main.py
```

## Controls

| Screen | Key | Action |
|---|---|---|
| Menu | Up / Down | Choose difficulty |
| Menu | Enter | Start the game |
| Menu | Esc | Quit |
| Game | Arrow Keys | Move Pac-Man one cell |
| Game | Esc | Back to the menu |
| Win / Game Over | R | Restart |
| Win / Game Over | M | Return to main menu |

## Rules

- Each dot is worth **10 points**.
- Eat all the dots to win.
- If Pac-Man and the ghost share the same cell, the game is over.

## Difficulty Levels

| Level | Algorithm | Behaviour |
|---|---|---|
| Easy | DFS | Goes deep first; the path is not guaranteed to be shortest. |
| Medium | BFS | Finds the path with the fewest steps to Pac-Man's current cell. |
| Hard | A* | Finds the lowest total-cost path using Manhattan distance and a cost map. |

### Ghost Behaviour

- The ghost moves every **350 ms** on all levels.
- It recalculates its path whenever Pac-Man moves.

## Special Cells

- **Orange (Cost 3):** More expensive in A* planning only. DFS and BFS ignore the cost, and the ghost is not slowed down.
- **Teal (Speed Zone):** The ghost moves into these cells after **200 ms** instead of 350 ms.
- No search algorithm takes speed zones into account.

## On-Screen Information

- **Explored:** Number of cells visited by the last search.
- **Path:** Number of steps in the last calculated path.

## Project Structure

```text
Pac-Man AI/
│
├── main.py
│
├── game/
│   ├── maze.py
│   ├── player.py
│   └── ghost.py
│
├── algorithms/
│   ├── dfs.py
│   ├── bfs.py
│   └── astar.py
│
└── requirements.txt
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Game loop, menu, win/lose screens |
| `game/maze.py` | Maze layout, dots, cost map, speed zones |
| `game/player.py` | Pac-Man movement and score |
| `game/ghost.py` | Ghost AI and algorithm selection |
| `algorithms/dfs.py` | Depth-First Search |
| `algorithms/bfs.py` | Breadth-First Search |
| `algorithms/astar.py` | A* Search |

## Limitations

- One ghost and one fixed maze.
- The ghost targets Pac-Man's current cell and does not predict future movement.

## Team Members & Contributions

| Team Member | Contribution |
|---|---|
| Mohamed Elsayed Elfkey | Maze, testing and documentation |
| Mohamed Wael Kotb | Game logic and player |
| Yomna Mahmoud Mohamed | BFS |
| Mariam Magdy Abdelzaher | DFS |
| Ahmed Mohamed Mansour | A* |
| Mariam Mamdouh Elzanaty | Ghost AI and integration |
