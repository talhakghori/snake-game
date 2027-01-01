import pygame
import settings
from snake import Snake

pygame.init()

screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
pygame.display.set_caption("SNAKE GAME")
clock = pygame.time.Clock()

# Draw the checkerboard grid
def draw_grid():
    for row in range(settings.GRID_SIZE):
        for col in range(settings.GRID_SIZE):
            
            # Switch colours based on cell coordinates
            if (row + col) % 2 == 0:
                colour = settings.GRID_LIGHT_COLOUR
            else:
                colour = settings.GRID_DARK_COLOUR

            # Convert grid coordinates to pixels
            x = col * settings.CELL_SIZE
            y = row * settings.CELL_SIZE + settings.SCORE_DISPLAY_HEIGHT

            pygame.draw.rect(screen, colour, 
                (x, y, settings.CELL_SIZE, settings.CELL_SIZE))

running = True
snake = Snake()

MOVE_EVENT = pygame.USEREVENT
interval = int(1000 / settings.SNAKE_SPEED)
pygame.time.set_timer(MOVE_EVENT, interval)

# Main game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == MOVE_EVENT:
            snake.move()
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_w, pygame.K_UP):
                snake.change_direction((0, -1))
            elif event.key in (pygame.K_s, pygame.K_DOWN):
                snake.change_direction((0, 1))
            elif event.key in (pygame.K_a, pygame.K_LEFT):
                snake.change_direction((-1, 0))
            elif event.key in (pygame.K_d, pygame.K_RIGHT):
                snake.change_direction((1, 0))

    # Clear previous frame before rendering the next one
    screen.fill(settings.BACKGROUND_COLOUR)
    draw_grid()
    snake.draw(screen)
    pygame.display.flip()
    clock.tick(settings.FPS)

pygame.quit()