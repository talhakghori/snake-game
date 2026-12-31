import pygame
import settings

class Snake:
    def __init__(self):
        head = (6, 6)
        middle = (5, 6)
        tail = (4, 6)
        self.body = [head, middle, tail]
        self.direction = (1, 0)
    
    def draw(self, screen):
        size = settings.CELL_SIZE - 2 * settings.SNAKE_PADDING

        for x, y in self.body:
            # Convert grid coordinates to pixel
            pixelx = x * settings.CELL_SIZE
            pixely = y * settings.CELL_SIZE + settings.SCORE_DISPLAY_HEIGHT

            pygame.draw.rect(screen, settings.SNAKE_COLOUR,
                (pixelx + settings.SNAKE_PADDING, 
                 pixely + settings.SNAKE_PADDING, size, size),
                 border_radius = settings.SNAKE_BORDER_RADIUS)

        # Draw eyes on the head
        headx, heady, = self.body[0]
        headx *= settings.CELL_SIZE
        heady = heady * settings.CELL_SIZE + settings.SCORE_DISPLAY_HEIGHT

        pygame.draw.circle(screen, settings.EYE_COLOUR, 
            (headx + 28, heady + 12), settings.EYE_RADIUS)
        pygame.draw.circle(screen, settings.EYE_COLOUR,
            (headx + 28, heady + 28), settings.EYE_RADIUS)

    def move(self):
        headx, heady = self.body[0]
        directionx, directiony = self.direction
        new_head = (headx + directionx, heady + directiony)
        self.body.insert(0, new_head)
        self.body.pop()