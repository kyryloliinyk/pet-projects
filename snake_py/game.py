import time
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

head_pos_x = int(max_snake_cells_x/2) * SNAKE_CELL_SIZE
head_pos_y = int(max_snake_cells_y/2) * SNAKE_CELL_SIZE

movement_dir_x = 0
movement_dir_y = -1

def game_over():
    font = pygame.font.SysFont(None, 50)
    text = font.render('Game over :(', True, pygame.Color('red'))
    screen.blit(text, [screen_size_x/2, screen_size_y/2])

def out_of_game_board(x, y):
    return x >= screen_size_x or x < 0 or y >= screen_size_y or y < 0

game_active = True

while game_active:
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
    if out_of_game_board(head_pos_x, head_pos_y):
        game_over()
        pygame.display.flip()
        time.sleep(2)
        game_active = False
        
    
    # update position once per frame (not per event)
    head_pos_x += movement_dir_x * SNAKE_CELL_SIZE
    head_pos_y += movement_dir_y * SNAKE_CELL_SIZE

    # draw the snake head
    pygame.draw.rect(screen, pygame.Color('black'), [head_pos_x, head_pos_y, SNAKE_CELL_SIZE, SNAKE_CELL_SIZE])
    
    pygame.display.flip()
    clock.tick(fps)
