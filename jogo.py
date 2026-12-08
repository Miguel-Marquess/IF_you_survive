import pygame
from dominio.jogador import Jogador
from dominio.arma import Lanca

LARGURA_ARENA = 800
ALTURA_ARENA = 600

lanca = Lanca()

def main():
    pygame.init()
    tela = pygame.display.set_mode((LARGURA_ARENA, ALTURA_ARENA))
    pygame.display.set_caption("IF You Survive")
    relogio = pygame.time.Clock()

    jogador = Jogador(x=LARGURA_ARENA / 2, y=ALTURA_ARENA / 2)
    jogador.equipar_arma(lanca)

    inimigos = []  # ainda tenho que ligar à lista de inimigos do gerenciador de fases
    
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
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()