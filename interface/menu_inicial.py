from pathlib import Path
import pygame

class Botao:
    
    def __init__(
        self,
        texto: str,
        centro: tuple[int, int],
        largura: int,
        altura: int,
        fonte: pygame.font.Font,
    ):
        """Inicializa um botão com texto, posição, tamanho e fonte."""
        self.texto = texto
        self.rect = pygame.Rect(0, 0, largura, altura)
        self.rect.center = centro
        self.fonte = fonte

        self.cor_fundo = (18, 14, 16, 215)
        self.cor_hover = (110, 24, 24, 240)
        self.cor_borda = (170, 142, 92)
        self.cor_borda_hover = (235, 200, 130)
        self.cor_texto = (238, 228, 208)

    def esta_com_mouse_em_cima(self, pos_mouse: tuple[int, int]) -> bool:
        """Indica se o cursor está sobre a área do botão."""
        return self.rect.collidepoint(pos_mouse)

    def foi_clicado(self, evento: pygame.event.Event) -> bool:
        """Indica se o evento representa um clique esquerdo no botão."""
        return (
            evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1
            and self.rect.collidepoint(evento.pos)
        )

    def desenhar(self, tela: pygame.Surface, pos_mouse: tuple[int, int]) -> None:
        """Desenha o botão com seu estado normal ou de destaque."""
        hover = self.esta_com_mouse_em_cima(pos_mouse)

        superficie = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        superficie.fill(self.cor_hover if hover else self.cor_fundo)
        tela.blit(superficie, self.rect.topleft)

        cor_borda = self.cor_borda_hover if hover else self.cor_borda
        pygame.draw.rect(tela, cor_borda, self.rect, width=2, border_radius=4)

        render_texto = self.fonte.render(self.texto, True, self.cor_texto)
        rect_texto = render_texto.get_rect(center=self.rect.center)
        tela.blit(render_texto, rect_texto)


class MenuInicial:
    
    def __init__(self, largura: int, altura: int):
        """Inicializa o menu, seus recursos visuais e seus botões."""
        self.largura = largura
        self.altura = altura

        base_dir = Path(__file__).resolve().parent.parent
        caminho_fundo = base_dir / "assets" / "imagens" / "fundo_menu.png"
        caminho_fonte = base_dir / "assets" / "fontes" / "cinzel.ttf"

        self.fundo = self._carregar_fundo(caminho_fundo)
        self.fonte_botao = self._carregar_fonte(caminho_fonte, 28)
        self.fonte_titulo = self._carregar_fonte(caminho_fonte, 64)

        centro_x = self.largura // 2
        self.botao_iniciar = Botao(
            texto="INICIAR",
            centro=(centro_x, int(self.altura * 0.72)),
            largura=260,
            altura=56,
            fonte=self.fonte_botao,
        )
        self.botao_sair = Botao(
            texto="SAIR",
            centro=(centro_x, int(self.altura * 0.84)),
            largura=260,
            altura=56,
            fonte=self.fonte_botao,)
        
    def _carregar_fundo(self, caminho: Path) -> pygame.Surface | None:
        """Carrega e redimensiona a imagem de fundo do menu."""
        if not caminho.exists():
            return None
        imagem = pygame.image.load(str(caminho)).convert()
        return pygame.transform.smoothscale(imagem, (self.largura, self.altura))

    def _carregar_fonte(self, caminho: Path, tamanho: int) -> pygame.font.Font:
        """Carrega a fonte do arquivo ou retorna uma fonte alternativa."""
        if caminho.exists():
            return pygame.font.Font(str(caminho), tamanho)
        return pygame.font.SysFont("georgia", tamanho, bold=True)

    def tratar_evento(self, evento: pygame.event.Event) -> str | None:
        """Detecta cliques nos botões ou atalhos de teclado e retorna a ação escolhida."""
        if self.botao_iniciar.foi_clicado(evento):
            return "iniciar"
        if self.botao_sair.foi_clicado(evento):
            return "sair"

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN:
                return "iniciar"
            if evento.key == pygame.K_ESCAPE:
                return "sair"

        return None

    def desenhar(self, tela: pygame.Surface) -> None:
        """Desenha o fundo, o título e os botões do menu inicial."""
    
        if self.fundo is not None:
            tela.blit(self.fundo, (0, 0))
        else:
            tela.fill((15, 12, 16))
            titulo = self.fonte_titulo.render("IF YOU SURVIVE", True, (215, 185, 120))
            tela.blit(titulo, titulo.get_rect(center=(self.largura // 2, int(self.altura * 0.25))))

        pos_mouse = pygame.mouse.get_pos()
        self.botao_iniciar.desenhar(tela, pos_mouse)
        self.botao_sair.desenhar(tela, pos_mouse)
