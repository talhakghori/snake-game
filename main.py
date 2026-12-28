import pygame
import settings

pygame.init()

screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT)) # CREATES WINDOW
pygame.display.set_caption("SNAKE GAME") # WINDOW TITLE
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

            pygame.draw.rect(screen, colour, (x, y, settings.CELL_SIZE, settings.CELL_SIZE))

running = True

# Main game loop
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear previous frame before drawing the next one
    screen.fill(settings.BACKGROUND_COLOUR)
    draw_grid()
    pygame.display.flip()
    clock.tick(settings.FPS)

pygame.QUIT()