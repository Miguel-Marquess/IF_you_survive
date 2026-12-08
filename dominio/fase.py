import random
from dominio.arma import Espada, Martelo, Lanca, Machado


class Fase:

    def __init__(self, numero):

        if numero < 1:
            raise ValueError("O número da fase deve ser maior ou igual a 1.")

        self._numero = numero
        self._duracao = 30 + (numero - 1) * 5.0
        self._tempo_decorrido = 0.0
        self._concluida = False

        self._armas_permitidas = [Espada, Martelo, Lanca, Machado]
        self._arma = None
        
    @property
    def numero(self):
        return self._numero

    @property
    def duracao(self):
        return self._duracao

    @property
    def tempo_decorrido(self):
        return self._tempo_decorrido

    @property
    def concluida(self):
        return self._concluida

    @property
    def arma(self):
        return self._arma
    
    def definir_arma(self, jogador):
        tipo = random.choice(self._armas_permitidas)
        self._arma = tipo()
        jogador.equipar_arma(self._arma)
        
    def iniciar(self, jogador):
        self._tempo_decorrido = 0.0
        self._concluida = False
        if self._numero == 1:
            self.definir_arma(jogador)
        
    def atualizar(self, dt):
        if dt < 0:
            raise ValueError("O dt não pode ser negativo")
        
        if self._concluida:
            return
        
        self._tempo_decorrido += dt
        
        if self._tempo_decorrido >= self._duracao:
            self.finalizar()
        
    def finalizar(self):
        """Marca a fase como concluída."""
        self._concluida = True
        
    def tempo_restante(self):
        """Retorna o tempo restante da fase."""
        return max(0.0, self._duracao - self._tempo_decorrido)