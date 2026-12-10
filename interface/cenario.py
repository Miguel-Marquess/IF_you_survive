import pygame

class Cenario:
    def __init__(self,nome, largura, altura, caminho_imagem, cor_fundo=(30,30,30)):
        """Adicionando método construtor"""
        if largura <= 0 or altura <= 0:
            raise ValueError("As dimensões devem ser maior que ZERO!")
        
        self._nome = nome
        self._largura = largura
        self._altura = altura
        self._caminho_imagem = caminho_imagem
        self._cor_fundo = cor_fundo
        self._imagem = None
        self.carregar_imagem()

    @property
    def nome(self):
        """Retorna o nome do cenário."""
        return self._nome

    @property
    def largura(self):
        """Retorna a largura do cenário."""
        return self._largura

    @property
    def altura(self):
        """Retorna a altura do cenário."""
        return self._altura

    @property
    def caminho_imagem(self):
        """Retorna o caminho da imagem do cenário."""
        return self._caminho_imagem

    @property
    def cor_fundo(self):
        """Retorna a cor de fundo usada como fallback."""
        return self._cor_fundo

    @property
    def imagem(self):
        """Retorna a imagem carregada do cenário."""
        return self._imagem
    
    def carregar_imagem(self):
        """Carrega e redimensiona a imagem no cenárii"""
        
        try:
            self._imagem = pygame.image.load(self._caminho_imagem).convert()
            
            self._imagem = pygame.transform.scale(self._imagem, (self._largura, self._altura))
        except (FileNotFoundError, pygame.error):
            self._imagem = None
            
    def desenhar(self, tela):
    
        """Desenha o cenário na tela."""

        if self._imagem is not None:
            tela.blit(self._imagem, (0, 0))
        else:
            tela.fill(self._cor_fundo)
