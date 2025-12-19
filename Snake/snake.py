import pygame
from pygame.locals import *
import sys
class snake:
    def __init__(self,screen,tamaño,velocidad):
        self.x=250
        self.y=200
        self.color=(54, 9, 89)
        self.screen=screen
        self.cuerpo = [(self.x, self.y)]
        self.tamaño = tamaño
        self.velocidad=velocidad
    def draw(self):
        for parte in self.cuerpo:
            pygame.draw.rect(self.screen,self.color,(parte[0], parte[1], self.tamaño, self.tamaño))

    def getrect(self):
        return pygame.Rect(self.x, self.y, self.tamaño, self.tamaño)

    def arriba(self):
        self.y -= self.velocidad
    def abajo(self):
        self.y += self.velocidad
    def izquierda(self):
        self.x -= self.velocidad
    def derecha(self):
        self.x += self.velocidad

    def alargar(self, comer=False):
        self.cuerpo.insert(0, (self.x, self.y))#Agrega al principio del array la posicion
        if not comer:
            self.cuerpo.pop()#Si no come quita el ultimo array

    def reiniciar(self):
        self.x = 250
        self.y = 200
        self.cuerpo = [(self.x, self.y)]

    def colision_cuerpo(self):
        cuenta=0
        for parte in self.cuerpo:
            cuenta+=1
            cabeza = self.cuerpo[0]
            if cabeza == parte and cabeza != parte:
                return True
        return False
