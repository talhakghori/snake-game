import pygame
import settings

class Snake:
    def __init__(self):
        head = (6, 6)
        middle = (5, 6)
        tail = (4, 6)
        self.body = [head, middle, tail]
        self.direction = (1, 0)
        self.next_direction = self.direction
    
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

        # Position the eyes according to the movement direction
        if self.direction == (1, 0):
            eye1, eye2 = (28, 12), (28, 28)
        elif self.direction == (-1, 0):
            eye1, eye2 = (12, 12), (12, 28)
        elif self.direction == (0, -1):
            eye1, eye2 = (12, 12), (28, 12)
        else:
            eye1, eye2 = (12, 28), (28, 28)

        pygame.draw.circle(screen, settings.EYE_COLOUR, 
            (headx + eye1[0], heady + eye1[1]), settings.EYE_RADIUS)
        pygame.draw.circle(screen, settings.EYE_COLOUR,
            (headx + eye2[0], heady + eye2[1]), settings.EYE_RADIUS)

    def move(self):
        self.direction = self.next_direction
        headx, heady = self.body[0]
        directionx, directiony = self.direction
        new_head = (headx + directionx, heady + directiony)
        self.body.insert(0, new_head)
        self.body.pop()

    def change_direction(self, new_direction):
        dx, dy = self.direction
        if self.next_direction == self.direction:
            if new_direction != (-dx, -dy):
                self.next_direction = new_direction