import pygame
from dominio.jogador import Jogador
from dominio.arma import Espada, Lanca, Machado, Martelo
from dominio.sistema.gerenciador_armamento import GerenciadorArmamento

pygame.init()

screen = pygame.display.set_mode((1000, 700))
pygame.display.set_caption("Teste de Ataque")

running = True

jogador = Jogador(x=400, y=300)
jogador.equipar_arma(Lanca())

running = True

jogador = Jogador(x=1000/2, y=700/2)
espada = Espada()
lanca = Lanca()
machado = Machado()
martelo = Martelo()
jogador.equipar_arma(lanca)


clock = pygame.time.Clock()

LARGURA_ARENA = 800
ALTURA_ARENA = 600



while running:
    screen.fill((0, 0, 0))
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            atingidos = jogador.atacar([])
            print("Ataque executado. Inimigos atingidos:", len(atingidos))

    
    jogador.mover_pelo_teclado(dt, LARGURA_ARENA, ALTURA_ARENA)
    jogador.draw(screen)

    pygame.display.flip()

pygame.quit()