from dominio.fase import Fase
from abc import ABC, abstractmethod

class GerenciadorFases:

    def __init__(self, jogador, gerenciador_inimigos=None):

        self._jogador = jogador
        self._fase_atual = Fase(1)
        self._tempo_total_partida = 0.0
        self._ouvintes_fim_fase = []
        self._gerenciador_inimigos = gerenciador_inimigos
        
        self._carregar_configuracoes_fase()

        

    @property
    def fase_atual(self):
        return self._fase_atual.numero

    @property
    def duracao_fase(self):
        return self._fase_atual.duracao

    @property
    def tempo_decorrido_fase(self):
        return self._fase_atual.tempo_decorrido

    @property
    def tempo_total_partida(self):
        return self._tempo_total_partida

    @property
    def fase_concluida(self):
        return self._fase_atual.concluida

    @property
    def ouvintes_fim_fase(self):
        return tuple(self._ouvintes_fim_fase)
    
    def _carregar_configuracoes_fase(self):
        """responsavel por inicar a fase"""
        self._fase_atual.iniciar(self._jogador)
        
        """Atualiza duração, cenário e gerenciador de inimigos para a fase atual."""
        self._duracao_fase = self._duracao_base + (self._fase_atual - 1) * 5.0

        if self._cenario is not None:
            self._cenario.atualizar_fase(self._fase_atual)

        if self._gerenciador_inimigos is not None:
            self._gerenciador_inimigos.configurar_fase(self._fase_atual.numero)
            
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
        self._ouvintes_fim_fase.append(entidade)
    
    def atualizar(self, dt):
        """Atualiza o tempo da partida e verifica a transição de fase."""

        if dt < 0:
            raise ValueError("O dt não pode ser negativo.")

        self._tempo_total_partida += dt

        self._fase_atual.atualizar(dt)

        if self._fase_atual.concluida:
            self.avancar_fase()
            self.avancar_fase()

class Alertante(ABC):

    @abstractmethod
    def receber_aviso(self, fase):
        pass
