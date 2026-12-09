import pygame
from dominio.entidade import Entidade
from exceptions.armas_exceptions import Cooldown
from dominio.sistema.colisao import ColisaoMixin

class Jogador(ColisaoMixin, Entidade):
    def __init__(
        self,
        nome="Sobrevivente",
        vida_maxima=100,
        velocidade=180.0,
        x=0.0,
        y=0.0,
        largura=32,
        altura=32,
        nivel=1,
        experiencia=0,
        experiencia_necessaria=100,
        recorde=0,
        arma_atual=None,
        dano_bonus=0,
        invulneravel=False,
        direcao=(1.0, 0.0),
    ):
        """Inicializa o jogador com atributos de progressão, combate e movimento."""
        if nivel < 1:
            raise ValueError("O nível deve ser maior ou igual a 1.")
        if experiencia < 0:
            raise ValueError("A experiência não pode ser negativa.")
        if experiencia_necessaria <= 0:
            raise ValueError("A experiência necessária deve ser maior que zero.")
        if recorde < 0:
            raise ValueError("O recorde não pode ser negativo.")

        super().__init__(nome, vida_maxima, velocidade, x, y, largura, altura)
        self._nivel = nivel
        self._experiencia = experiencia
        self._experiencia_necessaria = experiencia_necessaria
        self._recorde = recorde
        self._arma_atual = arma_atual
        
        self._dano_bonus = dano_bonus
        self._invulneravel = invulneravel
        self._tempo_invulneravel = 0.0
        self._direcao = direcao
        self.imagem = pygame.image.load('assets/sprites/jogador/0.png').convert_alpha()
        self.imagem_direita = pygame.transform.scale(self.imagem, (int(self.imagem.get_width() * 0.5), int(self.imagem.get_height() * 0.5)))
        self.rect = self.imagem_direita.get_rect(topleft=(self._x, self._y))
        self.imagem_esquerda = pygame.transform.flip(self.imagem_direita, True, False)
        self.imagem_atual = self.imagem_direita


    @property
    def nivel(self):
        """Retorna o nível atual do jogador."""
        return self._nivel

    @property
    def experiencia(self):
        """Retorna a experiência acumulada pelo jogador."""
        return self._experiencia

    @property
    def experiencia_necessaria(self):
        """Retorna a experiência necessária para subir de nível."""
        return self._experiencia_necessaria

    @property
    def recorde(self):
        """Retorna a maior fase registrada pelo jogador."""
        return self._recorde

    @property
    def arma_atual(self):
        """Retorna a arma atualmente equipada."""
        return self._arma_atual

    @arma_atual.setter
    def arma_atual(self, value):
        """Atualiza diretamente a arma equipada pelo jogador."""
        self._arma_atual = value

    @property
    def dano_bonus(self):
        """Retorna o bônus de dano do jogador."""
        return self._dano_bonus

    @property
    def invulneravel(self):
        """Indica se o jogador está temporariamente invulnerável."""
        return self._invulneravel

    @property
    def direcao(self):
        """Retorna a direção atual do jogador."""
        return self._direcao

    @direcao.setter
    def direcao(self, valor):
        """Atualiza a direção do jogador convertendo seus componentes para float."""
        self._direcao = (float(valor[0]), float(valor[1]))

    def equipar_arma(self, arma):
        """Substitui a arma equipada."""
        if self.arma_atual:
            self.desequipar()
            
        self._arma_atual = arma
        self._arma_atual.rect_jogador = self.rect
        self._arma_atual._equipada = True

    def desequipar(self):
        """Marca a arma atual como não equipada."""
        self.arma_atual._equipada = False

    def atacar(self, inimigos=()):
        """Ataque manual usa a última direção e o alcance/dano da arma equipada
        Respeita o tempo de recarga. Envia a região de ataque ao sistema de
        colisões (retângulo x retângulo) e aplica o dano apenas aos inimigos
        atingidos. Retorna a lista de inimigos atingidos ([] se não atacou) """
        if self._arma_atual is None or not self._arma_atual.pode_atacar():
            return []

        area = self._arma_atual.area_ataque(self._direcao, self.rect)
        atingidos = self.entidades_na_area(area, inimigos)
        self._arma_atual.atacar(atingidos, self._dano_bonus)
        return atingidos

    def ganhar_experiencia(self, valor):
        """Adiciona experiência ao jogador e verifica subidas de nível."""

        if valor < 0:
            raise ValueError("A experiência não pode ser negativa.")

        self._experiencia += valor

        while self._experiencia >= self._experiencia_necessaria:

            self._experiencia -= self._experiencia_necessaria

            self.subir_nivel()

    def subir_nivel(self):
        """Atualiza o nível do jogador e melhora seus atributos."""
        self._nivel += 1
        self._dano_bonus += 2
        self._vida_maxima += 10
        self._vida = self._vida_maxima
        self._experiencia_necessaria = int(self._experiencia_necessaria * 1.5)

    def receber_dano(self, dano):
        """Aplica dano se não estiver invulnerável e ativa proteção temporária."""
        if self._invulneravel:
            return 0

        dano_aplicado = super().receber_dano(dano)

        if dano_aplicado > 0 and self.esta_vivo():
            self._invulneravel = True
            self._tempo_invulneravel = 0.5  # Meio segundo de proteção após levar golpe

        return dano_aplicado

    def registrar_morte(self, fase_atual):
        """Atualiza o recorde com a fase em que o jogador morreu."""
        if fase_atual < 1:
            raise ValueError("A fase atual não pode ser negativa.")

        self._recorde = max(self._recorde, fase_atual)

    def atualizar(self, dt):
        """Atualiza o tempo de invulnerabilidade a cada frame do jogo."""
        if self._invulneravel:
            self._tempo_invulneravel -= dt
            if self._tempo_invulneravel <= 0:
                self._tempo_invulneravel = 0.0
                self._invulneravel = False
            
    def mover_pelo_teclado(self, dt, largura_arena, altura_arena):
        """Lê WASD/setas, move o jogador e o mantém dentro da arena."""
        teclas = pygame.key.get_pressed()
        dx = int(teclas[pygame.K_d] or teclas[pygame.K_RIGHT]) - int(teclas[pygame.K_a] or teclas[pygame.K_LEFT])
        dy = int(teclas[pygame.K_s] or teclas[pygame.K_DOWN]) - int(teclas[pygame.K_w] or teclas[pygame.K_UP])
        direcao = (dx, dy)

        self.mover(direcao, dt)
        self.limitar_a_arena(largura_arena, altura_arena)

        if direcao != (0, 0):
            self.direcao = direcao
            if self.direcao != 0:
                if direcao[0] == 1:
                    self.imagem_atual = self.imagem_direita
                else:
                    self.imagem_atual = self.imagem_esquerda
        
        self.limitar_a_arena(largura_arena, altura_arena)
        self.rect.topleft = (self._x, self._y)
            
    def draw(self, screen):
        """Desenha o jogador, sua arma e sua barra de vida."""
        screen.blit(self.imagem_atual, self.rect)
        if self.arma_atual:
            self.arma_atual.draw(screen, self.direcao, self.rect)

        self.desenhar_barra_vida(screen)
