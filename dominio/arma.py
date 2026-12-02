
from random import choice
from exceptions.armas_exceptions import Cooldown
from datetime import datetime
from random import randint

class ArmaCorpoACorpo:
    def __init__(self, nome: str, dano: int, alcance: int, tempo_recarga: float, taxa_critico: float, chance_critico: int) -> None:
        self.__nome = nome
        self.__dano = dano
        self.__alcance = alcance
        self.__tempo_recarga = tempo_recarga
        self.__ultimo_ataque: datetime = 0
        self.__taxa_critico = taxa_critico # deve ser um valor entre 0 e 1
        self.__chance_critico = chance_critico
        self.__nivel = 1

    @property
    def nome(self):
        return self.__nome

    @property
    def ultimo_ataque(self):
        return self.__ultimo_ataque

    @ultimo_ataque.setter
    def ultimo_ataque(self, value: datetime):
        self.__ultimo_ataque = value

    @property
    def dano(self):
        return self.__dano

    @property
    def alcance(self):
        return self.__alcance

    @property
    def tempo_recarga(self):
        return self.__tempo_recarga


    @property
    def taxa_critico(self):
        return self.__taxa_critico

    @property
    def nivel(self):
        return self.__nivel

    def __aumentar_nivel(self):
        self.__nivel += 1


    def atacar(self):
        """
            Função utilizada para quando um personagem precisar realizar um ataque, seja calculado o dano da arma e se sera possivel realizar o ataque ou não.
        """

        if (datetime.now() - self.ultimo_ataque).total_seconds() >= self.tempo_recarga:
            # verifica se a arma pode atacar a partir do tempo de recarga
            raise Cooldown()
        
        self.ultimo_ataque = datetime.now()
        return self.__calcular_critico() * self.dano

    def __calcular_critico(self):
        '''
            Função que faz um sorteio entre um numero aleatorio e a chance de critico, e se satisfazer, retorna a taxa de critico, se não, 1.
        '''
        if randint(0, 100) <= (self.__chance_critico):
            return self.taxa_critico
        return 1
    
    def melhorar(
            self, dano: int  = 0, alcance: int  = 0, 
            diminuir_tempo_recarga: float  = 0) -> None:
        '''
            Função que sobe o nivel da arma.
        '''
        self.__dano += dano
        self.__alcance += alcance
        self.__tempo_recarga -= diminuir_tempo_recarga

        self.__aumentar_nivel()
        # implementar com polimorfismo a lógica de cada arma de como ela deve aumentar seu nivel com seus proprios valores

class Espada(ArmaCorpoACorpo):
    
    pass

class Martelo(ArmaCorpoACorpo):
    pass

class Lanca(ArmaCorpoACorpo):
    pass

class Machado(ArmaCorpoACorpo):
    pass




