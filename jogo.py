import pygame

from interface.cenario import Cenario
from dominio.jogador import Jogador
from dominio.arma import Espada, Lanca, Machado, Martelo
from dominio.sistema.gerenciador_fase import GerenciadorFases
from dominio.sistema.gerenciador_inimigo import GerenciadorInimigo
from dominio.sistema.gerenciador_armamento import GerenciadorArmamento
from interface.tela_derrota import TelaDerrota, formatar_tempo
from interface.menu_inicial import MenuInicial

LARGURA_ARENA = 800
ALTURA_ARENA = 600
FPS = 60

COR_TEXTO = (240, 240, 240)

# Estados do jogo
MENU = "menu"
ESCOLHA_ARMA = "escolha_arma"
JOGANDO = "jogando"
DERROTA = "derrota"


class Jogo:

    def __init__(self):
        """Inicializa a janela, telas, recursos e estado inicial do jogo."""
        pygame.init()

        self.tela = pygame.display.set_mode(
            (LARGURA_ARENA, ALTURA_ARENA)
        )

        pygame.display.set_caption("IF You Survive")

        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.Font(None, 28)

        self.fonte_armas = pygame.font.Font(
            "assets/fontes/cinzel.ttf",
            15
        )

        self.menu_inicial = MenuInicial(
            LARGURA_ARENA,
            ALTURA_ARENA
        )

        self.cenario = Cenario(
            "Arena",
            LARGURA_ARENA,
            ALTURA_ARENA,
            "assets/sprites/cenario/arena.png"
        )


        self.tela_derrota = TelaDerrota(
            LARGURA_ARENA,
            ALTURA_ARENA
        )

        self.recorde = 0
        self.rodando = True
        self.estado = MENU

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
            self.gerenciador_inimigos
        )

        self.gerenciador_armamento = GerenciadorArmamento(
            largura_arena=LARGURA_ARENA,
            altura_arena=ALTURA_ARENA,
            tela=self.tela,
            fonte=self.fonte_armas,
            jogador=self.jogador
        )

        # Cria novas armas a cada partida
        self.gerenciador_armamento.armas = [
            Espada(),
            Lanca(),
            Machado(),
            Martelo()
        ]

        # Registra o gerenciador de armamento como ouvinte
        self.gerenciador_fases.registrar_ouvinte(
            self.gerenciador_armamento
        )

        # Solicita a escolha da primeira arma
        self.gerenciador_armamento.receber_aviso(
            self.gerenciador_fases.fase_atual
        )

        self.estado = ESCOLHA_ARMA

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
        """Processa eventos de janela, menu, combate e tela de derrota."""

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                self.rodando = False
                return

            elif self.estado == MENU:

                acao = self.menu_inicial.tratar_evento(evento)

                if acao == "iniciar":
                    self.novo_jogo()

                elif acao == "sair":
                    self.rodando = False
                    return

            elif self.estado == ESCOLHA_ARMA:

                escolheu = self.gerenciador_armamento.tratar_evento(
                    evento
                )

                if escolheu:
                    self.estado = JOGANDO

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
                    return

    def atualizar(self, dt):
        """Atualiza a partida somente enquanto estiver jogando."""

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

        # Verifica se o jogador morreu antes de avançar a fase
        if not self.jogador.esta_vivo():
            self._entrar_em_derrota()
            return

        fase_anterior = self.gerenciador_fases.fase_atual

        self.gerenciador_fases.atualizar(dt)

        if self.gerenciador_fases.fase_atual > fase_anterior:
            self.jogador.curar(self.jogador.vida_maxima)

        # Verifica se uma nova escolha de arma foi solicitada
        if self.gerenciador_armamento.aguardando_escolha:
            self.estado = ESCOLHA_ARMA

    def desenhar(self):
        """Desenha a tela correspondente ao estado atual da partida."""

        if self.estado == MENU:

            self.menu_inicial.desenhar(self.tela)

        elif self.estado == ESCOLHA_ARMA:
            
            self.cenario.desenhar(self.tela)
            self.gerenciador_armamento.desenhar()

        else:

            self.cenario.desenhar(self.tela)
            
            for orbe in self.gerenciador_inimigos.orbes:
                orbe.desenhar(self.tela)

            for inimigo in self.gerenciador_inimigos.inimigos:
                inimigo.desenhar(self.tela)

            self.jogador.draw(self.tela)

            self._desenhar_hud()

            if self.estado == DERROTA:
                self.tela_derrota.desenhar(self.tela)

        pygame.display.flip()

    def _desenhar_hud(self):
        """Desenha na tela as informações atuais da partida."""

        texto = (
            f"Fase {self.gerenciador_fases.fase_atual}   "
            f"Vida {int(self.jogador.vida)}/{int(self.jogador.vida_maxima)}   "
            f"Tempo {formatar_tempo(self.gerenciador_fases.tempo_total_partida)}  "
            f"Nivel{self.jogador.nivel}  "
            f"XP {self.jogador.experiencia}"
            f"/{self.jogador.experiencia_necessaria}"
        )

        self.tela.blit(
            self.fonte.render(texto, True, COR_TEXTO),
            (10, 10)
        )

    def executar(self):
        """Executa o loop principal do jogo até seu encerramento."""

        while self.rodando:

            dt = min(
                self.relogio.tick(FPS) / 1000,
                0.05
            )

            self.processar_eventos()

            if not self.rodando:
                break

            self.atualizar(dt)
            self.desenhar()

        pygame.quit()


def main():
    """Cria uma instância do jogo e inicia sua execução."""
    Jogo().executar()


if __name__ == "__main__":
    main()
