#一个基于pygame的游戏
import pygame
import config

class Game:
    def __init__(self):#初始化游戏
        pygame.init() #初始化pygame
        self.screen = pygame.display.set_mode(config.SCREEN_SIZE) #设置游戏窗口大小为屏幕尺寸
        self.screen.fill((255, 255, 255)) #设置游戏窗口背景颜色为白色
        pygame.display.set_caption(config.WINDOW_TITLE)
        self.clock = pygame.time.Clock()
        self.is_running = True
        # 初始化启动窗口
        self.start_window()
        
    def run(self):#游戏主循环
        while self.is_running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.is_running = False
            pygame.display.flip()
            self.clock.tick(60)

    def start_window(self):#初始化启动窗口
        # 增加按钮，开始游戏、游戏设置、退出游戏
        self.start_button = pygame.Rect(100, 100, 100, 50)
        self.settings_button = pygame.Rect(200, 100, 100, 50)
        self.quit_button = pygame.Rect(300, 100, 100, 50)
        # 绘制按钮
        #self.draw_buttons()

