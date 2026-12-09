
from abc import ABC, abstractmethod
from exceptions.armas_exceptions import Cooldown
import abc
from datetime import datetime
from random import randint

import pygame

from dominio.entidade import Entidade
from exceptions.armas_exceptions import Cooldown


class Melhoravel(ABC):

    @abstractmethod
    def valores_melhoria(self):
        """Retorna os valores de melhoria oferecidos pela arma."""
        pass

class ArmaCorpoACorpo(Melhoravel):
    def __init__(self, nome: str, dano: int, alcance: int, tempo_recarga: float, taxa_critico: float, chance_critico: int, image) -> None:
        """Inicializa uma arma corpo a corpo e seus atributos de combate."""
        if dano <= 0:
            raise ValueError('O dano não pode ser menor que 0.')
        if taxa_critico > 2:
            raise ValueError('A taxa de critico não pode ser tão alta.')

        self.__nome = nome
        self.__dano = dano
        self.__alcance = alcance
        self.__tempo_recarga = tempo_recarga
        self.__ultimo_ataque: datetime = datetime.min
        self.__taxa_critico = taxa_critico  # deve ser um valor entre 1 e 2
        self.__chance_critico = chance_critico
        self.__nivel = 1
        self.__direcao_arma = (0.0, 0.0)
        self.__nivel_maximo = 15 
        self.__image = pygame.transform.scale(image, (int(image.get_width() * 0.05), int(image.get_height() * 0.05)))
        self._equipada = False



    @property
    def nome(self):
        """Retorna o nome da arma."""
        return self.__nome

    @property
    def nivel_maximo(self):
        """Indica se a arma atingiu o nível máximo."""
        return True if self.__nivel_maximo == self.nivel else False
    
    def __implementar_nivel_maximo(self, value):
        """Define internamente o nível máximo da arma."""
        self.__nivel_maximo = value

    @property
    def direcao_arma(self):
        """Retorna a direção atual associada à arma."""
        return self.__direcao_arma

    @property
    def ultimo_ataque(self):
        """Retorna o instante do último ataque realizado."""
        return self.__ultimo_ataque

    @ultimo_ataque.setter
    def ultimo_ataque(self, value: datetime):
        """Atualiza o instante do último ataque realizado."""
        self.__ultimo_ataque = value

    @property
    def dano(self):
        """Retorna o dano base causado pela arma."""
        return self.__dano

    @property
    def alcance(self):
        """Retorna o alcance do ataque da arma."""
        return self.__alcance

    @property
    def image(self):
        """Retorna a imagem redimensionada da arma."""
        return self.__image

    @property
    def tempo_recarga(self):
        """Retorna o tempo necessário entre ataques."""
        return self.__tempo_recarga

    @property
    def taxa_critico(self):
        """Retorna o multiplicador aplicado em ataques críticos."""
        return self.__taxa_critico

    @property
    def nivel(self):
        """Retorna o nível atual da arma."""
        return self.__nivel

    def __aumentar_nivel(self):
        """Aumenta internamente o nível da arma em uma unidade."""
        self.__nivel += 1

    def area_ataque(self, direcao, hitbox_jogador):
        """Retorna o Rect da região de ataque, à frente do jogador, com o comprimento igual ao alcance da arma."""
        dx, dy = direcao
        if dx < 0:
            area = pygame.Rect(0, 0, self.alcance, hitbox_jogador.height)
            area.right = hitbox_jogador.left
            area.centery = hitbox_jogador.centery
        elif dy > 0:
            area = pygame.Rect(0, 0, self.alcance, hitbox_jogador.height)
            area.top = hitbox_jogador.bottom
            area.centerx = hitbox_jogador.centerx
        elif dx > 0:
            area = pygame.Rect(0, 0, self.alcance, hitbox_jogador.height)
            area.left = hitbox_jogador.right
            area.centery = hitbox_jogador.centery
        else:
            area = pygame.Rect(0, 0, self.alcance, hitbox_jogador.height)
            area.bottom = hitbox_jogador.top
            area.centerx = hitbox_jogador.centerx
        return area

    def pode_atacar(self):
        """Indica se o tempo de recarga já terminou."""
        return (datetime.now() - self.ultimo_ataque).total_seconds() >= self.tempo_recarga

    def atacar(self, inimigos: list[Entidade], dano_jogador=0):
        """
            Função utilizada para quando um personagem precisar realizar um ataque, seja calculado o dano da arma e se sera possivel realizar o ataque ou não.
        """
        if not self.pode_atacar():
            raise Cooldown()

        dano = (self.__calcular_critico() * self.dano) + dano_jogador
        for inimigo in inimigos:
            inimigo.receber_dano(dano)

        self.ultimo_ataque = datetime.now()

    def __calcular_critico(self):
        '''
            Função que faz um sorteio entre um numero aleatorio e a chance de critico, e se satisfazer, retorna a taxa de critico, se não, 1.
        '''
        if randint(0, 100) <= (self.__chance_critico):
            return self.taxa_critico
        return 1

    def melhorar(
            self, dano: int = 0, alcance: int = 0,
            diminuir_tempo_recarga: float = 0, aumentar_critico: float = 0, aumentar_chance_critico: int = 0) -> None:
        '''
            Função que sobe o nivel da arma.
        '''
        if not self.nivel_maximo:
            self.__dano += dano
            self.__alcance += alcance
            self.__tempo_recarga -= diminuir_tempo_recarga
            self.__chance_critico += aumentar_chance_critico
            self.__taxa_critico += aumentar_critico

            self.__aumentar_nivel()

    def info_arma(self):
        """Retorna os atributos atuais da arma para exibição."""
        return {
            'dano': self.dano,
            'taxa de critico': f'{self.taxa_critico:.2f}',
            'alcance': self.alcance,
            'cooldown': f'{self.tempo_recarga:.2f}'
        }

    def info_melhora(self):
        """Retorna os valores da próxima melhoria da arma para exibição."""
        melhorias = self.valores_melhoria()

        return {
            'dano': f'+{melhorias["dano"]}',
            'taxa de crítico': f'+{melhorias["taxa_critico"]}',
            'alcance': f'+{melhorias["alcance"]}',
            'cooldown': f'-{melhorias["cooldown"]}',
        }

    def draw(self, screen, direcao_jogador, hitbox_jogador):
        """Desenha na tela a área de ataque da arma."""
        area = self.area_ataque(direcao_jogador, hitbox_jogador)
        pygame.draw.rect(screen, (255, 255, 255), area, width=1)


class Espada(ArmaCorpoACorpo):
    def __init__(self):
        """Inicializa uma espada com seus atributos padrão."""
        super().__init__(nome='Espada', dano=18, alcance=55, tempo_recarga=0.50, taxa_critico=1.65, chance_critico=15, image=pygame.image.load('assets/sprites/armas/espada.png').convert_alpha())

    def melhorar(self):
        """Aplica a melhoria específica da espada."""
        return super().melhorar(dano=3, alcance=2, diminuir_tempo_recarga=0.04, aumentar_critico=0.05, aumentar_chance_critico=2)

    def valores_melhoria(self):
        """Retorna os valores de melhoria da espada."""
        return {
            'dano': 3,
            'alcance': 2,
            'taxa_critico': 0.05,
            'cooldown': 0.04,
        }


class Martelo(ArmaCorpoACorpo):
    def __init__(self):
        """Inicializa um martelo com seus atributos padrão."""
        super().__init__(nome='Martelo', dano=32, alcance=42, tempo_recarga=1.00, taxa_critico=2.0, chance_critico=10, image=pygame.image.load('assets/sprites/armas/martelo.png').convert_alpha())

    def melhorar(self):
        """Aplica a melhoria específica do martelo."""
        return super().melhorar(dano=5, alcance=1, diminuir_tempo_recarga=0.05, aumentar_critico=0.010, aumentar_chance_critico=1)

    def valores_melhoria(self):
        """Retorna os valores de melhoria do martelo."""
        return {
            'dano': 5,
            'alcance': 1,
            'taxa_critico': 0.010,
            'cooldown': 0.05,
        }


class Lanca(ArmaCorpoACorpo):
    def __init__(self):
        """Inicializa uma lança com seus atributos padrão."""
        super().__init__(nome='Lanca', dano=22, alcance=95, tempo_recarga=0.75, taxa_critico=1.6, chance_critico=12, image=pygame.image.load('assets/sprites/armas/lanca.png').convert_alpha())


    def melhorar(self):
        """Aplica a melhoria específica da lança."""
        return super().melhorar(dano=3, alcance=5, diminuir_tempo_recarga=0.04, aumentar_critico=0.05, aumentar_chance_critico=1)

    def valores_melhoria(self):
        """Retorna os valores de melhoria da lança."""
        return {
            'dano': 3,
            'alcance': 5,
            'taxa_critico': 0.05,
            'cooldown': 0.04,
        }


class Machado(ArmaCorpoACorpo):
    def __init__(self):
        """Inicializa um machado com seus atributos padrão."""
        super().__init__(nome='Machado', dano=27, alcance=50, tempo_recarga=0.80, taxa_critico=1.8, chance_critico=15, image=pygame.image.load('assets/sprites/armas/machado.png').convert_alpha())

    def melhorar(self):
        """Aplica a melhoria específica do machado."""
        return super().melhorar(dano=4, alcance=2, diminuir_tempo_recarga=0.04, aumentar_critico=0.05, aumentar_chance_critico=2)

    def valores_melhoria(self):
        """Retorna os valores de melhoria do machado."""
        return {
            'dano': 4,
            'alcance': 2,
            'taxa_critico': 0.05,
            'cooldown': 0.04,
        }
