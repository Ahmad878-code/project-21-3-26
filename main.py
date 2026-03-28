import pygame

# 1. Start the Pygame engine
pygame.init()

# 2. Set the window size (Width, Height)
screen = pygame.display.set_mode((800, 600))

# 3. Give your window a title
pygame.display.set_caption("My First Game Screen")

# This variable keeps our game running
running = True

# --- MAIN GAME LOOP ---
while running:
    # Check for "Events" (things the user does)
    for event in pygame.event.get():
        # If the user clicks the [X] button, stop the loop
        if event.type == pygame.QUIT:
            running = False

    # 4. Fill the screen with a color (Red, Green, Blue)
    # (50, 150, 255) is a nice sky blue
    screen.fill((50, 150, 255))

    # 5. Update the display to show what we drew
    pygame.display.flip()

# 6. Cleanly close the window
pygame.quit()
