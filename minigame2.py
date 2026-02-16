import pygame
import random
pygame.init()
w, h = 600, 400
screen = pygame.display.set_mode((w, h))
pygame.display.set_caption("Snake Game")
white = (255, 255, 255)
green = (0, 180, 0)
red = (200, 0, 0)
black = (0, 0, 0)
clock = pygame.time.Clock()
block = 10
speed = 15
font = pygame.font.SysFont(None, 35)
def show_message(text, color):
    img = font.render(text, True, color)
    screen.blit(img, [w / 6, h / 3])

def draw(snake):
    for part in snake:
        pygame.draw.rect(screen, green, [part[0], part[1], block, block])

def run():
    over = False
    lost = False
    x = w / 2
    y = h / 2
    dx = 0
    dy = 0
    snake = []
    length = 1
    food_x = round(random.randrange(0, w - block) / 10.0) * 10
    food_y = round(random.randrange(0, h - block) / 10.0) * 10

    while not over:
        while lost:
            screen.fill(black)
            show_message("Game Over - Q quit C retry", red)
            pygame.display.update()
            for e in pygame.event.get():
                if e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_q:
                        over = True
                        lost = False
                    if e.key == pygame.K_c:
                        run()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                over = True
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_LEFT:
                    dx = -block
                    dy = 0
                elif e.key == pygame.K_RIGHT:
                    dx = block
                    dy = 0
                elif e.key == pygame.K_UP:
                    dy = -block
                    dx = 0
                elif e.key == pygame.K_DOWN:
                    dy = block
                    dx = 0

        if x >= w or x < 0 or y >= h or y < 0:
            lost = True

        x += dx
        y += dy
        screen.fill(black)

        pygame.draw.rect(screen, red, [food_x, food_y, block, block])

        head = [x, y]
        snake.append(head)

        if len(snake) > length:
            del snake[0]

        for part in snake[:-1]:
            if part == head:
                lost = True

        draw(snake)
        pygame.display.update()

        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, w - block) / 10.0) * 10
            food_y = round(random.randrange(0, h - block) / 10.0) * 10
            length += 1

        clock.tick(speed)

    pygame.quit()
    quit()
run()