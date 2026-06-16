import pygame
import random

pygame.init()

# Window Settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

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


def draw_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


def message(text, color, y_offset=0):
    msg = big_font.render(text, True, color)
    rect = msg.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(msg, rect)


def game():
    snake_x = WIDTH // 2
    snake_y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake = []
    snake_length = 1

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

        screen.fill(BLACK)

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
            food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
            food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)
            snake_length += 1

        draw_score(snake_length - 1)

        pygame.display.update()
        clock.tick(SPEED)

    # Game Over Screen
    waiting = True

    while waiting:
        screen.fill(BLACK)

        message("GAME OVER", RED, -40)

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


game()