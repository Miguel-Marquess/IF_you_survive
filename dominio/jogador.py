from dominio.entidade import Entidade
from exceptions.armas_exceptions import Cooldown

class Jogador(Entidade):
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

    @property
    def nivel(self):
        return self._nivel

    @property
    def experiencia(self):
        return self._experiencia

    @property
    def experiencia_necessaria(self):
        return self._experiencia_necessaria

    @property
    def recorde(self):
        return self._recorde

    @property
    def arma_atual(self):
        return self._arma_atual

    @property
    def dano_bonus(self):
        return self._dano_bonus

    @property
    def invulneravel(self):
        return self._invulneravel

    @property
    def direcao(self):
        return self._direcao

    @direcao.setter
    def direcao(self, valor):
        self._direcao = (float(valor[0]), float(valor[1]))

    def equipar_arma(self, arma):
        """Substitui a arma equipada."""
        self._arma_atual = arma

    def atacar(self, inimigos=None):
        """Inicia o ataque utilizando a arma equipada."""
        if self._arma_atual is None:
            return
        try:
            self._arma_atual.atacar(inimigos)
            if self.dano_bonus > 0:
                for inimigo in inimigos:
                    inimigo.receber_dano(self.dano_bonus)
        except Cooldown:
            pass

    def ganhar_experiencia(self, valor):
        """Adiciona XP e sobe de nível quando atingir o necessário."""
        if valor < 0:
            raise ValueError("A experiência não pode ser negativa.")
        
        self._experiencia += valor
        if self._experiencia >= self._experiencia_necessaria:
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

