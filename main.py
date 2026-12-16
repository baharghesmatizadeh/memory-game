import pygame
import random
import os

from settings import *
from card import Card

import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCORE_FILE = os.path.join(BASE_DIR, "scores.json")

BASE_SCORES = {
    4: 100,
    6: 200,
    8: 300,
    10: 400
}
pygame.init()

# ---------------- INITIAL SETTINGS ----------------

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Memory Match")

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("segoeui", 28, bold=True)
small_font = pygame.font.SysFont("segoeui", 21, bold=True)
title_font = pygame.font.SysFont("segoeui", 65, bold=True)


# ---------------- BACKGROUND ----------------

background = None

background_paths = [
    os.path.join(BASE_DIR, "assets", "game_bg.jpeg"),
    os.path.join(BASE_DIR, "game_bg.jpeg"),
    os.path.join(BASE_DIR, "assets", "game_bg.jpg"),
    os.path.join(BASE_DIR, "game_bg.jpg")
]

for path in background_paths:

    if os.path.exists(path):

        try:
            background = pygame.image.load(path).convert()

            background = pygame.transform.smoothscale(
                background,
                (WIDTH, HEIGHT)
            )

            print("Background loaded successfully!")
            print("Path:", path)

            break

        except pygame.error as error:
            print("Background loading error:", error)

if background is None:
    print("WARNING: Background image not found!")


def draw_background():

    if background is not None:
        screen.blit(background, (0, 0))

    else:
        screen.fill(DARK_PURPLE)

    overlay = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill((25, 15, 45, 80))

    screen.blit(overlay, (0, 0))


# ---------------- DRAW FUNCTIONS ----------------

def draw_text(text, font_type, color, x, y):

    image = font_type.render(
        text,
        True,
        color
    )

    rect = image.get_rect(
        center=(x, y)
    )

    screen.blit(image, rect)


def draw_button(rect, text, selected=False):

    color = PINK if selected else PURPLE

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=18
    )

    pygame.draw.rect(
        screen,
        WHITE,
        rect,
        3,
        border_radius=18
    )

    draw_text(
        text,
        font,
        WHITE,
        rect.centerx,
        rect.centery
    )


def format_time(seconds):

    minutes = seconds // 60
    seconds = seconds % 60

    return f"{minutes:02}:{seconds:02}"

def load_scores():

    if not os.path.exists(SCORE_FILE):
        return []

    try:
        with open(SCORE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_score(name, size, elapsed):

    remaining = max(0, TIME_LIMITS[size] - elapsed)

    base_score = BASE_SCORES[size]
    speed_bonus = remaining * 2

    final_score = base_score + speed_bonus

    scores = load_scores()

    scores.append({
        "name": name,
        "size": f"{size}x{size}",
        "score": final_score,
        "time": elapsed
    })

    scores.sort(
        key=lambda item: (-item["score"], item["time"])
    )

    with open(SCORE_FILE, "w", encoding="utf-8") as file:
        json.dump(scores, file, ensure_ascii=False, indent=4)

    return final_score


def scoreboard_page(size):

    # Each difficulty has its own records page.
    columns = {
        "rank": 120,
        "name": 340,
        "score": 590,
        "time": 820
    }

    while True:

        clock.tick(FPS)
        draw_background()

        draw_text(
            f"{size} x {size} LEADERBOARD",
            title_font,
            WHITE,
            WIDTH // 2,
            100
        )

        draw_text("RANK", small_font, GOLD, columns["rank"], 205)
        draw_text("NAME", small_font, GOLD, columns["name"], 205)
        draw_text("SCORE", small_font, GOLD, columns["score"], 205)
        draw_text("TIME", small_font, GOLD, columns["time"], 205)

        pygame.draw.line(screen, LIGHT_PINK, (70, 235), (930, 235), 2)

        scores = load_scores()
        level_scores = []

        for record in scores:
            if record.get("size") == f"{size}x{size}":
                level_scores.append(record)

        level_scores.sort(
            key=lambda item: (-item.get("score", 0), item.get("time", 0))
        )

        if len(level_scores) == 0:
            draw_text(
                "No records for this level yet!",
                font,
                WHITE,
                WIDTH // 2,
                380
            )

        else:
            for index, record in enumerate(level_scores[:10]):
                y = 275 + index * 40

                draw_text(str(index + 1), small_font, WHITE, columns["rank"], y)
                draw_text(str(record.get("name", "Player"))[:14], small_font, WHITE, columns["name"], y)
                draw_text(str(record.get("score", 0)), small_font, WHITE, columns["score"], y)
                draw_text(format_time(record.get("time", 0)), small_font, WHITE, columns["time"], y)

        back_button = pygame.Rect(WIDTH // 2 - 125, 700, 250, 55)
        draw_button(back_button, "BACK TO LEVELS")

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back_button.collidepoint(event.pos):
                    return True

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return True


def scoreboard_menu():

    sizes = [4, 6, 8, 10]
    buttons = {}

    for index, size in enumerate(sizes):
        buttons[size] = pygame.Rect(
            WIDTH // 2 - 150,
            245 + index * 85,
            300,
            60
        )

    back_button = pygame.Rect(WIDTH // 2 - 125, 650, 250, 55)

    while True:
        clock.tick(FPS)
        draw_background()

        draw_text("CHOOSE SCOREBOARD", title_font, WHITE, WIDTH // 2, 135)

        for size, rect in buttons.items():
            draw_button(rect, f"{size} x {size}")

        draw_button(back_button, "BACK TO MENU")
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for size, rect in buttons.items():
                    if rect.collidepoint(event.pos):
                        if not scoreboard_page(size):
                            return False
                        break

                if back_button.collidepoint(event.pos):
                    return True

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return True


def get_player_name():

    player_name = ""
    input_box = pygame.Rect(WIDTH // 2 - 180, 350, 360, 60)
    start_button = pygame.Rect(WIDTH // 2 - 125, 455, 250, 60)
    active = True

    while active:
        clock.tick(FPS)
        draw_background()

        draw_text("ENTER YOUR NAME", title_font, WHITE, WIDTH // 2, 190)
        draw_text("Press ENTER when you are ready", small_font, LIGHT_PINK, WIDTH // 2, 275)

        pygame.draw.rect(screen, WHITE, input_box, border_radius=12)
        pygame.draw.rect(screen, PURPLE, input_box, 3, border_radius=12)
        shown_name = player_name if player_name else "Your name..."
        name_color = BLACK if player_name else (150, 150, 150)
        image = font.render(shown_name, True, name_color)
        screen.blit(image, image.get_rect(center=input_box.center))

        draw_button(start_button, "START", True)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and player_name.strip():
                    return player_name.strip()
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                elif event.unicode.isprintable() and len(player_name) < 15:
                    player_name += event.unicode

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if start_button.collidepoint(event.pos) and player_name.strip():
                    return player_name.strip()

    return None


# ---------------- MENU ----------------

def menu():

    selected_size = 4

    sizes = [4, 6, 8, 10]

    buttons = {}

    for index, size in enumerate(sizes):

        rect = pygame.Rect(
            WIDTH // 2 - 120,
            280 + index * 75,
            240,
            55
        )

        buttons[size] = rect

    start_button = pygame.Rect(
        WIDTH // 2 - 130,
        600,
        260,
        65
    )

    score_button = pygame.Rect(
    WIDTH // 2 - 130,
    680,
    260,
    55
    )
    while True:

        clock.tick(FPS)

        draw_background()

        draw_text(
            "MEMORY MATCH",
            title_font,
            WHITE,
            WIDTH // 2,
            150
        )

        draw_text(
            "Choose your difficulty",
            font,
            LIGHT_PINK,
            WIDTH // 2,
            225
        )

        for size, rect in buttons.items():

            draw_button(
                rect,
                f"{size} x {size}",
                selected_size == size
            )

        draw_button(
            start_button,
            "START GAME",
            True
        )
        draw_button(score_button, "SCOREBOARD")
        pygame.display.flip()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return None

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    for size, rect in buttons.items():

                        if rect.collidepoint(event.pos):
                            selected_size = size

                    if start_button.collidepoint(event.pos):
                        return ("start", selected_size)

                    if score_button.collidepoint(event.pos):
                        return "scoreboard"

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    return None


# ---------------- CREATE CARDS ----------------

def create_cards(size):

    total_cards = size * size
    pair_count = total_cards // 2

    selected_items = random.sample(
        ITEMS,
        pair_count
    )

    card_data = selected_items + selected_items

    random.shuffle(card_data)

    margin_x = 35
    top_y = 145
    bottom_margin = 25

    available_width = WIDTH - 2 * margin_x
    available_height = HEIGHT - top_y - bottom_margin

    card_width = (
        available_width - (size - 1) * GAP
    ) // size

    card_height = (
        available_height - (size - 1) * GAP
    ) // size

    card_size = min(card_width, card_height)

    total_width = (
        size * card_size + (size - 1) * GAP
    )

    total_height = (
        size * card_size + (size - 1) * GAP
    )

    start_x = (WIDTH - total_width) // 2

    start_y = top_y + (
        available_height - total_height
    ) // 2

    cards = []

    for index, item in enumerate(card_data):

        row = index // size
        col = index % size

        x = start_x + col * (card_size + GAP)
        y = start_y + row * (card_size + GAP)

        name, emoji = item

        card = Card(
            x,
            y,
            card_size,
            card_size,
            name,
            emoji
        )

        cards.append(card)

    return cards


# ---------------- GAME ----------------

def play_game(size, player_name):
    score_saved = False
    final_score = 0
    cards = create_cards(size)

    total_pairs = (size * size) // 2

    moves = 0
    matched_pairs = 0

    selected_cards = []

    waiting = False
    wait_start = 0

    start_time = pygame.time.get_ticks()

    time_limit = TIME_LIMITS[size]

    game_over = False
    won = False
    finished_time = None

    while True:

        clock.tick(FPS)

        current_time = pygame.time.get_ticks()

        # Timer
        if finished_time is None:
            elapsed = (current_time - start_time) // 1000
        else:
            elapsed = finished_time

        remaining = max(0, time_limit - elapsed)

        if remaining == 0 and not won and not game_over:
            game_over = True
            finished_time = time_limit
            elapsed = finished_time
            remaining = 0

        # Hide cards after mismatch
        if waiting and current_time - wait_start >= 900:

            for card in selected_cards:
                card.hide()

            selected_cards = []
            waiting = False

        # Update animations
        for card in cards:
            card.update()

        # Background
        draw_background()

        # Header
        draw_text(
            f"Moves: {moves}",
            font,
            WHITE,
            150,
            65
        )

        draw_text(
            f"Time: {format_time(remaining)}",
            font,
            GOLD if remaining > 20 else RED,
            WIDTH // 2,
            65
        )

        draw_text(
            f"Pairs: {matched_pairs}/{total_pairs}",
            font,
            WHITE,
            WIDTH - 150,
            65
        )

        # Draw cards
        for card in cards:
            card.draw(screen)

        # Check win
        if matched_pairs == total_pairs and not won:

            won = True
            finished_time = elapsed

            if not score_saved:

                final_score = save_score(
                    player_name,
                    size,
                    finished_time
                )

                score_saved = True

        # ---------------- END SCREEN ----------------

        if won or game_over:

            overlay = pygame.Surface(
                (WIDTH, HEIGHT),
                pygame.SRCALPHA
            )

            overlay.fill((20, 10, 35, 200))

            screen.blit(overlay, (0, 0))

            if won:

                draw_text(
                    "YOU WIN!",
                    title_font,
                    GREEN,
                    WIDTH // 2,
                    300
                )

                message = (
                    f"Completed in {format_time(finished_time)}"
                )

                draw_text(
                    f"Score: {final_score}",
                    font,
                    GOLD,
                    WIDTH // 2,
                    435
                )

            else:

                draw_text(
                    "TIME'S UP!",
                    title_font,
                    RED,
                    WIDTH // 2,
                    300
                )

                message = "Better luck next time!"

            draw_text(
                message,
                font,
                WHITE,
                WIDTH // 2,
                390
            )

            restart_button = pygame.Rect(
                WIDTH // 2 - 130,
                500,
                260,
                60
            )

            menu_button = pygame.Rect(
                WIDTH // 2 - 130,
                575,
                260,
                60
            )

            draw_button(
                restart_button,
                "PLAY AGAIN",
                True
            )

            draw_button(
                menu_button,
                "MAIN MENU"
            )

        pygame.display.flip()

        # ---------------- EVENTS ----------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button != 1:
                    continue

                # End screen buttons
                if won or game_over:

                    if restart_button.collidepoint(event.pos):
                        return "restart"

                    if menu_button.collidepoint(event.pos):
                        return "menu"

                    continue

                if waiting:
                    continue

                if len(selected_cards) >= 2:
                    continue

                # Card clicks
                for card in cards:

                    if (
                        card.rect.collidepoint(event.pos)
                        and not card.opened
                        and not card.matched
                        and not card.animating
                    ):

                        card.flip()

                        selected_cards.append(card)

                        if len(selected_cards) == 2:

                            moves += 1

                            first = selected_cards[0]
                            second = selected_cards[1]

                            if first.name == second.name:

                                first.matched = True
                                second.matched = True

                                matched_pairs += 1

                                selected_cards = []

                            else:

                                waiting = True

                                wait_start = pygame.time.get_ticks()

                        break


# ---------------- MAIN ----------------

def main():

    while True:

        result = menu()

        if result is None:
            break

        if result == "scoreboard":

            if not scoreboard_menu():
                break

            continue

        if result[0] == "start":

            selected_size = result[1]

            player_name = get_player_name()

            if player_name is None:
                continue

            while True:

                game_result = play_game(
                    selected_size,
                    player_name
                )

                if game_result is False:
                    pygame.quit()
                    return

                if game_result == "restart":
                    continue

                if game_result == "menu":
                    break

    pygame.quit()


if __name__ == "__main__":
    main()



