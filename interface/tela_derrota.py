from pathlib import Path
import pygame


def formatar_tempo(segundos):
    """Converte segundos em 'MM:SS' (ex.: 125.7 -> '02:05')."""
    total = max(0, int(segundos))
    return f"{total // 60:02d}:{total % 60:02d}"


class Botao:
    """Botão simples com texto, mesmo visual do menu inicial."""

    def __init__(self, texto, centro, largura, altura, fonte):
        """Inicializa um botão da tela de derrota."""
        self.texto = texto
        self.rect = pygame.Rect(0, 0, largura, altura)
        self.rect.center = centro
        self.fonte = fonte

        self.cor_fundo = (18, 14, 16, 215)
        self.cor_hover = (110, 24, 24, 240)
        self.cor_borda = (170, 142, 92)
        self.cor_borda_hover = (235, 200, 130)
        self.cor_texto = (238, 228, 208)

    def foi_clicado(self, evento):
        """Indica se o evento representa um clique no botão."""
        return (
            evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1
            and self.rect.collidepoint(evento.pos)
        )

    def desenhar(self, tela, pos_mouse):
        """Desenha o botão com destaque quando o cursor está sobre ele."""
        hover = self.rect.collidepoint(pos_mouse)

        superficie = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        superficie.fill(self.cor_hover if hover else self.cor_fundo)
        tela.blit(superficie, self.rect.topleft)

        cor_borda = self.cor_borda_hover if hover else self.cor_borda
        pygame.draw.rect(tela, cor_borda, self.rect, width=2, border_radius=4)

        texto = self.fonte.render(self.texto, True, self.cor_texto)
        tela.blit(texto, texto.get_rect(center=self.rect.center))


class TelaDerrota:
    """Tela exibida quando a vida do jogador chega a zero
    Mostra o resultado da partida  e as opções Jogar novamente e Sair
    ela só desenha e interpreta a entrada, quem reinicia ou encerra o jogo é o Jogo
    com base na ação devolvida por tratar_evento()"""

    REINICIAR = "reiniciar"
    SAIR = "sair"

    def __init__(self, largura, altura):
        """Inicializa a tela de derrota e seus controles visuais."""
        self.largura = largura
        self.altura = altura

        self._tempo = 0.0
        self._fase = 1
        self._recorde = 0

        caminho_fonte = Path(__file__).resolve().parent / "assets" / "fontes" / "cinzel.ttf"
        self._fonte_titulo = self._carregar_fonte(caminho_fonte, 48)
        self._fonte_texto = self._carregar_fonte(caminho_fonte, 26)
        self._fonte_botao = self._carregar_fonte(caminho_fonte, 28)

        # Véu escuro que deixa a última cena da partida visível ao fundo
        self._veu = pygame.Surface((largura, altura), pygame.SRCALPHA)
        self._veu.fill((0, 0, 0, 170))

        centro_x = largura // 2
        self.botao_reiniciar = Botao(
            "JOGAR NOVAMENTE", (centro_x, int(altura * 0.72)), 320, 56, self._fonte_botao
        )
        self.botao_sair = Botao(
            "SAIR", (centro_x, int(altura * 0.84)), 320, 56, self._fonte_botao
        )

    @staticmethod
    def _carregar_fonte(caminho, tamanho):
        """Carrega uma fonte do caminho ou usa uma fonte padrão."""
        if caminho.exists():
            return pygame.font.Font(str(caminho), tamanho)
        return pygame.font.SysFont("georgia", tamanho, bold=True)

    def definir_resultado(self, tempo_sobrevivido, fase_alcancada, recorde=0):
        """Guarda os dados da partida que acabou, para serem exibidos."""
        self._tempo = tempo_sobrevivido
        self._fase = fase_alcancada
        self._recorde = recorde

    def tratar_evento(self, evento):
        """Retorna REINICIAR, SAIR ou None conforme o clique/tecla recebido
        a barra de espaço não faz nada de propósito: ela é a tecla de ataque,
        e o jogador não deve reiniciar sem querer ao martelar nela"""
        if self.botao_reiniciar.foi_clicado(evento):
            return self.REINICIAR
        if self.botao_sair.foi_clicado(evento):
            return self.SAIR

        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_RETURN, pygame.K_r):
                return self.REINICIAR
            if evento.key == pygame.K_ESCAPE:
                return self.SAIR

        return None

    def desenhar(self, tela):
        """Desenha o resultado da partida e as opções disponíveis."""
        tela.blit(self._veu, (0, 0))

        centro_x = self.largura // 2
        self._escrever(tela, "VOCÊ FOI DERROTADO", self._fonte_titulo,
                       (200, 50, 50), (centro_x, int(self.altura * 0.22)))

        linhas = [
            f"Tempo de sobrevivência: {formatar_tempo(self._tempo)}",
            f"Fase alcançada: {self._fase}",
            f"Recorde: fase {self._recorde}",
        ]
        for i, linha in enumerate(linhas):
            self._escrever(tela, linha, self._fonte_texto, (238, 228, 208),
                           (centro_x, int(self.altura * 0.40) + i * 40))

        pos_mouse = pygame.mouse.get_pos()
        self.botao_reiniciar.desenhar(tela, pos_mouse)
        self.botao_sair.desenhar(tela, pos_mouse)

    @staticmethod
    def _escrever(tela, texto, fonte, cor, centro):
        """Renderiza um texto centralizado na tela."""
        imagem = fonte.render(texto, True, cor)
        tela.blit(imagem, imagem.get_rect(center=centro))
