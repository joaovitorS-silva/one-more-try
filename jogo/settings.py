# ── Tela ─────────────────────────────────────────────────────────────────────
LARGURA = 800
ALTURA  = 600
FPS     = 60
TITULO  = "One More Try"

# ── Cores ─────────────────────────────────────────────────────────────────────
PRETO    = (0,   0,   0)
BRANCO   = (255, 255, 255)
CINZA    = (220, 220, 220)
VERMELHO = (255, 0, 0)
VERDE    = (0, 255, 0)
DOURADO  = (255, 215, 0)

# Fundos de cada fase de caminhada (antes hardcoded em cada classe de cena.py)
COR_FUNDO_QUARTO   = (100, 55, 30)
COR_FUNDO_RUA      = (60, 60, 65)
COR_FUNDO_CORREDOR = (210, 180, 140)
COR_FUNDO_SALA     = (45, 90, 140)

# Cores do painel/overlay da prova
COR_QUADRO         = (20, 35, 20)
COR_PAINEL_PROVA   = (25, 45, 75)
COR_OVERLAY        = (0, 0, 0, 150)  # RGBA — 150 controla a opacidade

# ── Fonte ─────────────────────────────────────────────────────────────────────
FONTE_NOME = "arial"

# Altura visual do PeLezin em todas as cenas. A colisão continua nos pés.
ALTURA_PERSONAGEM = 152

# ── Pontuação ─────────────────────────────────────────────────────────────────
PONTOS_FACIL_ACERTO   =  5
PONTOS_MEDIO_ACERTO   = 10
PONTOS_DIFICIL_ACERTO = 20

PONTOS_FACIL_ERRO     = -15
PONTOS_MEDIO_ERRO     = -10
PONTOS_DIFICIL_ERRO   =  -5

PONTUACAO_GAME_OVER   = -30
# Partida curta: nove questões e até 90 segundos de prova.
NOTA_APROVACAO = 50
TEMPO_PROVA = 90
QUESTOES_POR_NIVEL = 3
CUSTO_DICA = 5
LIMITE_DICAS = 2
