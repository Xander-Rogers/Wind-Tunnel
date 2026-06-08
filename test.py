import pygame

# Define some colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)


# This is a simple class that will help us print to the screen
# It has nothing to do with the joysticks, just outputing the
# information.
class TextPrint:
    def __init__(self):
        self.reset()
        self.font = pygame.font.Font(None, 20)

    def print(self, screen, textString):
        textBitmap = self.font.render(textString, True, BLACK)
        screen.blit(textBitmap, [self.x, self.y])
        self.y += self.line_height

    def reset(self):
        self.x = 10
        self.y = 10
        self.line_height = 15

    def indent(self):
        self.x += 10

    def unindent(self):
        self.x -= 10


pygame.init()

# Set the width and height of the screen [width,height]
screen_width = 800
screen_height = 800

screen = pygame.display.set_mode((screen_width,screen_height))

pygame.display.set_caption("Wind Tunnel Test")

# Loop until the user clicks the close button.
done = False

# Used to manage how fast the screen updates
clock = pygame.time.Clock()

# Initialize the joysticks
pygame.joystick.init()

# Get ready to print
textPrint = TextPrint()

# Create two circles

circle_1 = pygame.Rect(100, 10, 10, 50)
circle_2 = pygame.Rect(200, 200, 50, 50)

x_speed, y_speed = 10, 4

# -------- Main Program Loop -----------
while not done:
    # EVENT PROCESSING STEP
    for event in pygame.event.get():  # User did something
        if event.type == pygame.QUIT:  # If user clicked close
            done = True  # Flag that we are done so we exit this loop

    # DRAWING STEP
    # First, clear the screen to white. Don't put other drawing commands
    # above this, or they will be erasing what you have drawn.
    screen.fill(WHITE)
    textPrint.reset()

    # Go ahead and update the screen with what we've drawn.
    circle_1.x += x_speed
    circle_1.y += y_speed

    #Collision with borders
    if circle_1.right >= screen_width or circle_1.left <= 0:
        x_speed *= -1
    if circle_1.bottom >= screen_height or circle_1.top <= 0:
        y_speed *= -1



    # Limit frames per second
    clock.tick(60)

    # Check for collision between the two circles
    if circle_1.colliderect(circle_2):
        print("Collision detected!")
        pygame.draw.circle(screen, RED, (circle_1.centerx, circle_1.centery), circle_1.width // 2)
        pygame.draw.circle(screen, RED, (circle_2.centerx, circle_2.centery), circle_2.width // 2)
        # Collision with circles
        if circle_1.left == circle_2.right:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
        if circle_1.right == circle_2.right:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
        if circle_1.bottomright == circle_2.topleft:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
        if circle_1.bottomleft == circle_2.topright:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
        if circle_1.bottom == circle_2.top:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
        if circle_1.topright == circle_2.bottomleft:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
            y_speed += 1
        if circle_1.topleft == circle_2.topright:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
            y_speed += 1
        if circle_1.top == circle_2.bottom:
            x_speed *= -1
            x_speed += 1
            y_speed *= -1
            y_speed += 1
        pygame.display.flip()
    else:
        pygame.draw.circle(screen, BLACK, (circle_1.centerx, circle_1.centery), circle_1.width // 2)
        pygame.draw.circle(screen, BLACK, (circle_2.centerx, circle_2.centery), circle_2.width // 2)
        pygame.display.flip()


pygame.quit()
