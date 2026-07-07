import pygame 

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    running = True

    # Event Loop
    while running: # While the game is running
        for event in pygame.event.get(): # Get all events
            if event.type == pygame.QUIT: # If the user clicks the close button
                running = False     # Set running to False to exit the loop

        screen.fill((0, 0, 0))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
