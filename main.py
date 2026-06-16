import pygame
import random

pygame.init()
difficulty = "Medium"

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

def load_high_score():
    try:
        with open("highscore.txt", "r") as file:
            return int(file.read())
    except:
        return 0


def save_high_score(score):
    with open("highscore.txt", "w") as file:
        file.write(str(score))



BLUE = (52, 152, 219)
DARK_BLUE = (41, 128, 185)
GRAY = (70, 70, 70)
start_button = pygame.Rect(300, 180, 200, 60)
settings_button = pygame.Rect(300, 270, 200, 60)
highscore_button = pygame.Rect(300, 360, 200, 60)
exit_button = pygame.Rect(300, 450, 200, 60)
easy_button = pygame.Rect(300, 180, 200, 60)
medium_button = pygame.Rect(300, 260, 200, 60)
hard_button = pygame.Rect(300, 340, 200, 60)
back_button = pygame.Rect(300, 450, 200, 60)
pygame.mixer.init()

background = pygame.image.load("assets/background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

eat_sound = pygame.mixer.Sound("assets/eat.mp3")
gameover_sound = pygame.mixer.Sound("assets/gameover.wav")
pygame.mixer.music.load("assets/background.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

# Colors
BLACK = (20, 20, 20)
GREEN = (0, 255, 0)
RED = (255, 50, 50)
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)

# Snake Settings
BLOCK = 20
SPEED = 10

font = pygame.font.SysFont("arial", 30)
big_font = pygame.font.SysFont("arial", 50)

clock = pygame.time.Clock()


def draw_score(score, high_score):
    high_text = font.render(
        f"High Score: {high_score}",
        True,
        WHITE
    )
    screen.blit(high_text, (550, 10))
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


def message(text, color, y_offset=0):
    msg = big_font.render(text, True, color)
    rect = msg.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(msg, rect)


def game():
    global SPEED
    SPEED = 10

    snake_x = WIDTH // 2
    snake_y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake = []
    snake_length = 1
    high_score = load_high_score()

    food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

    game_over = False

    while not game_over:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -BLOCK
                    y_change = 0
                elif event.key == pygame.K_RIGHT:
                    x_change = BLOCK
                    y_change = 0
                elif event.key == pygame.K_UP:
                    x_change = 0
                    y_change = -BLOCK
                elif event.key == pygame.K_DOWN:
                    x_change = 0
                    y_change = BLOCK

        snake_x += x_change
        snake_y += y_change

        # Wall Collision
        if (
            snake_x < 0
            or snake_x >= WIDTH
            or snake_y < 0
            or snake_y >= HEIGHT
        ):
            game_over = True

        screen.blit(background, (0, 0))

        # Food
        pygame.draw.rect(screen, RED, [food_x, food_y, BLOCK, BLOCK])
        # Snake Head
        snake_head = [snake_x, snake_y]
        snake.append(snake_head)

        if len(snake) > snake_length:
            del snake[0]

        # Self Collision
        for segment in snake[:-1]:
            if segment == snake_head:
                game_over = True

        # Draw Snake
        for segment in snake:
            pygame.draw.rect(
                screen,
                GREEN,
                [segment[0], segment[1], BLOCK, BLOCK]
            )

        # Eat Food
        if snake_x == food_x and snake_y == food_y:
            eat_sound.play()
            food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
            food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)
            snake_length += 1

        draw_score(snake_length - 1, high_score)

        pygame.display.update()
        clock.tick(SPEED)
        if difficulty == "Easy":
          SPEED = 7
        elif difficulty == "Medium":
         SPEED = 10
        else:
         SPEED = 15

    # Check and save high score
    if snake_length - 1 > high_score:
        save_high_score(snake_length - 1)

    # Game Over Screen
    waiting = True
    gameover_played = False

    while waiting:
        screen.fill(BLACK)
        for x in range(0, WIDTH, BLOCK):
            pygame.draw.line(
                screen,
                (40, 40, 40),
                (x, 0),
                (x, HEIGHT)
            )

        for y in range(0, HEIGHT, BLOCK):
            pygame.draw.line(
                screen,
                (40, 40, 40),
                (0, y),
                (WIDTH, y)
            )

        message("GAME OVER", RED, -40)
        if not gameover_played:
            gameover_sound.play()
            gameover_played = True

        score_text = font.render(
            f"Final Score: {snake_length - 1}",
            True,
            WHITE
        )
        screen.blit(score_text, (WIDTH // 2 - 80, HEIGHT // 2 + 20))

        restart = font.render(
            "Press R to Restart",
            True,
            BLUE
        )
        screen.blit(restart, (WIDTH // 2 - 120, HEIGHT // 2 + 70))

        quit_text = font.render(
            "Press Q to Quit",
            True,
            WHITE
        )
        screen.blit(quit_text, (WIDTH // 2 - 100, HEIGHT // 2 + 110))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game()
                    return
                elif event.key == pygame.K_q:
                    pygame.quit()
                    return

def menu():

    running = True

    while running:

        screen.fill((20,20,20))

        title = big_font.render("SNAKE GAME", True, GREEN)
        screen.blit(title, (220,70))

        draw_button(start_button, "Start Game")
        draw_button(settings_button, "Settings")
        draw_button(highscore_button, "High Score")
        draw_button(exit_button, "Exit")
        

        pygame.display.update()

        # =========================
        # EVENT HANDLING (IMPORTANT)
        # =========================
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()

                # START GAME
                if start_button.collidepoint(mouse_pos):
                    game()   # start snake game

                # SETTINGS
                elif settings_button.collidepoint(mouse_pos):
                    difficulty_menu()
                # HIGH SCORE
                elif highscore_button.collidepoint(mouse_pos):
                    show_high_score()

                # EXIT
                elif exit_button.collidepoint(mouse_pos):
                    pygame.quit()
                    return
def show_high_score():

    running = True
    high_score = load_high_score()

    while running:

        screen.fill((20,20,20))

        title = big_font.render("HIGH SCORE", True, GREEN)
        screen.blit(title, (250, 150))

        score_text = font.render(
            f"Highest Score: {high_score}",
            True,
            WHITE
        )
        screen.blit(score_text, (280, 280))

        back_text = font.render("Press ESC to go back", True, WHITE)
        screen.blit(back_text, (250, 400))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
def settings_menu():

    running = True

    while running:

        screen.fill((20,20,20))

        title = big_font.render("SETTINGS", True, GREEN)
        screen.blit(title, (280, 150))

        text = font.render("No settings yet (coming soon)", True, WHITE)
        screen.blit(text, (200, 300))

        back = font.render("Press ESC to go back", True, WHITE)
        screen.blit(back, (250, 400))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return                            

def start_menu():

    waiting = True

    while waiting:

        screen.blit(background, (0, 0))

        title = big_font.render(
            "SNAKE GAME",
            True,
            (0, 255, 0)
        )

        screen.blit(title, (250, 200))

        start_text = font.render(
            "Press SPACE to Start",
            True,
            (255, 255, 255)
        )

        screen.blit(start_text, (240, 300))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    waiting = False
def draw_button(rect, text):

    mouse_pos = pygame.mouse.get_pos()

    if rect.collidepoint(mouse_pos):
        color = (41, 128, 185)  # darker blue
    else:
        color = (52, 152, 219)  # normal blue

    pygame.draw.rect(screen, color, rect, border_radius=10)

    label = font.render(text, True, WHITE)
    label_rect = label.get_rect(center=rect.center)

    screen.blit(label, label_rect)

def difficulty_menu():
    global difficulty

    running = True

    while running:

        screen.fill((20, 20, 20))

        title = big_font.render("DIFFICULTY", True, GREEN)
        screen.blit(title, (260, 80))

        draw_button(easy_button, "Easy")
        draw_button(medium_button, "Medium")
        draw_button(hard_button, "Hard")
        draw_button(back_button, "Back")

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()

                if easy_button.collidepoint(mouse_pos):
                    difficulty = "Easy"
                    return

                elif medium_button.collidepoint(mouse_pos):
                    difficulty = "Medium"
                    return

                elif hard_button.collidepoint(mouse_pos):
                    difficulty = "Hard"
                    return

                elif back_button.collidepoint(mouse_pos):
                    return

menu()
             