
import pygame

TILE_SIZE = 40

MAZE = [
    "###############",
    "#P....#.......#",
    "#.....#....G..#",
    "#.....#..###..#",
    "#.............#",
    "#..###........#",
    "#.............#",
    "#..###..###...#",
    "#.............#",
    "#.....#.......#",
    "#.....#.......#",
    "#.............#",
    "###############"
]

BLACK = (0, 0, 0)
BLUE = (30, 60, 220)
WHITE = (255, 255, 255)
RED = (255, 50, 50)

# High cost areas for A*
COST_MAP = {
    (4, 3): 3,
    (4, 4): 3,
    (4, 5): 3,

    (6, 8): 3,
    (6, 9): 3,
    (6, 10): 3
}

# Speed areas for the ghost
SPEED_ZONES = {
    (8, 8),
    (8, 9),
    (8, 10)
}

COST_COLOR = (255, 140, 0)
SPEED_COLOR = (0, 200, 180)

# Store all dots positions
DOTS = set()


def reset_dots():

    DOTS.clear()

    for row in range(len(MAZE)):
        for col in range(len(MAZE[row])):

            if MAZE[row][col] == ".":
                DOTS.add((row, col))


reset_dots()


def draw_maze(screen, offset_x, offset_y):

    rows = len(MAZE)
    cols = len(MAZE[0])

    for row in range(rows):
        for col in range(cols):

            x = offset_x + col * TILE_SIZE
            y = offset_y + row * TILE_SIZE

            cell = MAZE[row][col]
            position = (row, col)

            if cell == "#":

                pygame.draw.rect(
                    screen,
                    BLUE,
                    (x, y, TILE_SIZE, TILE_SIZE)
                )

            else:

                # Draw high cost zone
                if position in COST_MAP:

                    pygame.draw.rect(
                        screen,
                        COST_COLOR,
                        (x + 3, y + 3, TILE_SIZE - 6, TILE_SIZE - 6),
                        2,
                        border_radius=5
                    )

                    # Show cost value
                    font = pygame.font.Font(None, 18)

                    cost_text = font.render(
                        str(COST_MAP[position]),
                        True,
                        COST_COLOR
                    )

                    screen.blit(
                        cost_text,
                        (x + 3, y + 2)
                    )

                # Draw speed zone
                if position in SPEED_ZONES:

                    pygame.draw.rect(
                        screen,
                        SPEED_COLOR,
                        (x + 3, y + 3, TILE_SIZE - 6, TILE_SIZE - 6),
                        2,
                        border_radius=5
                    )

                # Draw dots
                if position in DOTS:

                    pygame.draw.circle(
                        screen,
                        WHITE,
                        (
                            x + TILE_SIZE // 2,
                            y + TILE_SIZE // 2
                        ),
                        4
                    )
