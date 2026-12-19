import pygame
import random
import os

pygame.init()

# =========================
# CONFIG
# =========================
WIDTH, HEIGHT = 800, 600
GRID = 20
FPS = 10
BREAK_TIME = 180  # 3 minutes

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Focus Break Snake")

clock = pygame.time.Clock()

FONT = pygame.font.SysFont("consolas", 22)
BIG = pygame.font.SysFont("consolas", 48)

# =========================
# COLORS
# =========================
BG = (12, 12, 18)
GREEN = (80, 220, 120)
DARK = (40, 160, 90)
RED = (240, 80, 80)
GOLD = (255, 215, 0)
BLUE = (80, 160, 255)
WHITE = (240, 240, 240)
GRAY = (120, 120, 120)

# =========================
# GAME STATE
# =========================
MENU, PLAYING, PAUSED, END = "menu", "playing", "paused", "end"
state = MENU

# =========================
# SNAKE
# =========================
class Snake:
    def __init__(self):
        self.body = [(400, 300), (380, 300), (360, 300)]
        self.dx = GRID
        self.dy = 0
        self.grow = 0

    def change_dir(self, dx, dy):
        if (dx, dy) == (-self.dx, -self.dy):
            return
        self.dx, self.dy = dx, dy

    def move(self):
        x, y = self.body[0]
        head = ((x + self.dx) % WIDTH, (y + self.dy) % HEIGHT)  # wrap-around
        self.body.insert(0, head)

        if self.grow > 0:
            self.grow -= 1
        else:
            self.body.pop()

    def draw(self):
        for i, s in enumerate(self.body):
            color = GREEN if i == 0 else DARK
            pygame.draw.rect(screen, color, (*s, GRID, GRID))

# =========================
# FOOD
# =========================
class Fruit:
    def __init__(self):
        self.spawn()

    def spawn(self):
        self.x = random.randint(0, WIDTH//GRID - 1) * GRID
        self.y = random.randint(0, HEIGHT//GRID - 1) * GRID
        self.type = random.choice(["normal", "gold"])

    def draw(self):
        color = RED if self.type == "normal" else GOLD
        pygame.draw.circle(screen, color, (self.x + 10, self.y + 10), 8)

# =========================
# BOMB (NON-LETHAL)
# =========================
class Bomb:
    def __init__(self):
        self.spawn()

    def spawn(self):
        self.x = random.randint(0, WIDTH//GRID - 1) * GRID
        self.y = random.randint(0, HEIGHT//GRID - 1) * GRID

    def draw(self):
        pygame.draw.rect(screen, GRAY, (self.x, self.y, GRID, GRID))

# =========================
# INIT
# =========================
snake = Snake()
fruit = Fruit()
bombs = [Bomb() for _ in range(4)]

score = 0
start_ticks = pygame.time.get_ticks()
paused_time = 0

# =========================
# RESET
# =========================
def reset():
    global snake, fruit, bombs, score, start_ticks
    snake = Snake()
    fruit = Fruit()
    bombs = [Bomb() for _ in range(4)]
    score = 0
    start_ticks = pygame.time.get_ticks()

# =========================
# DRAW UI
# =========================
def draw_text(text, x, y, font=FONT, color=WHITE):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# =========================
# GAME LOOP
# =========================
running = True

while running:
    clock.tick(FPS)
    screen.fill(BG)

    # TIMER
    elapsed = (pygame.time.get_ticks() - start_ticks) // 1000
    remaining = max(0, BREAK_TIME - elapsed)

    if remaining <= 0:
        state = END

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if state == MENU:
                if event.key == pygame.K_RETURN:
                    state = PLAYING
                    reset()

            elif state == PLAYING:
                if event.key == pygame.K_p:
                    state = PAUSED

                if event.key == pygame.K_UP:
                    snake.change_dir(0, -GRID)
                if event.key == pygame.K_DOWN:
                    snake.change_dir(0, GRID)
                if event.key == pygame.K_LEFT:
                    snake.change_dir(-GRID, 0)
                if event.key == pygame.K_RIGHT:
                    snake.change_dir(GRID, 0)

            elif state == PAUSED:
                if event.key == pygame.K_p:
                    state = PLAYING

            elif state == END:
                if event.key == pygame.K_RETURN:
                    state = MENU

    # =========================
    # UPDATE GAME
    # =========================
    if state == PLAYING:

        snake.move()

        # fruit collision
        if snake.body[0][0] == fruit.x and snake.body[0][1] == fruit.y:
            score += 10 if fruit.type == "normal" else 25
            snake.grow += 1
            fruit.spawn()

        # bomb penalty (NOT death)
        for b in bombs:
            if abs(snake.body[0][0] - b.x) < 20 and abs(snake.body[0][1] - b.y) < 20:
                score = max(0, score - 5)
                b.spawn()

    # =========================
    # DRAW GAME
    # =========================
    if state == MENU:
        draw_text("FOCUS BREAK SNAKE", 220, 200, BIG)
        draw_text("Press ENTER to start break", 260, 300)
        draw_text("3 minute chill reward game", 260, 340)

    elif state == PLAYING:

        snake.draw()
        fruit.draw()

        for b in bombs:
            b.draw()

        draw_text(f"Score: {score}", 10, 10)
        draw_text(f"Time Left: {remaining}s", 10, 40)

    elif state == PAUSED:
        draw_text("PAUSED", 330, 250, BIG)
        draw_text("Press P to resume", 300, 320)

    elif state == END:
        draw_text("BREAK COMPLETE", 250, 220, BIG, GOLD)
        draw_text(f"Final Score: {score}", 300, 300)
        draw_text("Press ENTER to return", 270, 350)

    pygame.display.flip()

pygame.quit()
