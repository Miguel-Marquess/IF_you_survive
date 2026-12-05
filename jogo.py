import pygame

from dominio.jogador import Jogador

LARGURA_ARENA = 800
ALTURA_ARENA = 600
FPS = 60

COR_FUNDO = (30, 30, 30)
COR_JOGADOR = (0, 200, 80)
COR_INIMIGO = (200, 40, 40)
COR_TEXTO = (240, 240, 240)

# Estados do jogo
JOGANDO = "jogando"
GAME_OVER = "game_over"


class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA_ARENA, ALTURA_ARENA))
        pygame.display.set_caption("IF You Survive")
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.SysFont(None, 28)
        self.fonte_grande = pygame.font.SysFont(None, 64)

        self.rodando = True
        self.estado = JOGANDO
        self.fase = 1
        self.novo_jogo()

    # Estado do jogo
    def novo_jogo(self):
        """Cria (ou recria) jogador e gerenciadores. Usado no início e no reinício."""
        self.estado = JOGANDO
        self.fase = 1
        self.jogador = Jogador(x=LARGURA_ARENA / 2, y=ALTURA_ARENA / 2)
        self.inimigos = []

    # Eventos
    def processar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.rodando = False
                elif self.estado == JOGANDO and evento.key == pygame.K_SPACE:
                    self._ataque_do_jogador()
                elif self.estado == GAME_OVER and evento.key == pygame.K_r:
                    self.novo_jogo()

    def _ataque_do_jogador(self):
        atacar = getattr(self.jogador, "atacar", None)
        if callable(atacar):
            atacar(self.inimigos)

    # Atualização
    def atualizar(self, dt):
        if self.estado != JOGANDO:
            return

        self.jogador.mover_pelo_teclado(dt, LARGURA_ARENA, ALTURA_ARENA)

        for inimigo in self.inimigos:
            inimigo.atualizar(dt, self.jogador)

        self._tratar_colisoes()
        self._atualizar_progressao()

        if not getattr(self.jogador, "vivo", True):
            self.estado = GAME_OVER

    def _tratar_colisoes(self):
        # TODO: dano jogador com inimigos, golpes da arma, coleta de OrberXP.
        pass

    def _atualizar_progressao(self):
        # Remove inimigos mortos; quando a horda acabar, a fase avança.
        antes = len(self.inimigos)
        self.inimigos = [i for i in self.inimigos if getattr(i, "vivo", True)]
        if antes and not self.inimigos:
            self.fase += 1
            # TODO: pedir a próxima horda ao gerenciador de fases.

    # Desenh-
    def desenhar(self):
        self.tela.fill(COR_FUNDO)  #cenário (arena)

        pygame.draw.rect(self.tela, COR_JOGADOR, self.jogador.rect)
        for inimigo in self.inimigos:
            if hasattr(inimigo, "desenhar"):
                inimigo.desenhar(self.tela)
            else:
                pygame.draw.rect(self.tela, COR_INIMIGO, inimigo.rect)

        self._desenhar_hud()
        if self.estado == GAME_OVER:
            self._desenhar_game_over()

        pygame.display.flip()

    def _desenhar_hud(self):
        linhas = [f"Fase: {self.fase}"]
        vida = getattr(self.jogador, "vida", None)
        if vida is not None:
            linhas.append(f"Vida: {vida}")
        for i, texto in enumerate(linhas):
            img = self.fonte.render(texto, True, COR_TEXTO)
            self.tela.blit(img, (10, 10 + i * 26))

    def _desenhar_game_over(self):
        veu = pygame.Surface((LARGURA_ARENA, ALTURA_ARENA), pygame.SRCALPHA)
        veu.fill((0, 0, 0, 160))
        self.tela.blit(veu, (0, 0))
        titulo = self.fonte_grande.render("GAME OVER", True, COR_TEXTO)
        dica = self.fonte.render("R: reiniciar   ESC: sair", True, COR_TEXTO)
        self.tela.blit(titulo, titulo.get_rect(center=(LARGURA_ARENA / 2, ALTURA_ARENA / 2 - 20)))
        self.tela.blit(dica, dica.get_rect(center=(LARGURA_ARENA / 2, ALTURA_ARENA / 2 + 30)))

    # Loop principal
    def executar(self, max_frames=None):
        """Roda o loop max_frames"""
        frames = 0
        while self.rodando:
            dt = self.relogio.tick(FPS) / 1000
            dt = min(dt, 0.05)  # evita saltos grandes se a janela travar/arrastar

            self.processar_eventos()
            self.atualizar(dt)
            self.desenhar()

            frames += 1
            if max_frames is not None and frames >= max_frames:
                break

        pygame.quit()


def main():
    Jogo().executar()

if __name__ == "__main__":
    main()