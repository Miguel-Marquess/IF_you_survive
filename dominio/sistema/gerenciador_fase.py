from dominio.fase import Fase
from abc import abstractmethod, ABC


class GerenciadorFases:

    def __init__(self, gerenciador_inimigos=None):
        """Inicializa o gerenciador com a primeira fase da partida."""

        self._fase_atual = Fase(1)
        self._tempo_total_partida = 0.0
        self._ouvintes_fim_fase = []
        self._gerenciador_inimigos = gerenciador_inimigos

        self._carregar_configuracoes_fase()

    @property
    def fase_atual(self):
        """Retorna o número da fase atual."""
        return self._fase_atual.numero

    @property
    def duracao_fase(self):
        """Retorna a duração da fase atual em segundos."""
        return self._fase_atual.duracao

    @property
    def tempo_decorrido_fase(self):
        """Retorna o tempo transcorrido na fase atual."""
        return self._fase_atual.tempo_decorrido

    @property
    def tempo_total_partida(self):
        """Retorna o tempo total transcorrido na partida."""
        return self._tempo_total_partida

    @property
    def fase_concluida(self):
        """Indica se a fase atual foi concluída."""
        return self._fase_atual.concluida

    @property
    def ouvintes_fim_fase(self):
        """Retorna os objetos registrados para avisos de mudança de fase."""
        return tuple(self._ouvintes_fim_fase)

    def _carregar_configuracoes_fase(self):
        """Responsável por iniciar a fase."""

        self._fase_atual.iniciar()

        if self._gerenciador_inimigos is not None:
            self._gerenciador_inimigos.configurar_fase(
                self._fase_atual.numero
            )

    def avancar_fase(self):
        """Executa a transição automática para a próxima fase."""

        self._fase_atual.finalizar()

        self._fase_atual = Fase(self._fase_atual.numero + 1)

        self._carregar_configuracoes_fase()

        for ouvinte in self._ouvintes_fim_fase:
            ouvinte.receber_aviso(self._fase_atual.numero)

    def tempo_restante_fase(self):
        """Retorna o tempo restante até o fim da fase."""

        return self._fase_atual.tempo_restante()

    def registrar_ouvinte(self, entidade):
        """Registra uma entidade para receber avisos."""

        self._ouvintes_fim_fase.append(entidade)

    def atualizar(self, dt):
        """Atualiza o tempo da partida e verifica a transição de fase."""

        if dt < 0:
            raise ValueError("O dt não pode ser negativo.")

        self._tempo_total_partida += dt

        self._fase_atual.atualizar(dt)

        if self._fase_atual.concluida:
            self.avancar_fase()


class Alertante(ABC):

    @abstractmethod
    def receber_aviso(self, fase):
        """Recebe um aviso de transição para uma nova fase."""
        pass
