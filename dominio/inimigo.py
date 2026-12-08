from dominio.entidade import Entidade
import math


class Inimigo(Entidade):
    def __init__(
        self,
        nome,
        vida_maxima,
        velocidade,
        x=0.0,
        y=0.0,
        largura=32,
        altura=32,
        dano=10,
        experiencia_fornecida=10,
        velocidade_ataque=1.0,
        distancia_ataque=35.0
    ):
        """Método construtor da classe Inimigo"""
        super().__init__(nome, vida_maxima, velocidade, x, y, largura, altura)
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
        self._tempo_ataque += dt
        dx = jogador._x - self._x
        dy = jogador._y - self._y

        if math.hypot(dx, dy) > self._distancia_ataque:
            self.mover((dx, dy), dt)

    def atacar(self, jogador):
        """Aplica dano ao jogador quando estiver dentro do alcance e recarregado."""
        jx, jy = jogador.posicao
        dx = jx - self._x
        dy = jy - self._y
        distancia = math.hypot(dx, dy)

        if (
            distancia <= self._distancia_ataque
            and self._tempo_ataque >= self._velocidade_ataque
        ):
            jogador.receber_dano(self._dano)
            self._tempo_ataque = 0.0

    def derrotar(self):
        """Indica que o inimigo foi derrotado e retorna a experiência fornecida."""
        self._vida = 0
        return self._experiencia_fornecida
    
    def aumentar_status(self):
        self._vida_maxima += 1.5
        self._vida += 1.5
        self._dano += 0.5
        self._experiencia_fornecida += 1
        
            

class Esqueleto(Inimigo):
    """Inimigo mais rápido, porém com pouca vida."""

    def __init__(self, x=0.0, y=0.0):
        super().__init__(
            nome="Esqueleto",
            vida_maxima=45,
            velocidade=135.0,
            x=x,
            y=y,
            largura=32,
            altura=32,
            dano=10,
            experiencia_fornecida=15,
            velocidade_ataque=1.1,
            distancia_ataque=35.0,
        )


class Zumbi(Inimigo):
    """Inimigo mais lento e resistente."""

    def __init__(self, x=0.0, y=0.0):
        super().__init__(
            nome="Zumbi",
            vida_maxima=130,
            velocidade=65.0,
            x=x,
            y=y,
            largura=36,
            altura=36,
            dano=15,
            experiencia_fornecida=25,
            velocidade_ataque=1.6,
            distancia_ataque=32.0,
        )


class Vampiro(Inimigo):
    """Inimigo mais rápido e com dano elevado."""

    def __init__(self, x=0.0, y=0.0):
        super().__init__(
            nome="Vampiro",
            vida_maxima=85,
            velocidade=165.0,
            x=x,
            y=y,
            largura=32,
            altura=32,
            dano=25,
            experiencia_fornecida=45,
            velocidade_ataque=0.9,
            distancia_ataque=40.0,
        )