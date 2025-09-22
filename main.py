import pygame
import random
import sys

# Inisialisasi pygame
pygame.init()

# Screen
screen_width = 400
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird")

# Warna
white   = (255, 255, 255)
green   = (0, 255, 43)
blue    = (0, 150, 255)
black   = (0, 0, 0)
yellow  = (255, 255, 0)

# Font
font = pygame.font.SysFont(None, 48)
small_font = pygame.font.SysFont(None, 32)

# Clock
clock = pygame.time.Clock()
fps = 60

# Bird
bird_x = 50
bird_y = 300
bird_radius = 10
bird_velocity = 0
gravity = 0.5
jump = -8

# Pipa
pipe_width = 70
pipe_gap = 150
pipe_velocity = 3
pipes = []

# Score
score = 0

# Suara (hanya point)
try:
    point_sound = pygame.mixer.Sound("assets/point.wav")  # suara skor
except:
    point_sound = None

point_sound = pygame.mixer.Sound("assets/point.wav")
point_sound.set_volume(0.5)  # atur volume jadi 30% dari maksimal


def draw_bird(x, y):
    pygame.draw.circle(screen, yellow, (int(x), int(y)), bird_radius)


def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, green, pipe)


def check_collision(bird_rect, pipes):
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            return True
    if bird_rect.top <= 0 or bird_rect.bottom >= screen_height:
        return True
    return False


def quit_game():
    pygame.quit()
    sys.exit()


# 🔹 START MENU
def start_menu():
    while True:
        screen.fill(blue)
        title = font.render("Flappy Bird", True, white)
        text = small_font.render("Press SPACE to Start", True, white)

        screen.blit(title, (screen_width // 2 - title.get_width() // 2, 200))
        screen.blit(text, (screen_width // 2 - text.get_width() // 2, 300))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return  # keluar dari menu, masuk game

        clock.tick(fps)


# 🔹 MAIN GAME
def main_game():
    global bird_y, bird_velocity, pipes, score
    bird_y = 300
    bird_velocity = 0
    pipes = []
    score = 0

    pipe_frequency = 1500
    last_pipe = pygame.time.get_ticks()

    running = True
    while running:
        screen.fill(blue)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_velocity = jump

        # Bird
        bird_velocity += gravity
        bird_y += bird_velocity
        bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius,
                                bird_radius * 2, bird_radius * 2)
        draw_bird(bird_x, bird_y)

        # Pipes
        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_frequency:
            pipe_height = random.randint(100, 400)
            top_pipe = pygame.Rect(screen_width, 0, pipe_width, pipe_height)
            bottom_pipe = pygame.Rect(
                screen_width, pipe_height + pipe_gap, pipe_width, screen_height - pipe_height - pipe_gap)
            pipes.append(top_pipe)
            pipes.append(bottom_pipe)
            last_pipe = time_now

        for pipe in pipes:
            pipe.x -= pipe_velocity

        draw_pipes(pipes)

        # Hapus pipa keluar layar
        pipes = [pipe for pipe in pipes if pipe.right > 0]

        # Cek tabrakan
        if check_collision(bird_rect, pipes):
            running = False

        # Score
        for pipe in pipes:
            if pipe.right == bird_x:  # ketika burung melewati pipa
                score += 0.5
                if point_sound:
                    point_sound.play()

        score_text = font.render(str(int(score)), True, white)
        screen.blit(score_text, (screen_width // 2, 20))

        pygame.display.update()
        clock.tick(fps)

    game_over()


# 🔹 GAME OVER
def game_over():
    while True:
        screen.fill(black)
        over_text = font.render("GAME OVER", True, green)
        restart_text = small_font.render("Press R to Restart or Q to Quit", True, green)

        screen.blit(over_text, (screen_width // 2 - over_text.get_width() // 2, 200))
        screen.blit(restart_text, (screen_width // 2 - restart_text.get_width() // 2, 300))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main_game()
                if event.key == pygame.K_q:
                    quit_game()

        clock.tick(fps)


# 🔹 RUN PROGRAM
start_menu()
main_game()
