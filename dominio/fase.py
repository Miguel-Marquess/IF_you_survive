class Fase:

    def __init__(self, numero):

        if numero < 1:
            raise ValueError("O número da fase deve ser maior ou igual a 1.")

        self._numero = numero
        self._duracao = 30 + (numero - 1) * 5.0
        self._tempo_decorrido = 0.0
        self._concluida = False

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

    def iniciar(self):
        self._tempo_decorrido = 0.0
        self._concluida = False

    def atualizar(self, dt):

        if dt < 0:
            raise ValueError("O dt não pode ser negativo.")

        if self._concluida:
            return

        self._tempo_decorrido += dt

        if self._tempo_decorrido >= self._duracao:
            self.finalizar()

    def finalizar(self):
        self._concluida = True

    def tempo_restante(self):
        return max(0.0, self._duracao - self._tempo_decorrido)