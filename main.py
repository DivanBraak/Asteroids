import pygame
import sys

from player import Player
from logger import log_state, log_event
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    
    clock = pygame.time.Clock()
    dt = 0

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #Creates Screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #Creates groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    

    #adds classes to groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,drawable,updatable)

    #creates instances of player and asteroidfield
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()

    #Game Loop Start
    game_running = True

    while game_running == True:
        
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
                #Checks if exit clicked and stops the loop.

        screen.fill("black")
        

        #Update drawables
        for thing in drawable:
            thing.draw(screen)
        

        #Update updatables
        updatable.update(dt)


        #Update Collisions
        for asteroid in asteroids:
            if asteroid.collides_with(player) == True:
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot) == True:
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()






        #Set Clock Speed to 60fps and sets delta time (time between ticks)
        clock.tick(60)
        dt = clock.tick(60)/1000
        #print(dt)

        #Refresh Screen (Redraw Screen)
        pygame.display.flip()
        

        

if __name__ == "__main__":
    main()
