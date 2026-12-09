class Fase:

    def __init__(self, numero):
        """Inicializa uma fase com seu número e duração progressiva."""

        if numero < 1:
            raise ValueError("O número da fase deve ser maior ou igual a 1.")

        self._numero = numero
        self._duracao = 30 + (numero - 1) * 5.0
        self._tempo_decorrido = 0.0
        self._concluida = False

    @property
    def numero(self):
        """Retorna o número da fase."""
        return self._numero

    @property
    def duracao(self):
        """Retorna a duração total da fase em segundos."""
        return self._duracao

    @property
    def tempo_decorrido(self):
        """Retorna o tempo já transcorrido na fase."""
        return self._tempo_decorrido

    @property
    def concluida(self):
        """Indica se a fase foi concluída."""
        return self._concluida

    def iniciar(self):
        """Reinicia o cronômetro e o estado de conclusão da fase."""
        self._tempo_decorrido = 0.0
        self._concluida = False

    def atualizar(self, dt):
        """Avança o cronômetro da fase e finaliza quando o tempo termina."""

        if dt < 0:
            raise ValueError("O dt não pode ser negativo.")

        if self._concluida:
            return

        self._tempo_decorrido += dt

        if self._tempo_decorrido >= self._duracao:
            self.finalizar()

    def finalizar(self):
        """Marca a fase como concluída."""
        self._concluida = True

    def tempo_restante(self):
        """Retorna quantos segundos faltam para concluir a fase."""
        return max(0.0, self._duracao - self._tempo_decorrido)
