from dominio.inimigo import Esqueleto, Zumbi, Vampiro
import random


class GerenciadorInimigo:

    def __init__(self, largura, altura):
        """Método construtor."""
        self._largura_arena = largura
        self._altura_arena = altura

        self._inimigos = []
        self._inimigos_permitidos = [Esqueleto]
        self._fase_atual = 1
        self._intervalo_spawn = 3.0
        self._tempo_spawn = 0.0
        self._limite_inimigos = 10

    @property
    def inimigos(self):
        """Retorna a lista de inimigos."""
        return tuple(self._inimigos)

    @property
    def fase_atual(self):
        """Retorna a fase atual."""
        return self._fase_atual

    @property
    def intervalo_spawn(self):
        """Retorna o intervalo de spawn."""
        return self._intervalo_spawn

    @property
    def limite_inimigos(self):
        """Retorna o limite de inimigos."""
        return self._limite_inimigos

    def configurar_fase(self, fase):
        """Configura a dificuldade da fase atual."""

        if fase < 1:
            raise ValueError("A fase deve ser maior ou igual a 1.")

        fase_anterior = self._fase_atual
        self._fase_atual = fase

        self._intervalo_spawn = max(0.5, 3.0 - (fase - 1) * 0.5)

        self._limite_inimigos = min(50, 10 + (fase - 1) * 5)

        if fase == 1:
            self._inimigos_permitidos = [Esqueleto]
            

        elif fase == 2:
            self._inimigos_permitidos = [Esqueleto, Zumbi]

        else:
            self._inimigos_permitidos = [Esqueleto, Zumbi, Vampiro]

        if fase > 9 and fase > fase_anterior:
            for inimigo in self._inimigos:
                if inimigo.esta_vivo():
                    inimigo.aumentar_status()

    def _gerar_posicao(self):
        """Gera uma posição aleatória nas bordas da arena."""

        largura = self._largura_arena - 36
        altura = self._altura_arena - 36

        borda = random.choice(["cima", "baixo", "esquerda", "direita"])

        if borda == "cima":
            x = random.randint(0, largura)
            y = 0

        elif borda == "baixo":
            x = random.randint(0, largura)
            y = altura

        elif borda == "esquerda":
            x = 0
            y = random.randint(0, altura)

        elif borda == "direita":
            x = largura
            y = random.randint(0, altura)

        return x, y

    def gerar_inimigo(self):
        """Gera um novo inimigo na arena."""

        if len(self._inimigos) >= self._limite_inimigos:
            return

        tipo_inimigo = random.choice(self._inimigos_permitidos)

        x, y = self._gerar_posicao()

        inimigo = tipo_inimigo(x, y)

        if self._fase_atual > 9:
            for i in range(self._fase_atual - 9):
                inimigo.aumentar_status()

        self._inimigos.append(inimigo)

    def remover_derrotados(self):
        """Remove os inimigos derrotados da arena."""

        inimigos_vivos = []

        for inimigo in self._inimigos:
            if inimigo.esta_vivo():
                inimigos_vivos.append(inimigo)

        self._inimigos = inimigos_vivos

    def atualizar(self, jogador, dt):
        """Atualiza os inimigos ativos na arena."""

        self.remover_derrotados()

        self._tempo_spawn += dt

        if self._tempo_spawn >= self._intervalo_spawn:
            self.gerar_inimigo()
            self._tempo_spawn = 0.0

        for inimigo in self._inimigos:
            inimigo.perseguir_jogador(jogador, dt)
            inimigo.atacar(jogador)