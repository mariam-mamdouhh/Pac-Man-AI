Pac-Man AI: Intelligent Ghost Pathfinding Using Search Algorithms
CS313 Artificial Intelligence project. You control Pac-Man, and a ghost chases you using a search algorithm chosen by the difficulty level.
How to run
You need Python 3 and Pygame. From the project folder:
pip install -r requirements.txt
python main.py
Controls
Where Key Action
Menu Up / Down Choose difficulty
Menu Enter Start the game
Menu Esc Quit
Game Arrow keys Move Pac-Man one cell
Game Esc Back to the menu
Win / Game Over R Restart
Win / Game Over M Main menu

Rules
Each dot is worth 10 points.
Eat all the dots to win.
If you and the ghost share a cell, the game is over.
Difficulty levels
Level Algorithm Behaviour
Easy DFS Goes deep first; the path is not guaranteed to be shortest
Medium BFS Fewest steps to Pac-Man's current cell
Hard A* Lowest total cost, using Manhattan distance and a cost map
The ghost moves every 350 ms on all levels. It recalculates its path when Pac-Man moves.
Special cells
Orange (cost 3): more expensive in A* planning only. DFS and BFS ignore the cost, and the ghost is not slowed.
Teal (speed zone): the ghost moves into these cells after 200 ms instead of 350 ms. No search algorithm takes this into account.
On-screen information
Explored: number of cells the last search visited.
Path: number of steps in the last calculated path.
Project structure
main.py            Game loop, menu, win/lose screens
game/maze.py       Maze layout, dots, cost map, speed zones
game/player.py     Pac-Man movement and score
game/ghost.py      Ghost AI and algorithm selection
algorithms/dfs.py  Depth-first search
algorithms/bfs.py  Breadth-first search
algorithms/astar.py  A* search
Limitations
One ghost and one fixed maze.
The ghost targets Pac-Man's current cell and does not predict movement.
Team
Member Contribution
Mohamed Elsayed Elfkey Maze, testing and documentation
Mohamed Wael Kotb Game logic and player
Yomna Mahmoud Mohamed BFS
Mariam Magdy Abdelzaher DFS
Ahmed Mohamed Mansour A*
Mariam Mamdouh Elzanaty Ghost AI and integration
