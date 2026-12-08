class ColisaoMixin:
    """Dá a entidade a capacidade de detectar quem está dentro de uma área
    uso: class Jogador(ColisaoMixin, Entidade). O mixin vem antes da classe base
    não aplica dano: quem aplica é a arma (ArmaCorpoACorpo.atacar), que chama
    receber_dano() em cada alvo recebido, aqui só se decide quem foi atingido"""

    def entidades_na_area(self, area, alvos):
        """Retorna os alvos vivos cuja hitbox colide com area
        - Alvos já derrotadossão ignorados, mesmo que ainda não
          tenham sido removidos da lista do jogo
        - Cada alvo aparece no máximo uma vez no resultado, então um mesmo
          ataque nunca aplica dano duas vezes ao mesmo inimigo
        """
        atingidos = []
        ja_vistos = set()

        for alvo in alvos:
            if id(alvo) in ja_vistos:
                continue
            ja_vistos.add(id(alvo))

            if alvo.esta_vivo() and area.colliderect(alvo.hitbox):
                atingidos.append(alvo)

        return atingidos

    def derrotados(self, alvos):
        """Dos alvos recebidos, retorna os que ficaram sem vida."""
        return [alvo for alvo in alvos if not alvo.esta_vivo()]