import pygame

from dominio.cenario import Cenario
from dominio.jogador import Jogador
from dominio.sistema.gerenciador_fase import GerenciadorFases
from dominio.sistema.gerenciador_inimigo import GerenciadorInimigo
from menu_inicial import MenuInicial
from tela_derrota import TelaDerrota, formatar_tempo

LARGURA_ARENA = 800
ALTURA_ARENA = 600
FPS = 60

COR_TEXTO = (240, 240, 240)

# Estados do jogo
MENU = "menu"
JOGANDO = "jogando"
DERROTA = "derrota"


class Jogo:

    def __init__(self):
        pygame.init()

        self.tela = pygame.display.set_mode(
            (LARGURA_ARENA, ALTURA_ARENA)
        )

        pygame.display.set_caption("IF You Survive")

        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.Font(None, 28)

        self.cenario = Cenario(
            "Arena",
            LARGURA_ARENA,
            ALTURA_ARENA,
            "sprites/cenario/arena.png"
        )

        self.menu = MenuInicial(
            LARGURA_ARENA,
            ALTURA_ARENA
        )

        self.tela_derrota = TelaDerrota(
            LARGURA_ARENA,
            ALTURA_ARENA
        )

        self.recorde = 0
        self.rodando = True

        self.novo_jogo()
        self.estado = MENU  # o jogo abre no menu inicial

    def novo_jogo(self):
        """Começa uma partida do zero."""

        self.jogador = Jogador(
            x=LARGURA_ARENA / 2,
            y=ALTURA_ARENA / 2,
            recorde=self.recorde
        )

        self.gerenciador_inimigos = GerenciadorInimigo(
            LARGURA_ARENA,
            ALTURA_ARENA
        )

        self.gerenciador_fases = GerenciadorFases(
            self.jogador,
            self.gerenciador_inimigos
        )

        self.estado = JOGANDO

    def _entrar_em_derrota(self):
        """Congela a partida e prepara a tela de derrota."""

        fase = self.gerenciador_fases.fase_atual

        self.jogador.registrar_morte(fase)
        self.recorde = self.jogador.recorde

        self.tela_derrota.definir_resultado(
            self.gerenciador_fases.tempo_total_partida,
            fase,
            self.recorde
        )

        self.estado = DERROTA

    def processar_eventos(self):

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                self.rodando = False

            elif self.estado == MENU:

                acao = self.menu.tratar_evento(evento)

                if acao == "iniciar":
                    self.novo_jogo()

                elif acao == "sair":
                    self.rodando = False

            elif self.estado == JOGANDO:

                if (
                    evento.type == pygame.KEYDOWN
                    and evento.key == pygame.K_SPACE
                ):

                    self.jogador.atacar(
                        self.gerenciador_inimigos.inimigos
                    )

                    self.gerenciador_inimigos.remover_derrotados()

            elif self.estado == DERROTA:

                acao = self.tela_derrota.tratar_evento(evento)

                if acao == TelaDerrota.REINICIAR:
                    self.novo_jogo()

                elif acao == TelaDerrota.SAIR:
                    self.rodando = False

    def atualizar(self, dt):

        if self.estado != JOGANDO:
            return

        self.jogador.mover_pelo_teclado(
            dt,
            LARGURA_ARENA,
            ALTURA_ARENA
        )

        self.jogador.atualizar(dt)

        self.gerenciador_inimigos.atualizar(
            self.jogador,
            dt
        )

        self.gerenciador_fases.atualizar(dt)

        if not self.jogador.esta_vivo():
            self._entrar_em_derrota()

    def desenhar(self):

        if self.estado == MENU:
            self.menu.desenhar(self.tela)
            pygame.display.flip()
            return

        self.cenario.desenhar(self.tela)

        # Desenha os sprites dos inimigos
        for inimigo in self.gerenciador_inimigos.inimigos:
            inimigo.desenhar(self.tela)

        self.jogador.draw(self.tela)

        self._desenhar_hud()

        if self.estado == DERROTA:
            self.tela_derrota.desenhar(self.tela)

        pygame.display.flip()

    def _desenhar_hud(self):

        texto = (
            f"Fase {self.gerenciador_fases.fase_atual}   "
            f"Vida {int(self.jogador.vida)}/{int(self.jogador.vida_maxima)}   "
            f"Tempo {formatar_tempo(self.gerenciador_fases.tempo_total_partida)}"
        )

        self.tela.blit(
            self.fonte.render(texto, True, COR_TEXTO),
            (10, 10)
        )

    def executar(self):

        while self.rodando:

            dt = min(
                self.relogio.tick(FPS) / 1000,
                0.05
            )

            self.processar_eventos()
            self.atualizar(dt)
            self.desenhar()

        pygame.quit()


def main():
    Jogo().executar()


if __name__ == "__main__":
    main()
