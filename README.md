# IF You Survive

Jogo 2D de sobrevivência e combate corpo a corpo feito em Python com Pygame, como projeto final da disciplina de Programação Orientada a Objetos.

Você controla um sobrevivente numa arena fechada, enfrenta ondas de inimigos que aparecem pelas bordas e tenta chegar o mais longe possível antes de morrer.

## Sobre o jogo

Para a criação do jogo tivemos a ideia de fazer baseado em Vampire Survivors, porem nesse caso utilizamos outras formas e métodos para que o jogo tivesse a nossa cara.
A partida é dividida em fases. Cada fase tem um tempo limite e, quando termina, o jogador recupera a vida e escolhe uma arma nova ou melhora a que já está usando. Com o tempo os inimigos aparecem mais rápido, ficam mais numerosos e novos tipos entram na arena.

## Funcionalidades

- Combate corpo a corpo no Espaço, acertando a área na frente do personagem
- Recarga entre golpes e chance de crítico a cada ataque
- Quatro armas com atributos diferentes:
  - Espada: dano 18, alcance 55, recarga 0,65s
  - Machado: dano 27, alcance 50, recarga 1,05s
  - Martelo: dano 32, alcance 42, recarga 1,30s
  - Lança: dano 22, alcance 95, recarga 0,95s
- Melhoria de armas: cada nível aumenta dano, alcance, crítico e reduz a recarga
- Sistema de fases: a primeira dura 30 segundos e cada fase seguinte soma 5 segundos
- Três tipos de inimigo: Esqueleto (fase 1), Zumbi (fase 2 em diante) e Vampiro (fase 3 em diante)
- Dificuldade progressiva: spawn mais rápido, mais inimigos na tela e inimigos mais fortes a partir da fase 10
- Orbes de XP: inimigos derrotados deixam um orbe no chão, e o jogador ganha experiência ao passar perto
- Nível e experiência: subir de nível aumenta dano bônus e vida máxima
- Invulnerabilidade de 0,5s depois de levar dano
- HUD com fase, vida, tempo, nível e XP
- Menu inicial, tela de escolha de arma e tela de derrota com tempo, fase alcançada e recorde
- Testes de unidade para a entidade (vida, movimento e validação)

## Telas do jogo

- **Menu inicial**: fundo de cemitério com castelo e os botões Iniciar e Sair
- **Escolha de arma**: quatro cartas com imagem, nome e nível atual de cada arma
- **Partida**: arena com o jogador, os inimigos e o HUD no topo (fase, vida, tempo, nível e XP)
- **Derrota**: tempo sobrevivido, fase alcançada e recorde

## Controles

| Ação | Teclas |
| --- | --- |
| Mover | W A S D ou setas |
| Atacar | Espaço |
| Menu e escolha de arma | Mouse |

## Como rodar

Pré-requisito: Python 3.10 ou superior (testado no Python 3.15).

```bash
git clone https://github.com/Miguel-Marques/IF_you_survive.git
cd IF_you_survive
pip install -r requeriments.txt
python jogo.py
```

A dependência principal é o `pygame-ce`, que usa a mesma API do `pygame`.

## Estrutura do projeto

```
IF_you_survive/
├── jogo.py                    Loop principal, estados e HUD
├── menu_inicial.py            Tela de menu
├── tela_derrota.py            Tela de derrota e recorde
├── dominio/                   Regras do jogo
│   ├── entidade.py            Classe base de todas as entidades
│   ├── jogador.py             Jogador, movimento, ataque e experiência
│   ├── inimigo.py             Inimigos e comportamento
│   ├── arma.py                Armas e melhorias
│   ├── demo.py                Demonstração das funcionalidades pelo terminal
│   ├── fase.py                Duração e progresso das fases
│   ├── cenario.py             Cenário da arena
│   └── sistema/               Gerenciadores de fase, inimigos, armamento e colisão
├── exceptions/                Exceções do domínio
├── testes/                    Testes automatizados
├── diarios/IA/                Registros de desenvolvimento da equipe
├── assets/                    Fontes, imagens e sprites
└── docs/                      Documentação e diagrama UML
```

## Integrantes

- Guilherme ([@guilhermepc2008-cyber](https://github.com/guilhermepc2008-cyber))
- John Nicholson ([@johnnick-cod](https://github.com/johnnick-cod))
- Miguel Marques ([@Miguel-Marques](https://github.com/Miguel-Marquess))
- Heitor de Oliveira Fernandes ([@Cazuza1](https://github.com/Cazuza1))

## Organização do código

- `Entidade` concentra vida, posição e movimento; `Jogador` e `Inimigo` herdam dela
- `ArmaCorpoACorpo` é uma classe abstrata, e Espada, Lança, Machado e Martelo herdam dela
- O gerenciador de fases avisa os ouvintes quando uma fase termina, e o gerenciador de armamento usa esse aviso para abrir a escolha de arma
- Exceção própria `Cooldown` para controlar o tempo entre ataques

## Demonstração pelo terminal

O projeto também possui um modo de demonstração pelo terminal,
que permite testar as principais funcionalidades do jogo sem
abrir uma janela gráfica.

Para executar a demonstração, acesse a raiz do projeto e utilize:

```bash
python -m dominio.demo
```

Será apresentado um menu com as seguintes opções:

| Opção | Funcionalidade |
| --- | --- |
| 1 | Sistema de vida |
| 2 | Sistema de movimentação |
| 3 | Sistema de combate |
| 4 | Sistema de experiência |
| 5 | Sistema de armas |
| 6 | Sistema de inimigos |
| 7 | Sistema de fases |
| 0 | Sair |

A demonstração utiliza as mesmas classes e métodos do jogo
original, sem duplicar suas regras e funcionalidades.

Para permitir a execução sem uma janela gráfica, foi utilizado
o modo Headless do Pygame, configurando o driver de vídeo
virtual `dummy` por meio de variáveis de ambiente.

Dessa forma, é possível demonstrar o funcionamento das classes
e os conceitos de Programação Orientada a Objetos diretamente
pelo terminal, mantendo a dependência do Pygame.
