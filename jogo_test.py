import pygame
from dominio.jogador import Jogador
from dominio.arma import Espada

pygame.init()

screen = pygame.display.set_mode((1000, 700))


running = True

jogador = Jogador()
espada = Espada()
jogador.equipar_arma(espada)

clock = pygame.time.Clock()
FPS = 60
dt = 1 / FPS


while running:
    screen.fill((0, 0, 0))
    clock.tick(FPS)


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    jogador.draw(screen)

    pygame.display.flip() # atualiza a tela com o frame atual

pygame.quit()