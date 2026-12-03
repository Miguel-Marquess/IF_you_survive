class GerenciadorFases:
    def __init__(self, duracao_fase=30.0, gerenciador_inimigos=None, cenario=None):
        if duracao_fase <= 0:
            raise ValueError("A duração da fase deve ser maior que zero.")
        
        self._fase_atual = 1
        self._duracao_base = float(duracao_fase)
        self._duracao_fase = float(duracao_fase)
        self._tempo_decorrido_fase = 0.0
        self._tempo_total_partida = 0.0
        self._fase_concluida = False
        self._ouvintes_fim_fase = []
        self._gerenciador_inimigos = gerenciador_inimigos
        self._cenario = cenario

        self._carregar_configuracoes_fase()

    @property
    def fase_atual(self):
        """Retorna o número da fase atual."""
        return self._fase_atual 

    @property
    def duracao_fase(self):
        """Retorna a duração total da fase em segundos."""
        return self._duracao_fase

    @property
    def tempo_decorrido_fase(self):
        """Retorna o tempo já decorrido na fase atual em segundos."""
        return self._tempo_decorrido_fase

    @property
    def tempo_total_partida(self):
        """Retorna o tempo total decorrido na partida em segundos."""
        return self._tempo_total_partida

    @property
    def fase_concluida(self):
        """Retorna True se a fase atual foi concluída, caso contrário False."""
        return self._fase_concluida

    @property
    def ouvintes_fim_fase(self):
        """Retorna a lista de ouvintes notificados ao final da fase."""
        return self._ouvintes_fim_fase
    
    @property
    def cenario(self):
        """Retorna o objeto Cenario."""
        return self._cenario
    
    def _carregar_configuracoes_fase(self):
        """Atualiza duração, cenário e gerenciador de inimigos para a fase atual."""
        self._duracao_fase = 30 + (self._fase_atual - 1) * 5.0

        if self._cenario is not None:
            self._cenario.atualizar_fase(self._fase_atual)

        if self._gerenciador_inimigos is not None:
            self._gerenciador_inimigos.configurar_fase(self._fase_atual)
            
    def avancar_fase(self):
        """Executa a transição automática para a próxima fase."""
        self._fase_atual += 1
        self._tempo_decorrido_fase = 0.0
        self._fase_concluida = False

        self._carregar_configuracoes_fase()

        for ouvinte in self._ouvintes_fim_fase:
            ouvinte.receber_aviso(self._fase_atual)

    def tempo_restante_fase(self):
        """Retorna o tempo restante até o fim da fase."""
        return max(0.0, self._duracao_fase - self._tempo_decorrido_fase)
    
    def registrar_ouvinte(self, entidade):
        self._ouvintes_fim_fase.append(entidade)
    
    def atualizar(self, dt):
        if dt < 0:
            raise ValueError("O dt delta deve ser maior ou igual a zero.")
        
        self._tempo_decorrido_fase += dt
        self._tempo_total_partida += dt
        
        if self._tempo_decorrido_fase >= self._duracao_fase:

            self.avancar_fase()