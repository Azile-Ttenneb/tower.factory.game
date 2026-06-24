#一个基于pygame的游戏
from game import Game
import pygame
import config

if __name__ == '__main__':
    # 初始化pygame
    pygame.init()
    pygame.display.set_caption(config.WINDOW_TITLE)
    window = pygame.display.set_mode(config.SCREEN_SIZE)
    window.fill(config.SCREEN_COLOR)

    pygame.draw.line(window, 'red', (50, 50), (150, 150), 5)
    pygame.draw.aaline(window, 'green', (50, 100), (150, 200), 5)

    pygame.draw.lines(window, 'blue', True, [(50, 200), (150, 300), (250, 200)], 5)
    
    pygame.draw.rect(window, 'yellow', (100, 100, 200, 100), 5)
    pygame.draw.circle(window, 'red', (200, 200), 50, 5)

    pygame.draw.polygon(window, 'green', [(100, 100), (200, 200), (300, 100)], 5)

    pygame.draw.ellipse(window, 'orange', (200, 200, 100, 50), 5)
    pygame.draw.arc(window, 'purple', (200, 200, 100, 50), 0, 1, 5)

    isRunning = True
    while isRunning:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                isRunning = False
                break
        pygame.display.update()
        
    pygame.quit()



    #game = Game()
    #game.run()
