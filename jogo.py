import pygame
from dominio.jogador import Jogador
from dominio.sistema.gerenciador_armamento import GerenciadorArmamento
from dominio.sistema.gerenciador_fase import GerenciadorFases
from dominio.arma import Lanca, Martelo, Machado, Espada

pygame.init()
LARGURA_ARENA = 800
ALTURA_ARENA = 600
tela = pygame.display.set_mode((LARGURA_ARENA, ALTURA_ARENA))


lanca = Lanca()
martelo = Martelo()
machado = Machado()
espada = Espada()

def main():
    pygame.display.set_caption("IF You Survive")
    relogio = pygame.time.Clock()

    pygame.font.init()

    fonte_armas = pygame.font.Font(
    'sprites/cinzel.ttf',
    15
    )

    jogador = Jogador(x=LARGURA_ARENA / 2, y=ALTURA_ARENA / 2)
    jogador.equipar_arma(lanca)

    inimigos = []  # ainda tenho que ligar à lista de inimigos do gerenciador de fases
    

    gerenciador_fase = GerenciadorFases(jogador=jogador)
    gerenciador_armamento = GerenciadorArmamento(largura_arena=LARGURA_ARENA, altura_arena=ALTURA_ARENA, tela=tela, fonte=fonte_armas, jogador=jogador)
    gerenciador_armamento.armas = [espada, lanca, machado, martelo]

    gerenciador_fase.registrar_ouvinte(gerenciador_armamento)

    rodando = True
    while rodando:
        dt = relogio.tick(60) / 1000

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                jogador.atacar(inimigos)


        jogador.mover_pelo_teclado(dt, LARGURA_ARENA, ALTURA_ARENA)
        
        tela.fill((30, 30, 30))
        jogador.draw(tela)
        gerenciador_armamento.receber_aviso(1)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()