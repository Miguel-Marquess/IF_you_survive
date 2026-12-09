import os

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame

pygame.init()
pygame.display.set_mode((1, 1))

from dominio.jogador import Jogador
from dominio.arma import Espada, Lanca, Machado, Martelo
from dominio.inimigo import Esqueleto
from dominio.orber import OrberXP
from dominio.sistema.gerenciador_inimigo import GerenciadorInimigo
from dominio.sistema.gerenciador_fase import GerenciadorFases

def menu():
    """Exibe as opções de demonstração do jogo."""

    print("\n===== IF YOU SURVIVE =====")
    print("1 - Sistema de vida")
    print("2 - Sistema de movimentação")
    print("3 - Sistema de combate")
    print("4 - Sistema de experiência")
    print("5 - Sistema de armas")
    print("6 - Sistema de inimigos")
    print("7 - Sistema de fases")
    print("0 - Sair")

    return input("Escolha uma opção: ")


def demonstrar_vida():
    """Demonstra o sistema de dano e recuperação de vida."""

    jogador = Jogador()


    print("Vida inicial:", jogador.vida)

    jogador.receber_dano(30)

    print("Vida após receber dano:", jogador.vida)

    jogador.curar(20)

    print("Vida após receber cura:", jogador.vida)

    print("Jogador está vivo?", jogador.esta_vivo())

def demonstracao_movimento():
    """Demonstra a movimentação do jogador"""
    
    jogador = Jogador(x=100, y=100)
    
    print("Posição inicial:", jogador.posicao)

    jogador.mover((1, 0), 1.0)

    print("Após mover para direita:", jogador.posicao)

    jogador.mover((0, -1), 0.5)

    print("Após mover para cima:", jogador.posicao)

    jogador.mover((-1, 0), 1.0)

    print("Após mover para esquerda:", jogador.posicao)
    
def demonstrar_combate():
    "Demonstra combate entre jogador e inimigo"
    jogador = Jogador(x=100, y=100)
    inimigo = Esqueleto(x=140, y=100)
    arma = Espada()
    jogador.equipar_arma(arma)
    
    print("Arma equipada:", arma.nome)
    print("Dano da arma:", arma.dano)
    print("Vida inicial do inimigo:", inimigo.vida)
    
    atingidos = jogador.atacar([inimigo])

    print("Inimigos atingidos:", len(atingidos))
    print("Vida após o ataque:", inimigo.vida)
    print("Inimigo está vivo?", inimigo.esta_vivo())
    
def demonstrar_experiencia():
    """Demonstra a coleta de orbes e a evolução do jogador."""

    jogador = Jogador(x=100, y=100, experiencia=90)

    x, y = jogador.centro

    orbe = OrberXP(15, x, y)
    

    print("Nível inicial:", jogador.nivel)
    print("Experiência inicial:", jogador.experiencia)
    print("Vida máxima inicial:", jogador.vida_maxima)
    print("Dano bônus inicial:", jogador.dano_bonus)

    orbe.coletar(jogador)

    print("\nOrbe coletado?", orbe.coletado)
    print("Nível atual:", jogador.nivel)
    print("Experiência atual:", jogador.experiencia)
    print("Experiência necessária:", jogador.experiencia_necessaria)
    print("Vida máxima atual:", jogador.vida_maxima)
    print("Dano bônus atual:", jogador.dano_bonus)
    
def demonstrar_armas():
    """Demonstra os atributos e as melhorias das armas."""

    armas = [Espada(), Lanca(), Machado(), Martelo()]


    for arma in armas:

        print("\nArma:", arma.nome)
        print("Nível:", arma.nivel)
        print("Dano:", arma.dano)
        print("Alcance:", arma.alcance)
        print("Tempo de recarga:", arma.tempo_recarga)
        print("Multiplicador crítico:", arma.taxa_critico)

        arma.melhorar()

        print("\nApós a melhoria:")

        print("Nível:", arma.nivel)
        print("Dano:", arma.dano)
        print("Alcance:", arma.alcance)
        print("Tempo de recarga:", arma.tempo_recarga)
        print("Multiplicador crítico:", arma.taxa_critico)
        
def demonstrar_inimigos():
    """Demonstra a geração e a progressão dos inimigos."""

    gerenciador = GerenciadorInimigo(800, 600)

   

    for fase in [1, 2, 3, 10]:

        gerenciador.configurar_fase(fase)

        print("\nFase:", gerenciador.fase_atual)
        print("Intervalo de spawn:", gerenciador.intervalo_spawn)
        print("Limite de inimigos:", gerenciador.limite_inimigos)

        gerenciador.gerar_inimigo()

        inimigo = gerenciador.inimigos[-1]

        print("Posição:", inimigo.posicao)
        print("Vida:", inimigo.vida)
        print("Dano:", inimigo.dano)
        print("Experiência fornecida:", inimigo.experiencia_fornecida)
        
def demonstrar_fases():
    """Demonstra a progressão das fases do jogo."""

    gerenciador_inimigos = GerenciadorInimigo(800, 600)

    gerenciador = GerenciadorFases(gerenciador_inimigos)

    

    for i in range(3):

        print("\nFase atual:", gerenciador.fase_atual)
        print("Duração:", gerenciador.duracao_fase)
        print("Tempo restante:", gerenciador.tempo_restante_fase())

        gerenciador.atualizar(gerenciador.duracao_fase)

        print("Fase concluída! Nova fase:", gerenciador.fase_atual)
        print("Tempo total:", gerenciador.tempo_total_partida)
    
def main():
    """Controla a execução da demonstração no terminal."""

    while True:

        opcao = menu()

        if opcao == "1":
            demonstrar_vida()
        elif opcao == "2":
            demonstracao_movimento()
        elif opcao == "3":
            demonstrar_combate()
        elif opcao == "4":
            demonstrar_experiencia()
        elif opcao == "5":
            demonstrar_armas()
        elif opcao ==  "6":
            demonstrar_inimigos()
        elif opcao == "7":
            demonstrar_fases()
        
        

        elif opcao == "0":
            break

        else:
            print("Opção ainda não implementada.")

    pygame.quit()


if __name__ == "__main__":
    main()