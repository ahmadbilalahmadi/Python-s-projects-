"""
SPACE SHOOTER — A complete beginner-friendly Pygame game
Controls:
  Arrow keys or WASD : Move spaceship
  SPACE              : Shoot
  P                  : Pause / resume
  R                  : Restart after Game Over
  ESC                : Quit
"""

import random
import sys
import pygame

# -------------------- 1. Initialize Pygame --------------------
pygame.init()

WIDTH, HEIGHT = 800, 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()

# -------------------- 2. Colors and fonts --------------------
BLACK = (5, 8, 22)
WHITE = (240, 245, 255)
CYAN = (70, 220, 255)
GREEN = (90, 255, 130)
RED = (255, 80, 90)
YELLOW = (255, 220, 70)
PURPLE = (180, 100, 255)
GRAY = (150, 160, 180)

font = pygame.font.SysFont("arial", 24)
big_font = pygame.font.SysFont("arial", 52, bold=True)
medium_font = pygame.font.SysFont("arial", 34, bold=True)

# -------------------- 3. Game settings --------------------
PLAYER_SPEED = 5
BULLET_SPEED = 8
ENEMY_BASE_SPEED = 2.0
SHOOT_DELAY = 250  # milliseconds

# -------------------- 4. Background stars --------------------
stars = []
for _ in range(90):
    stars.append([
        random.randrange(0, WIDTH),
        random.randrange(0, HEIGHT),
        random.choice([1, 1, 2, 2, 3])
    ])

# -------------------- 5. Game state --------------------
def reset_game():
    """Reset all game objects and values."""
    global player, bullets, enemies, score, lives
    global last_shot, enemy_spawn_timer, game_over, paused

    player = pygame.Rect(WIDTH // 2 - 22, HEIGHT - 75, 44, 44)
    bullets = []
    enemies = []
    score = 0
    lives = 3
    last_shot = 0
    enemy_spawn_timer = 0
    game_over = False
    paused = False

reset_game()

# -------------------- 6. Drawing helpers --------------------
def draw_text(text, selected_font, color, x, y, center=False):
    image = selected_font.render(text, True, color)
    rect = image.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(image, rect)

def draw_player():
    """Draw a spaceship using polygons (no image files needed)."""
    cx = player.centerx
    top = player.top
    points = [
        (cx, top),
        (player.left, player.bottom),
        (cx, player.bottom - 10),
        (player.right, player.bottom),
    ]
    pygame.draw.polygon(screen, CYAN, points)
    pygame.draw.polygon(screen, WHITE, points, 2)
    pygame.draw.rect(screen, PURPLE, (cx - 5, top + 19, 10, 15))

def draw_enemy(enemy):
    """Draw an enemy ship."""
    cx = enemy.centerx
    points = [
        (enemy.left, enemy.top),
        (enemy.right, enemy.top),
        (cx, enemy.bottom),
    ]
    pygame.draw.polygon(screen, RED, points)
    pygame.draw.polygon(screen, YELLOW, points, 2)

def draw_background():
    screen.fill(BLACK)
    for star in stars:
        pygame.draw.circle(screen, WHITE, (star[0], star[1]), star[2])

def draw_hud():
    level = 1 + score // 100
    draw_text(f"Score: {score}", font, WHITE, 15, 12)
    draw_text(f"Lives: {lives}", font, GREEN if lives > 1 else RED, 15, 42)
    draw_text(f"Level: {level}", font, YELLOW, WIDTH - 115, 12)

# -------------------- 7. Main game loop --------------------
running = True

while running:
    dt = clock.tick(FPS)
    now = pygame.time.get_ticks()

    # Events (keyboard/window actions)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_p and not game_over:
                paused = not paused

            if event.key == pygame.K_r and game_over:
                reset_game()

    keys = pygame.key.get_pressed()

    # Move stars slowly for a space effect
    if not paused and not game_over:
        for star in stars:
            star[1] += star[2]
            if star[1] >= HEIGHT:
                star[1] = 0
                star[0] = random.randrange(WIDTH)

    draw_background()

    if not paused and not game_over:
        # Player movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += PLAYER_SPEED

        # Keep player inside the window
        player.clamp_ip(screen.get_rect())

        # Shoot bullets while Space is held
        if keys[pygame.K_SPACE] and now - last_shot >= SHOOT_DELAY:
            bullet = pygame.Rect(player.centerx - 4, player.top - 12, 8, 18)
            bullets.append(bullet)
            last_shot = now

        # Move bullets
        for bullet in bullets[:]:
            bullet.y -= BULLET_SPEED
            if bullet.bottom < 0:
                bullets.remove(bullet)

        # Spawn enemies
        enemy_spawn_timer += dt
        spawn_delay = max(300, 900 - (score // 100) * 70)
        if enemy_spawn_timer >= spawn_delay:
            enemy_width = random.randint(32, 48)
            enemy_height = random.randint(28, 40)
            enemy = pygame.Rect(
                random.randint(0, WIDTH - enemy_width),
                -enemy_height,
                enemy_width,
                enemy_height
            )
            enemies.append(enemy)
            enemy_spawn_timer = 0

        # Move enemies
        enemy_speed = ENEMY_BASE_SPEED + (score // 100) * 0.35
        for enemy in enemies[:]:
            enemy.y += int(enemy_speed)

            # Enemy reaches the bottom: lose one life
            if enemy.top > HEIGHT:
                enemies.remove(enemy)
                lives -= 1
                if lives <= 0:
                    game_over = True

            # Enemy hits player
            elif enemy.colliderect(player):
                enemies.remove(enemy)
                lives -= 1
                if lives <= 0:
                    game_over = True

        # Bullet-enemy collisions
        for bullet in bullets[:]:
            hit_enemy = None
            for enemy in enemies:
                if bullet.colliderect(enemy):
                    hit_enemy = enemy
                    break

            if hit_enemy is not None:
                if bullet in bullets:
                    bullets.remove(bullet)
                if hit_enemy in enemies:
                    enemies.remove(hit_enemy)
                score += 10

    # Draw game objects
    for bullet in bullets:
        pygame.draw.rect(screen, YELLOW, bullet)
        pygame.draw.rect(screen, WHITE, bullet, 1)

    for enemy in enemies:
        draw_enemy(enemy)

    if not game_over:
        draw_player()

    draw_hud()

    # Pause overlay
    if paused:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))
        draw_text("PAUSED", big_font, YELLOW, WIDTH // 2, HEIGHT // 2 - 20, center=True)
        draw_text("Press P to continue", font, WHITE, WIDTH // 2, HEIGHT // 2 + 35, center=True)

    # Game Over overlay
    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 190))
        screen.blit(overlay, (0, 0))
        draw_text("GAME OVER", big_font, RED, WIDTH // 2, HEIGHT // 2 - 70, center=True)
        draw_text(f"Final Score: {score}", medium_font, WHITE, WIDTH // 2, HEIGHT // 2, center=True)
        draw_text("Press R to restart", font, YELLOW, WIDTH // 2, HEIGHT // 2 + 55, center=True)
        draw_text("Press ESC to quit", font, WHITE, WIDTH // 2, HEIGHT // 2 + 90, center=True)
        draw_text("Ahmad Bilal Ahmadi ", font, RED, WIDTH//5, HEIGHT//4+60,center=True)
    pygame.display.flip()

pygame.quit()
sys.exit()
