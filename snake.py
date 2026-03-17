import pygame
import random
import sys

pygame.init()

SIZE = 500
CELL_SIZE = 20
screen = pygame.display.set_mode((SIZE, SIZE))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
HEAD = (0, 255, 100)
FOOD = (255, 80, 80)
BLACK = (0, 0, 0)
DARK = (18, 18, 18)
GRID = (40, 40, 40)

move_delay = 120
last_move_time = pygame.time.get_ticks()

def load_best_score():
    try:
        with open("best_score.txt", "r") as f:
            return int(f.read())
    except:
        return 0

def save_best_score(score):
    with open("best_score.txt", "w") as f:
        f.write(str(score))

best_score = load_best_score()

def reset_game():
    snake = [(100, 100)]
    direction = (CELL_SIZE, 0)
    next_direction = direction
    food = (random.randrange(0, SIZE, CELL_SIZE),
            random.randrange(0, SIZE, CELL_SIZE))
    score = 0
    return snake, direction, next_direction, food, score

snake, direction, next_direction, food, score = reset_game()
game_over_flag = False

def draw():
    screen.fill(DARK)

    for x in range(0, SIZE, CELL_SIZE):
        pygame.draw.line(screen, GRID, (x, 0), (x, SIZE))
    for y in range(0, SIZE, CELL_SIZE):
        pygame.draw.line(screen, GRID, (0, y), (SIZE, y))

    now = pygame.time.get_ticks()
    t = (now - last_move_time) / move_delay
    t = min(t, 1)

    for i, part in enumerate(snake):
        x, y = part

        if i == 0:
            prev_x = x - direction[0]
            prev_y = y - direction[1]
            x = prev_x + (x - prev_x) * t
            y = prev_y + (y - prev_y) * t

        color = HEAD if i == 0 else GREEN
        pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE), border_radius=5)

    pygame.draw.circle(
        screen,
        FOOD,
        (food[0] + CELL_SIZE//2, food[1] + CELL_SIZE//2),
        CELL_SIZE//2
    )

    text = font.render(f"Score: {score}", True, WHITE)
    best = font.render(f"Best: {best_score}", True, WHITE)
    screen.blit(text, (10, 10))
    screen.blit(best, (10, 40))

    pygame.display.flip()

def draw_game_over():
    screen.fill(DARK)
    big_font = pygame.font.SysFont("Arial", 40, bold=True)

    text = big_font.render("GAME OVER", True, FOOD)
    score_text = font.render(f"Score: {score}", True, WHITE)
    best_text = font.render(f"Best: {best_score}", True, WHITE)
    restart_text = font.render("Press R to Restart", True, (180, 180, 180))

    screen.blit(text, (SIZE//2 - 140, SIZE//2 - 80))
    screen.blit(score_text, (SIZE//2 - 70, SIZE//2 - 10))
    screen.blit(best_text, (SIZE//2 - 70, SIZE//2 + 20))
    screen.blit(restart_text, (SIZE//2 - 120, SIZE//2 + 60))

    pygame.display.flip()

while True:
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if not game_over_flag:
                if event.key == pygame.K_w and direction != (0, CELL_SIZE):
                    next_direction = (0, -CELL_SIZE)
                if event.key == pygame.K_s and direction != (0, -CELL_SIZE):
                    next_direction = (0, CELL_SIZE)
                if event.key == pygame.K_a and direction != (CELL_SIZE, 0):
                    next_direction = (-CELL_SIZE, 0)
                if event.key == pygame.K_d and direction != (-CELL_SIZE, 0):
                    next_direction = (CELL_SIZE, 0)
            else:
                if event.key == pygame.K_r:
                    snake, direction, next_direction, food, score = reset_game()
                    game_over_flag = False

    if not game_over_flag and current_time - last_move_time > move_delay:
        last_move_time = current_time
        direction = next_direction
        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        snake.insert(0, head)

        if head == food:
            score += 1
            food = (random.randrange(0, SIZE, CELL_SIZE),
                    random.randrange(0, SIZE, CELL_SIZE))
        else:
            snake.pop()

        if (head[0] < 0 or head[0] >= SIZE or
            head[1] < 0 or head[1] >= SIZE or
            head in snake[1:]):
            if score > best_score:
                best_score = score
                save_best_score(best_score)
            game_over_flag = True

    if not game_over_flag:
        draw()
    else:
        draw_game_over()

    clock.tick(60)