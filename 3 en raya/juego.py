import pygame
from pygame.locals import *
import sys
from casillas import casillas
turno=False #False X true O
Final=False
clock = pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((500,400))
#Matriz para controlar la tabla
cuadros = [
    [casillas(screen,100,40,40,1),casillas(screen,100,150,40,2),casillas(screen,100,260,40,3)],
    [casillas(screen,100,40,150,4),casillas(screen,100,150,150,5),casillas(screen,100,260,150,6)],
    [casillas(screen,100,40,260,7),casillas(screen,100,150,260,8),casillas(screen,100,260,260,9)]
]


def check():#Revision de ganadores
    #Horizontal
    for fila in cuadros:
        O = X = 0
        for casilla in fila:
            if casilla.valor == "O":
                O += 1
            elif casilla.valor == "X":
                X += 1
        if O == 3 or X == 3:
            ganador(False)
            return

    #Vertical
    for col in range(3):
        O = X = 0
        for fila in range(3):
            if cuadros[fila][col].valor == "O":
                O += 1
            elif cuadros[fila][col].valor == "X":
                X += 1
        if O == 3 or X == 3:
            ganador(False)
            return

    #Diagonal1
    O = X = 0
    for i in range(3):
        if cuadros[i][i].valor == "O":
            O += 1
        elif cuadros[i][i].valor == "X":
            X += 1
    if O == 3 or X == 3:
        ganador(False)
        return

    # Diagonal 2
    O = X = 0
    for i in range(3):
        if cuadros[i][2 - i].valor == "O":
            O += 1
        elif cuadros[i][2 - i].valor == "X":
            X += 1
    if O == 3 or X == 3:
        ganador(False)
        return

    # Si estan complto y no cumpleninguna anterior q salte empate
    for fila in cuadros:
        for casilla in fila:
            if casilla.valor == "":
                return
    ganador(True)



def ganador(empate):#Recivimos si hay ganador o empate
    global turno,Final
    Final = True
    font = pygame.font.SysFont(None, 70)
    if empate:#Comprovamos si es true o no
        texto_surface = font.render(f"Empate", False, (255, 255, 255))
    else:
        if turno:
            jugador="X"
        else:
            jugador="O"
        texto_surface = font.render(f"Ganador {jugador}", False, (255,255,255))
        if Final:#Para dibujar el ganador en la pantalla final
            texto_rect = texto_surface.get_rect()
            texto_rect.center=(250,200)
            screen.fill((0,0,0))
            screen.blit(texto_surface, texto_rect)
def reiniciar():#Restablecemos los valores del principio
    global turno, Final
    turno = False
    Final = False
    for fila in cuadros:
        for casilla in fila:
            casilla.valor = ""

def marcador():#Para ver los turnos en pantalla dibujados
    font=pygame.font.SysFont(None,50)
    if turno:
        jugador = "X"
    else:
        jugador = "O"
    texto=font.render(f"Turno", False, (255,255,255))
    texto1 = font.render(f"{jugador}", False, (255, 255, 255))
    texto_rect = texto.get_rect()
    texto_rect1 = texto1.get_rect()
    texto_rect.center = (430, 150)
    texto_rect1.center=(430,190)
    screen.blit(texto, texto_rect)
    screen.blit(texto1,texto_rect1)
def turnos():#Cambio de turnos
    global turno,Final
    turno = not turno

while True:
    if not Final:
        screen.fill((0,0,0))
        for fila in cuadros:#Dibujamos
            for cuadro in fila:
                cuadro.draw()
        marcador()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:#Cerrar la ventana
                raise SystemExit
            if event.type == pygame.KEYDOWN:#Para reiniciar
                if event.key == pygame.K_ESCAPE and Final==True:
                    reiniciar()
            elif event.type == pygame.MOUSEBUTTONDOWN:#Para atender los eventos de click
                if event.button == 1:
                    for fila in cuadros:
                        for cuadro in fila:
                            if cuadro.rect.collidepoint(event.pos):
                              if cuadro.valor=="":#Comprobacion de que este libre
                               if turno:#Dependiendo del turno nos dara O o X depues se comprobara si hay ganador y cambiaresmos de turnos
                                   cuadro.valor="X"
                                   check()
                                   turnos()
                               else:
                                   cuadro.valor="O"
                                   check()
                                   turnos()
                    print(turno)

    pygame.display.flip()
    clock.tick(60)
