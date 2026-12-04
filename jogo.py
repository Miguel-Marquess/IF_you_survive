import pygame
from dominio.jogador import Jogador

LARGURA_ARENA = 800
ALTURA_ARENA = 600

def main():
    pygame.init()
    tela = pygame.display.set_mode((LARGURA_ARENA, ALTURA_ARENA))
    pygame.display.set_caption("IF You Survive")
    relogio = pygame.time.Clock()

    jogador = Jogador(x=LARGURA_ARENA / 2, y=ALTURA_ARENA / 2)

    rodando = True
    while rodando:
        dt = relogio.tick(60) / 1000

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

        jogador.mover_pelo_teclado(dt, LARGURA_ARENA, ALTURA_ARENA)
        
        tela.fill((30, 30, 30))
        pygame.draw.rect(tela, (0, 200, 80), jogador.rect)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()