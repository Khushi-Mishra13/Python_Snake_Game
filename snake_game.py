import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game window
WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED   = (255, 0, 0)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 8

# Fonts
font = pygame.font.SysFont('Arial', 25)

def draw_snake(snake):
    for block in snake:
        pygame.draw.rect(win, GREEN, (*block, BLOCK_SIZE, BLOCK_SIZE))

def draw_food(food_pos):
    pygame.draw.rect(win, RED, (*food_pos, BLOCK_SIZE, BLOCK_SIZE))

def draw_score(score):
    text = font.render(f"Score: {score}", True, BLACK)
    win.blit(text, (10, 10))

def game_over_screen(score):
    win.fill(WHITE)
    text1 = font.render("Game Over!", True, RED)
    text2 = font.render(f"Score: {score}", True, BLACK)
    text3 = font.render("Press Enter to Play Again or Esc to Quit", True, BLACK)
    win.blit(text1, (WIDTH // 2 - 60, HEIGHT // 2 - 60))
    win.blit(text2, (WIDTH // 2 - 40, HEIGHT // 2 - 30))
    win.blit(text3, (WIDTH // 2 - 180, HEIGHT // 2))
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    main()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

def main():
    snake = [(100, 100)]
    direction = (BLOCK_SIZE, 0)
    food = (
        random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE,
        random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
    )
    score = 0

    while True:
        clock.tick(FPS)
        win.fill(WHITE)

        # Handle input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, BLOCK_SIZE):
                    direction = (0, -BLOCK_SIZE)
                elif event.key == pygame.K_DOWN and direction != (0, -BLOCK_SIZE):
                    direction = (0, BLOCK_SIZE)
                elif event.key == pygame.K_LEFT and direction != (BLOCK_SIZE, 0):
                    direction = (-BLOCK_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction != (-BLOCK_SIZE, 0):
                    direction = (BLOCK_SIZE, 0)

        # Move snake
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])
        snake.insert(0, new_head)

        # Check collision with walls
        if (new_head[0] < 0 or new_head[0] >= WIDTH or
            new_head[1] < 0 or new_head[1] >= HEIGHT or
            new_head in snake[1:]):
            game_over_screen(score)

        # Check if food is eaten
        if new_head == food:
            score += 1
            food = (
                random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE,
                random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
            )
        else:
            snake.pop()

        draw_snake(snake)
        draw_food(food)
        draw_score(score)

        pygame.display.update()

if __name__ == "__main__":
    main()
