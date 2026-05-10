import pygame

print("Setup Started")
pygame.init()
window = pygame.display.set_mode((830, 480))
print("Setup Finished")

print("Loop Started")

while True:
    # check for all events
    for event in pygame.event.get():
        # if the event is quit, then exit the program
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()