import pygame
from pygame.locals import *
import sys
import manzana
import snake
import time

pygame.init()
screen = pygame.display.set_mode((500,500))
manzana=manzana.manzana(screen,15)
serpiente=snake.snake(screen,15,5)
direccion=""
clock=pygame.time.Clock()
contador=0
final=False
frames = 0

def texto():#Metemos todos los textos que aparecen en la escena
    global final
    font = pygame.font.Font(None, 32)
    font_tittle = pygame.font.Font(None, 75)
    pygame.draw.rect(screen,"red",(10,470,20,20),0,20)
    texto_marcador=font.render(f"{contador}", False, "white")
    texto2_rect = texto_marcador.get_rect()
    texto2_rect.center=(50,480)
    screen.blit(texto_marcador, texto2_rect)
    texto_final=font_tittle.render(f"GAME OVER", True, "white")
    texto3_rect = texto_final.get_rect()
    texto3_rect.center=(250,250)
    if final:#Comprobamos si se ha finalizado para poder imprimir
        screen.blit(texto_final,texto3_rect)

while True:
    screen.fill((9, 89, 15))
    screen.fill((0,0,0),(25,15,445,445))
    screen.fill((88, 184, 46),(30,20,435,435))
    manzana.draw()
    serpiente.draw()
    #print(serpiente.x,serpiente.y)
    for event in pygame.event.get():#Vinculamos los eventos de teclado para darles funcionalidad
        if event.type == QUIT:
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == K_SPACE:
                if final==True:#Comprobamos si esta finalizado que reinicie la partida y el contador y cambie de posicion la manzana
                    final=False
                    serpiente.reiniciar()
                    contador = 0
                    manzana.tp()
            if final==False:
                if event.key == K_w or event.key == K_UP:
                    if direccion!="s":
                        direccion="w"
                if event.key == K_a or event.key == K_LEFT:
                    if direccion != "d":
                        direccion="a"
                if event.key == K_s or event.key == K_DOWN:
                    if direccion != "w":
                        direccion="s"
                if event.key == K_d or event.key == K_RIGHT:
                    if direccion != "a":
                        direccion="d"
    frames += 1
    if not final and frames >= serpiente.velocidad:
        frames = 0
    match direccion:#Hacemos el match para darle la direccion a la serpiente
        case "w":serpiente.arriba()
        case "a":serpiente.izquierda()
        case "s":serpiente.abajo()
        case "d":serpiente.derecha()

    comio = False
    if serpiente.x > 450 or serpiente.x < 30 or serpiente.y < 20 or serpiente.y > 440 or serpiente.colision_cuerpo():#Comprobamos colisiones para ver si a muerto o no
        final=True
        comio=True
        direccion = ""
        #print(serpiente.x, serpiente.y)


    if serpiente.getrect().colliderect(manzana.getrect()):#Comprobacion si ha comido la manzana o no
        manzana.tp()
        comio = True
        contador+=1

    texto()#Mostrar textos
    serpiente.alargar(comer=comio)#Para alargar la serpuente
    clock.tick(60)
    pygame.display.update()
