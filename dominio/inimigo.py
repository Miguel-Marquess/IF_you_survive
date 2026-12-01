from entidade import Entidade
import math


class Inimigo(Entidade):
    def __init__(
        self,
        nome,
        vida_maxima,
        velocidade,
        posicao_x,
        posicao_y,
        largura,
        altura,
        dano,
        experiencia_fornecida,
        velocidade_ataque,
        distancia_ataque,
    ):
        """Método construtor da classe Inimigo"""
        super().__init__(
            nome, vida_maxima, velocidade, posicao_x, posicao_y, largura, altura
        )
        self._dano = dano
        self._experiencia_fornecida = experiencia_fornecida
        self._velocidade_ataque = velocidade_ataque
        self._distancia_ataque = distancia_ataque
        self._tempo_ataque = 0.0

    @property
    def dano(self):
        """Retorna a quantidade de dano causado ao jogador"""
        return self._dano

    @property
    def experiencia_fornecida(self):
        """Retorna a quantidade de XP concedida ao ser derrotado"""
        return self._experiencia_fornecida

    @property
    def velocidade_ataque(self):
        """Retorna o intervalo entre ataques"""
        return self._velocidade_ataque

    @property
    def distancia_ataque(self):
        """Retorna a distância necessária para atacar"""
        return self._distancia_ataque

    @property
    def tempo_ataque(self):
        """Retorna o controle do tempo desde o último ataque"""
        return self._tempo_ataque

    def perseguir_jogador(self, jogador, dt):
        """Algoritmo para o inimigo perseguir o jogador"""
        self.tempo_ataque += dt
        dx = jogador.posicao_x - self.posicao_x
        dy = jogador.posicao_y - self.posicao_y

        self.mover(dx, dy, dt)

    def atacar(self, jogador):
        """Aplica dano ao jogador quando estiver dentro do alcance e recarregado."""

        dx = jogador.posicao_x - self.posicao_x
        dy = jogador.posicao_y - self.posicao_y
        distancia = math.hypot(dx, dy)
        if distancia <= self.distancia_ataque and self.tempo_ataque >= self.velocidade_ataque:
            jogador.receber_dano(self.dano)
            self.tempo_ataque = 0.0
            
    def derrotar(self):
        """Indica que o inimigo foi derrotado e retorna a experiência fornecida."""
        self.vida = 0
        return self.experiencia_fornecida
            


class Esqueleto(Inimigo):
    pass


class Zumbi(Inimigo):
    pass


class Vampiro(Inimigo):
    pass
