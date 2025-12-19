import pygame
from pygame.locals import *
import sys


class casillas:
    def __init__(self,screen,tamaño,x,y,nombre):
        self.screen=screen
        self.tamaño=tamaño
        self.color=(255,255,255)
        self.rect = pygame.Rect(x, y, tamaño, tamaño)
        self.valor=""
        self.espX=x
        self.espY=y
        self.nombre=nombre
    def draw(self):#Dibujamos y dependiendo del valor que le damos pinta una X o una O
        pygame.draw.rect(self.screen, self.color, self.rect)
        if self.valor=="X":
            pygame.draw.line(self.screen, (0, 0, 0), self.rect.topleft, self.rect.bottomright, 10)
            pygame.draw.line(self.screen, (0, 0, 0), self.rect.topright, self.rect.bottomleft, 10)
        if self.valor=="O":
            pygame.draw.circle(self.screen, (0, 0, 0), self.rect.center, self.rect.width // 2 - 10, 10)