from dominio.sistema.gerenciador_fase import Alertante
from dominio.arma import ArmaCorpoACorpo
import pygame


class EscolhaArma:

    def __init__(self, largura_arena, altura_arena, fonte):
        """Inicializa os dados da interface de escolha de armas."""
        self.__largura_arena = largura_arena
        self.__altura_arena = altura_arena
        self.__armas = {}
        self._fonte = fonte

    @property
    def armas(self):
        """Retorna as armas e os dados visuais dos cartões."""
        return self.__armas

    @armas.setter
    def armas(self, value: list[ArmaCorpoACorpo]):
        """Configura as armas disponíveis e monta seus cartões visuais."""
        entre_cartas = 20
        y = self.__altura_arena // 2
        posicao_card = 90

        self.__armas = {}

        for arma in value:
            self.__armas[arma.nome] = {}

            self.__armas[arma.nome]['objeto'] = arma

            rect_card = arma.image.get_rect().inflate(40, 40)

            rect_card.topleft = (posicao_card, y)

            self.__armas[arma.nome]['rect_card'] = rect_card

            self.__armas[arma.nome]['rect_image'] = (
                arma.image.get_rect(center=rect_card.center)
            )

            posicao_card += rect_card.width + entre_cartas

            self._implementar_atributos_armas(arma=arma)

    def _implementar_atributos_armas(self, arma):
        """Atualiza os textos dos atributos e melhorias de uma arma."""

        # Informações atuais da arma
        self.__armas[arma.nome]['metadados'] = {}

        for atributo, valor in arma.info_arma().items():

            texto = self._fonte.render(
                f'{atributo} : {valor}',
                True,
                (255, 255, 255)
            )

            self.__armas[arma.nome]['metadados'][atributo] = texto

        # Informações sobre as melhorias
        self.__armas[arma.nome]['status_melhora'] = {}

        for atributo, valor in arma.info_melhora().items():

            texto = self._fonte.render(
                f'{atributo} : {valor}',
                True,
                (255, 255, 255)
            )

            self.__armas[arma.nome]['status_melhora'][atributo] = texto


class GerenciadorArmamento(EscolhaArma, Alertante):

    def __init__(
        self,
        largura_arena,
        altura_arena,
        tela,
        fonte,
        jogador
    ):
        """Inicializa o gerenciador de escolha de armas do jogador."""

        super().__init__(
            largura_arena,
            altura_arena,
            fonte=fonte
        )

        self.__screen = tela
        self._jogador = jogador
        self._aguardando_escolha = False

    @property
    def aguardando_escolha(self):
        """Indica se a interface está aguardando uma escolha do jogador."""
        return self._aguardando_escolha

    def __desenhar_nome_e_nivel(
        self,
        objeto,
        px,
        hitbox_imagem,
        hitbox_card
    ):
        """Desenha o nome e o nível da arma no cartão correspondente."""

        nome_arma = self._fonte.render(
            objeto.nome,
            True,
            (255, 255, 255)
        )

        nivel_arma = self._fonte.render(
            'Nivel: ' + str(objeto.nivel),
            True,
            (255, 255, 255)
        )

        py = (hitbox_imagem.top + hitbox_card.top) // 2

        rect_nome_arma = nome_arma.get_rect(
            center=(px, py)
        )

        self.__screen.blit(nome_arma, rect_nome_arma)

        py = (hitbox_imagem.bottom + hitbox_card.bottom) // 2

        rect_nivel = nivel_arma.get_rect(
            center=(px, py)
        )

        self.__screen.blit(nivel_arma, rect_nivel)

    def __identificar_colisao_mouse(self, hitbox_card, dados):
        """Exibe os dados da arma quando o mouse está sobre seu cartão."""

        pos_mouse = pygame.mouse.get_pos()

        if hitbox_card.collidepoint(pos_mouse):
            self.__desenhar_dados_arma(dados)

    def __desenhar_dados_arma(self, dados):
        """Desenha os atributos e as melhorias disponíveis da arma."""

        padding = 20
        espaco = 5

        textos = list(dados['metadados'].values())

        textos_melhorias = list(
            dados['status_melhora'].values()
        )

        largura = max(
            texto.get_width() for texto in textos
        )

        altura = max(
            texto.get_height() for texto in textos
        )

        altura += espaco * len(textos)

        rect_info = pygame.Rect(
            0,
            0,
            largura + (padding * 2),
            (altura + padding + espaco) * 2
        )

        rect_info_melhora = rect_info.copy()

        rect_info_melhora.x = padding
        rect_info_melhora.y = padding

        rect_info.midbottom = (
            dados['rect_card'].centerx,
            dados['rect_card'].top - 10
        )

        pygame.draw.rect(
            self.__screen,
            (10, 12, 12),
            rect_info,
            border_radius=15
        )

        pygame.draw.rect(
            self.__screen,
            (180, 150, 90),
            rect_info,
            border_radius=15,
            width=1
        )

        y = rect_info.y + padding

        for texto in textos:

            self.__screen.blit(
                texto,
                (rect_info.x + padding, y)
            )

            y += texto.get_height() + espaco

        if dados['objeto']._equipada:

            pygame.draw.rect(
                self.__screen,
                (10, 12, 12),
                rect_info_melhora,
                border_radius=15
            )

            pygame.draw.rect(
                self.__screen,
                (180, 150, 90),
                rect_info_melhora,
                border_radius=15,
                width=1
            )

            y_melhora = rect_info_melhora.y + padding

            for texto_melhora in textos_melhorias:

                self.__screen.blit(
                    texto_melhora,
                    (
                        rect_info_melhora.x + padding,
                        y_melhora
                    )
                )

                y_melhora += texto_melhora.get_height() + espaco

    def __desenhar_armas(self):
        """Desenha todos os cartões da interface de armas."""

        for nome_arma, dados in self.armas.items():

            pygame.draw.rect(
                self.__screen,
                (10, 12, 12),
                dados['rect_card'],
                border_radius=15
            )

            pygame.draw.rect(
                self.__screen,
                (255, 255, 255),
                dados['rect_card'],
                width=1,
                border_radius=15
            )

            self.__screen.blit(
                dados['objeto'].image,
                dados['rect_image']
            )

            self.__desenhar_nome_e_nivel(
                dados['objeto'],
                dados['rect_card'].centerx,
                dados['rect_image'],
                dados['rect_card']
            )

        # Desenha as informações acima dos cards
        for dados in self.armas.values():

            self.__identificar_colisao_mouse(
                dados['rect_card'],
                dados
            )

    def receber_aviso(self, fase):
        """Ativa a seleção de armas ao iniciar uma fase."""

        self._aguardando_escolha = True

    def tratar_evento(self, evento):
        """Processa a escolha da arma pelo jogador."""

        if not self._aguardando_escolha:
            return False

        if (
            evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1
        ):

            for dados in self.armas.values():

                if dados['rect_card'].collidepoint(evento.pos):

                    arma = dados['objeto']

                    if arma._equipada:

                        arma.melhorar()

                        self._implementar_atributos_armas(
                            arma=arma
                        )

                    else:

                        self._jogador.equipar_arma(arma)

                    self._aguardando_escolha = False

                    return True

        return False

    def desenhar(self):
        """Desenha a interface de seleção de armas."""

        if not self._aguardando_escolha:
            return


        self.__desenhar_armas()
