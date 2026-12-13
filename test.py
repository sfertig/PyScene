import pygame

from src.PyScene import *

Game.init(640, 360, "Test - 01", "darkblue") #init game with width, height, title, background color and application mode

Rect(0, 0, 32, 32, Color(255, 0, 0))

class CamMove(GameObj):
    def __init__(self):
        super().__init__()
    def update(self):
        Game.cam.pos+=Keys.get_vector(Keys.a, Keys.d, Keys.w, Keys.s)*Game.dt*500

class UI(GameObj):
    def __init__(self):
        super().__init__()
        self.rect = pygame.Rect(100, 100, 100, 100)

    def render(self, screen):
        pygame.draw.rect(Game.ui_screen, "green", self.rect)

CamMove()
UI()

while True:
    Game.update()
    Game.render(True, True, True)