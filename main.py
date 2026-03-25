import pygame

from player import Player
from logger import log_state
from constants import SCREEN_HEIGHT, SCREEN_WIDTH

def main():
    pygame.init()
    
    clock = pygame.time.Clock()
    dt = 0

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    game_running = True

    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    #Game Loop Start

    while game_running == True:
        
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
                #Checks if exit clicked and stops the loop.

        screen.fill("black")
        player.draw(screen)

        player.update(dt)

        #Set Clock Speed to 60fps and sets delta time (time between ticks)
        clock.tick(60)
        dt = clock.tick(60)/1000
        #print(dt)




        #Refresh Screen (Redraw Screen)
        pygame.display.flip()
        

        

if __name__ == "__main__":
    main()
