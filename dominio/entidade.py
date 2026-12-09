import math
import pygame

class Entidade:
    def __init__(self, nome, vida_maxima, velocidade, x=0.0, y=0.0, largura=32, altura=32):
        """Inicializa uma entidade com vida, movimento e dimensões."""
        if vida_maxima <= 0:
            raise ValueError("A vida_maxima deve ser maior que zero.")
        if velocidade < 0:
            raise ValueError("A velocidade não pode ser negativa.")
        if largura <= 0 or altura <= 0:
            raise ValueError("A largura e a altura devem ser maiores que zero.")

        # Atributos protegidos
        self._nome = nome
        self._vida_maxima = vida_maxima
        self._vida = vida_maxima
        self._velocidade = velocidade
        self._x = x
        self._y = y
        self._largura = largura
        self._altura = altura

    # Vida (somente leitura; para alterar use receber_dano() e curar())
    @property
    def vida(self):
        """Retorna a quantidade atual de vida da entidade."""
        return self._vida

    @property
    def vida_maxima(self):
        """Retorna a quantidade máxima de vida da entidade."""
        return self._vida_maxima

    # Posição e geometria
    @property
    def posicao(self):
        """Retorna a posição atual da entidade."""
        return (self._x, self._y)

    @posicao.setter
    def posicao(self, valor):
        """Atualiza a posição da entidade."""
        self._x, self._y = float(valor[0]), float(valor[1])

    @property
    def centro(self):
        """Retorna o ponto central da entidade."""
        return (
            self._x + self._largura / 2,
            self._y + self._altura / 2
        )
    
    @property
    def hitbox(self):
        """Retângulo da entidade, usado pelo sistema de colisões."""
        return pygame.Rect(self._x, self._y, self._largura, self._altura)
    
    # Movimento
    def mover(self, direcao, dt):
        """Move a entidade na direção indicada durante dt segundos."""

        dx, dy = direcao
        tamanho = math.hypot(dx, dy)

        if tamanho == 0 or dt <= 0:
            return

        self._x += (dx / tamanho) * self._velocidade * dt
        self._y += (dy / tamanho) * self._velocidade * dt


    #limita a entidade dentro da arena 
    def limitar_a_arena(self, largura_arena, altura_arena):
        """aqui ele impede que a entidade saia da arena"""
        self._x = max(0, min(self._x, largura_arena - self._largura))
        self._y = max(0, min(self._y, altura_arena - self._altura))

    # Vida
    def receber_dano(self, valor):
        """Reduz a vida sem permitir que ela fique negativa."""

        if valor < 0:
            raise ValueError("O valor do dano não pode ser negativo.")

        dano_aplicado = min(valor, self._vida)
        self._vida -= dano_aplicado

        return dano_aplicado

    def curar(self, valor):
        """Recupera a vida sem ultrapassar a vida máxima."""

        if valor < 0:
            raise ValueError("O valor da cura não pode ser negativo.")

        cura_aplicada = min(valor, self._vida_maxima - self._vida)
        self._vida += cura_aplicada

        return cura_aplicada

    def esta_vivo(self):
        """Indica se a entidade ainda possui vida."""
        return self._vida > 0

    def __repr__(self):
        """Retorna uma representação textual resumida da entidade."""
        return (
            f"{type(self).__name__}(nome={self._nome!r}, "
            f"vida={self._vida}/{self._vida_maxima}, "
            f"posicao=({self._x:.1f}, {self._y:.1f}))"
        )

    def desenhar_barra_vida(self, tela):
        """Desenha na tela a barra de vida da entidade."""

        tamanho_maximo_barra = 50
    
        # desenha a barra completa
        hitbox_barra = pygame.rect.Rect(0, 0, tamanho_maximo_barra, 5)
        hitbox_barra.midbottom = (self.hitbox.centerx, self.hitbox.top - 2)
        pygame.draw.rect(tela, (255, 255, 255), hitbox_barra, border_radius=15)

        # tamanho uniforme de barra
        tamanho_atual = int(tamanho_maximo_barra * (self.vida / self.vida_maxima))

        # desenha a que representa a vida atual
        hitbox_vida = pygame.rect.Rect(0, 0, tamanho_atual, 5)
        hitbox_vida.topleft = (hitbox_barra.x, hitbox_barra.y)
        pygame.draw.rect(tela, (255, 0, 0), hitbox_vida, border_radius=15)
