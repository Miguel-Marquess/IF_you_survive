import pygame
from dominio.jogador import Jogador
from dominio.arma import Espada, Lanca

pygame.init()

screen = pygame.display.set_mode((1000, 700))


running = True

jogador = Jogador(x=1000/2, y=700/2)
espada = Espada()
lanca = Lanca()
jogador.equipar_arma(lanca)

clock = pygame.time.Clock()
FPS = 60
dt = 1 / FPS

LARGURA_ARENA = 800
ALTURA_ARENA = 600


while running:
    screen.fill((0, 0, 0))
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    jogador.mover_pelo_teclado(dt, LARGURA_ARENA, ALTURA_ARENA)
    jogador.draw(screen)

    pygame.display.flip() # atualiza a tela com o frame atual

pygame.quit()