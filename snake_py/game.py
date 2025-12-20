import pygame
pygame.init()

screen_size_x = 1024
screen_size_y = 1024
fps = 5

screen = pygame.display.set_mode((screen_size_x, screen_size_y))
clock = pygame.time.Clock()
background = pygame.image.load('snake_py/snake_bg.png').convert()
pygame.display.set_caption('Snake')

SNAKE_CELL_SIZE = screen_size_x/40 #(25,6 px)

max_snake_cells_x = int(screen_size_x/SNAKE_CELL_SIZE) #(40,96 cells)
max_snake_cells_y = int(screen_size_y/SNAKE_CELL_SIZE) #(40,96 cells)

init_pos_x = int(max_snake_cells_x/2) * SNAKE_CELL_SIZE
init_pos_y = int(max_snake_cells_y/2) * SNAKE_CELL_SIZE

movement_dir_x = 0
movement_dir_y = -1

while True:
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                movement_dir_x = -1
                movement_dir_y = 0
            if event.key == pygame.K_RIGHT:
                movement_dir_x = 1
                movement_dir_y = 0
            if event.key == pygame.K_UP:
                movement_dir_x = 0
                movement_dir_y = -1
            if event.key == pygame.K_DOWN:
                movement_dir_x = 0
                movement_dir_y = 1
    # update position once per frame (not per event)
    init_pos_x += movement_dir_x * SNAKE_CELL_SIZE
    init_pos_y += movement_dir_y * SNAKE_CELL_SIZE

    # draw the snake head
    pygame.draw.rect(screen, pygame.Color('black'), [init_pos_x, init_pos_y, SNAKE_CELL_SIZE, SNAKE_CELL_SIZE])
    
    pygame.display.flip()
    clock.tick(fps)
