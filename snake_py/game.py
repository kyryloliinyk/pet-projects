import pygame
pygame.init()

screen_x = 1024
screen_y = 1024
fps = 5

screen = pygame.display.set_mode((screen_x, screen_y))
clock = pygame.time.Clock()
background = pygame.image.load('snake_py/snake_bg.png').convert()
pygame.display.set_caption('Snake')

SNAKE_SIZE = 15
cells_x = int(screen_x/SNAKE_SIZE)
cells_y = int(screen_y/SNAKE_SIZE)

x = int(cells_x/2) * SNAKE_SIZE
y = int(cells_y/2) * SNAKE_SIZE

dx = 0
dy = -1

while True:
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                dx = -1
                dy = 0
            if event.key == pygame.K_RIGHT:
                dx = 1
                dy = 0
            if event.key == pygame.K_UP:
                dx = 0
                dy = -1
            if event.key == pygame.K_DOWN:
                dx = 0
                dy = 1
    # update position once per frame (not per event)
    x += dx * SNAKE_SIZE
    y += dy * SNAKE_SIZE

    # draw the snake head
    pygame.draw.rect(screen, pygame.Color('black'), [x, y, SNAKE_SIZE, SNAKE_SIZE])
    
    pygame.display.flip()
    clock.tick(fps)
