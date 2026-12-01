import math

class Entidade:
    def __init__(self, nome, vida_maxima, velocidade, x=0.0, y=0.0, largura = 32, altura = 32):
        if vida_maxima <= 0:
            raise ValueError("A vida_maxima deve ser maior que zero.")
        if velocidade < 0:
            raise ValueError("A velocidade não pode ser negativa")
        if largura <= 0 or altura <= 0:
            raise ValueError("A largura e a altura devem ser maiores que zero.")
       
       
        self.nome = nome
        self.vida_maxima = vida_maxima
        self.vida = vida_maxima
        self.velocidade = velocidade
        self.x = x
        self.y = y
        self.largura = largura
        self.altura = altura

        # aqui é onde eu defini posição e geometria 
    @property
    def posicao(self):
        return (self.x, self.y)

    @posicao.setter
    def posicao(self, valor):
        self.x, self.y = float(valor[0]), float(valor[1])

    @property
    def centro(self):
        return (self.x + self.largura / 2, self.y + self.altura / 2)

    @property
    def rect(self):
        return (self.x, self.y, self.largura, self.altura)

#aqui vai ficar a implementação do movimento
    def mover(self, direcao, dt):
        """Move a entidade na direção (dx, dy) durante dt segundos a direção
          é normalizada então andar na diagonal não é mais rápido que andar reto  """
  
        dx, dy = direcao 
        tamanho = math.hypot(dx, dy)
        if tamanho == 0 or dt <= 0:
            return  # Não há movimento se a direção for zero ou dt for não positivo
        self.x += (dx / tamanho) * self.velocidade * dt
        self.y += (dy / tamanho) * self.velocidade * dt

#aqui fica as implementaçoes da vida
    def receber_dano(self, valor):
        """reduz a vida de acordo com o valor do dano recebido só que nao pode ficar negativo"""
        if valor < 0:
            raise ValueError("o valor do dano não pode ser negativo")
        dano_aplicado = min(valor, self.vida)
        self.vida -= dano_aplicado
        return dano_aplicado

    def curar(self, valor):
        """aumenta a vida de acordo com o valor da cura só que nao pode exceder a vida_maxima"""
        if valor < 0:
            raise ValueError("o valor da cura não pode ser negativo")
        cura_aplicada = min(valor, self.vida_maxima - self.vida)
        self.vida += cura_aplicada
        return cura_aplicada

    def esta_vivo(self):
        return self.vida > 0

    def __repr__(self):
        return (f"{type(self).__name__}(nome={self.nome!r}, "
                f"vida={self.vida}/{self.vida_maxima}, "
                f"posicao=({self.x:.1f}, {self.y:.1f}))")
