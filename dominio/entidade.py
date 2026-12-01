import math
from abc import ABC, abstractmethod


class Entidade(ABC):
    """Classe base para objetos com posição, movimento e vida na arena."""

    def __init__(
        self, nome, vida_maxima, velocidade, posicao_x, posicao_y, largura, altura
    ):
        """Método construtor da classe"""
        self._nome = nome
        self._vida = vida_maxima
        self._vida_maxima = vida_maxima
        self._velocidade = velocidade
        self._posicao_x = posicao_x
        self._posicao_y = posicao_y
        self._largura = largura
        self._altura = altura

    @abstractmethod
    def mover(self, dx, dy, dt):
        """Atualiza a posição da entidade com base na direção (dx, dy) e no tempo (dt)."""
        magnitude = math.hypot(dx, dy)

        if magnitude > 0:
            dx_normalizado = dx / magnitude
            dy_normalizado = dy / magnitude

            self._posicao_x += dx_normalizado * self._velocidade * dt
            self._posicao_y += dy_normalizado * self._velocidade * dt

    @abstractmethod
    def receber_dano(self, dano):
        """Atualiza a vida, quando a entidade recebe dano"""
        if dano > self._vida:
            self._vida = 0
        else:
            self._vida -= dano

    @abstractmethod
    def esta_vivo(self):
        """Retorna valores booleanos para se a entidade esta viva ou morta"""
        if self._vida > 0:
            return True
        return False

    @abstractmethod
    def restaurar_vida(self, quantidade):
        """Restaura a vida com base na quantidade e também verificando da forma correta"""
        if (quantidade + self._vida) > self._vida_maxima:
            self._vida = self._vida_maxima
        else:
            self._vida += quantidade

    @property
    def nome(self):
        """Retorna o nome da entidade"""
        return self._nome

    @property
    def vida(self):
        """Retorna a quantidade atual de vida da entidade"""
        return self._vida

    @property
    def vida_maxima(self):
        """Retorna o limite máximo de vida da entidade"""
        return self._vida_maxima

    @property
    def velocidade(self):
        """Retorna a velocidade de movimentação da entidade"""
        return self._velocidade

    @property
    def posicao_x(self):
        """Retorna a coordenada x da entidade na arena"""
        return self._posicao_x

    @property
    def posicao_y(self):
        """Retorna a coordenada y da entidade na arena"""
        return self._posicao_y

    @property
    def largura(self):
        """Retorna a largura da entidade utilizada na representação e colisão"""
        return self._largura

    @property
    def altura(self):
        """Retorna a altura da entidade utilizada na representação e colisão"""
        return self._altura
