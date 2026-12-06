
import pygame

from game.maze import (
    draw_maze,
    MAZE,
    TILE_SIZE,
    BLACK,
    WHITE,
    DOTS,
    reset_dots
)

from game.player import Player
from game.ghost import Ghost


pygame.init()

# Window settings
WIDTH = 900
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man AI")

clock = pygame.time.Clock()

# Fonts
title_font = pygame.font.Font(None, 65)
font = pygame.font.Font(None, 30)
small_font = pygame.font.Font(None, 24)

# Maze position
offset_x = (WIDTH - len(MAZE[0]) * TILE_SIZE) // 2
offset_y = 130

# Difficulty options
difficulties = ["EASY", "MEDIUM", "HARD"]
selected_difficulty = 0

# Game variables
player = None
ghost = None

game_state = "MENU"
difficulty = "EASY"


def start_game():

    global player, ghost, game_state, difficulty

    difficulty = difficulties[selected_difficulty]

    reset_dots()

    player = Player()
    ghost = Ghost()

    ghost.set_difficulty(difficulty)

    game_state = "PLAYING"


def draw_text(text, font, color, x, y, center=True):

    surface = font.render(text, True, color)

    if center:
        rect = surface.get_rect(center=(x, y))
        screen.blit(surface, rect)
    else:
        screen.blit(surface, (x, y))


def draw_menu():

    screen.fill(BLACK)

    draw_text(
        "PAC-MAN AI",
        title_font,
        (255, 220, 0),
        WIDTH // 2,
        150
    )

    draw_text(
        "CHOOSE DIFFICULTY",
        font,
        WHITE,
        WIDTH // 2,
        260
    )

    for i, level in enumerate(difficulties):

        if i == selected_difficulty:
            color = (255, 220, 0)
            prefix = "> "
        else:
            color = WHITE
            prefix = "  "

        algorithm_names = {
            "EASY": "DFS",
            "MEDIUM": "BFS",
            "HARD": "A*"
        }

        draw_text(
            prefix + level + " - " + algorithm_names[level],
            font,
            color,
            WIDTH // 2,
            330 + i * 55
        )

    draw_text(
        "UP / DOWN : SELECT",
        small_font,
        WHITE,
        WIDTH // 2,
        540
    )

    draw_text(
        "ENTER : START GAME",
        small_font,
        WHITE,
        WIDTH // 2,
        575
    )


def draw_game():

    screen.fill(BLACK)

    draw_maze(screen, offset_x, offset_y)

    ghost.draw(screen, offset_x, offset_y)

    player.draw(screen, offset_x, offset_y)

    # Game information
    score_text = f"Score: {player.score}"

    algorithm_text = f"AI: {ghost.algorithm}"

    explored_text = f"Explored: {len(ghost.visited)}"

    path_length = max(0, len(ghost.path) - 1)

    path_text = f"Path: {path_length}"

    draw_text(
        score_text, font, WHITE, 20, 30, center=False
    )

    draw_text(
        f"Level: {difficulty}",
        font,
        (255, 220, 0),
        200, 30, center=False
    )

    draw_text(
        algorithm_text,
        font,
        (255, 220, 0),
        400, 30, center=False
    )

    draw_text(
        explored_text,
        font,
        WHITE,
        550, 30, center=False
    )

    draw_text(
        path_text,
        font,
        WHITE,
        750, 30, center=False
    )


def draw_end_screen():

    draw_game()

    if game_state == "WON":
        message = "YOU WIN!"
        color = (50, 220, 100)

    else:
        message = "GAME OVER!"
        color = (255, 70, 70)

    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(190)
    overlay.fill(BLACK)

    screen.blit(overlay, (0, 0))

    draw_text(
        message,
        title_font,
        color,
        WIDTH // 2,
        HEIGHT // 2 - 50
    )

    draw_text(
        "R : RESTART",
        font,
        WHITE,
        WIDTH // 2,
        HEIGHT // 2 + 20
    )

    draw_text(
        "M : MAIN MENU",
        font,
        WHITE,
        WIDTH // 2,
        HEIGHT // 2 + 60
    )


# Main game loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Menu controls
            if game_state == "MENU":

                if event.key == pygame.K_UP:
                    selected_difficulty = (
                        selected_difficulty - 1
                    ) % len(difficulties)

                elif event.key == pygame.K_DOWN:
                    selected_difficulty = (
                        selected_difficulty + 1
                    ) % len(difficulties)

                elif event.key == pygame.K_RETURN:
                    start_game()

                elif event.key == pygame.K_ESCAPE:
                    running = False

            # Playing controls
            elif game_state == "PLAYING":

                if event.key == pygame.K_ESCAPE:
                    game_state = "MENU"

                else:
                    player.handle_key(event.key)

            # End screen controls
            elif game_state in ("WON", "LOST"):

                if event.key == pygame.K_r:
                    start_game()

                elif event.key == pygame.K_m:
                    game_state = "MENU"

    # Update game
    if game_state == "PLAYING":

        current_time = pygame.time.get_ticks()

        ghost.update(
            player.row,
            player.col,
            current_time
        )

        # Check collision
        if (
            player.row == ghost.row
            and player.col == ghost.col
        ):
            game_state = "LOST"

        # Check winning condition
        elif len(DOTS) == 0:
            game_state = "WON"

        draw_game()

    elif game_state == "MENU":

        draw_menu()

    elif game_state in ("WON", "LOST"):

        draw_end_screen()

    pygame.display.update()

    clock.tick(60)


pygame.quit()
