import pygame
from pygame.locals import *
import sys
import random

class manzana:
    def __init__(self,screen,tamaño):
        self.salto=5
        self.tamaño=tamaño
        self.x=random.randrange(50,435,self.salto)
        self.y=random.randrange(30, 435,self.salto)
        self.color=(255,0,0)
        self.screen=screen

    def draw(self):#Dibujamos la manzana
        pygame.draw.rect(self.screen,self.color,(self.x,self.y,self.tamaño,self.tamaño),0,10)
    def getrect(self):#Sacamos el campo de colision
        return pygame.Rect(self.x,self.y,20,20)
    def tp(self):#Para cambiar de sitio la manzana aleatoriamente
        self.x=random.randrange(50,435,self.salto)
        self.y=random.randrange(30, 435,self.salto)
        print(self.x,self.y)