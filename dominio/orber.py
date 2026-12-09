import pygame
import math


class OrberXP:

    def __init__(self, valor_xp, x, y, caminho="assets/orbers.png",raio=5):
        """Inicializa um orbe de experiência em uma posição da arena."""

        if valor_xp <= 0:
            raise ValueError("O valor de XP deve ser positivo.")

        if raio <= 0:
            raise ValueError("O raio deve ser positivo.")

        self._valor_xp = valor_xp
        self._x = x
        self._y = y
        self._raio = raio
        self._coletado = False
        self._caminho_imagem = caminho
        self._imagem = None
        
        self.carregar_imagem()
        
    @property
    def valor_xp(self):
        """Retorna a quantidade de experiência concedida pelo orbe."""
        return self._valor_xp

    @property
    def posicao(self):
        """Retorna a posição atual do orbe."""
        return self._x, self._y

    @property
    def raio(self):
        """Retorna o raio usado ao desenhar o orbe."""
        return self._raio

    @property
    def coletado(self):
        """Indica se o orbe já foi coletado."""
        return self._coletado
    
    def verificar_proximidade(self, jogador):
        """Verifica se o jogador está próximo o suficiente para coletar o orbe."""
        jx, jy = jogador.centro
        
        dx = jx  - self._x
        dy = jy - self._y
        
        distancia = math.hypot(dx, dy)
        
        return  distancia <= 25
    
    
    def coletar(self, jogador):
        """Concede experiência ao jogador quando ele alcança o orbe."""

        if self._coletado:
            return False

        if self.verificar_proximidade(jogador):

            jogador.ganhar_experiencia(self._valor_xp)

            self._coletado = True

            return True

        return False
    
    def carregar_imagem(self):
        """Carrega e redimensiona a imagem do orbe, se disponível."""

        if self._caminho_imagem is None:
            return

        try:
            self._imagem = pygame.image.load(
             self._caminho_imagem
            ).convert_alpha()

            self._imagem = pygame.transform.scale(
                self._imagem,
                (32, 32)
            )

        except (FileNotFoundError, pygame.error):
            self._imagem = None

    def desenhar(self, tela):
        """Desenha o orbe ou seu formato alternativo na tela."""
        if self._coletado == True:
            return

        if self._imagem is not None:
            rect = self._imagem.get_rect(center=(int(self._x), int(self._y)))
            tela.blit(self._imagem, rect)

        else:
            pygame.draw.circle(
            tela,
            (50, 255, 100),
            (int(self._x), int(self._y)),
            self._raio
        )

