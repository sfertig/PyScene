import pygame
from ..Math import Vector2D
from ..Game import Game
from ..utils import Color

from .GameObj import GameObj

class Rect(GameObj):
    def __init__(self, x:int, y:int, w:int, h:int, color:Color, width:int=0, z_index:int=0, active:bool=True, visible:bool=True, offset:bool=True, Global:bool=False):
        super().__init__(Vector2D(x, y), z_index, active, visible, Global)
        self.dim = Vector2D(w, h)
        self.color = color
        self.rect = pygame.Rect((x, y), (w, h))
        self.offset = offset
        self.width = width

    def update(self):
        if self.pos.to_int() != self.rect.topleft: self.rect.topleft = self.pos.to_int()

    def render(self, screen, cam):
        r = self.rect.copy()
        if self.offset: r.topleft = (r.x - cam.x, r.y - cam.y)
        pygame.draw.rect(screen, self.color.color, r, self.width)


class Circle(GameObj):
    def __init__(self,x:int, y:int, r:int, color:Color, width=0, z_index:int=0, active:bool=True, visible:bool=True, offset:bool=True, Global:bool=False):
        super().__init__(Vector2D(x, y), z_index, active, visible, Global)
        self.radius = r
        self.color = color
        self.width = width
        self.offset = offset

    def render(self, screen, cam):
        p = self.pos.copy()
        if self.offset: p -= cam
        pygame.draw.circle(screen, self.color.color, p.to_int(), self.radius, self.width)

class Line(GameObj):
    def __init__(self, x1:int, y1:int, x2:int, y2:int, color:Color, width:int=1, z_index:int=0, active:bool=True, visible:bool=True, offset:bool=True, Global:bool=False):
        super().__init__(Vector2D(x1, y1), z_index, active, visible, Global)
        self.end = Vector2D(x2, y2)
        self.color = color
        self.width = width
        self.offset = offset

    def render(self, screen, cam): 
        s = self.pos.copy()
        e = self.end.copy()
        if self.offset:
            s -= cam
            e -= cam
        pygame.draw.line(screen, self.color.color, s.to_int(), e.to_int(), self.width)
