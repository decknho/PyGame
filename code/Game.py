import pygame

from code.Menu import Menu

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode(size=(830, 480))

    def run(self, ):
        while True:
            menu = Menu(self.window)
            menu.run()
            pass

            # check for all events
            for event in pygame.event.get():
                # if the event is quit, then exit the program
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()