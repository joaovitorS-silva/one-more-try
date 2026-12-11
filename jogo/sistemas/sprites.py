from pathlib import Path
import pygame


class GerenciadorSprites:
    def __init__(self, pasta=None):
        self.pasta = Path(pasta) if pasta else Path(__file__).resolve().parents[2] / 'assets' / 'sprites'
        self.cache = {}
        self.quadros_personagem = None
        self.cache_personagem = {}
        self.quadros_professor = None
        self.cache_professor = {}
        self.cache_fundos = {}

    def carregar_fundo(self, nome, tamanho):
        chave = (nome, tamanho)
        if chave not in self.cache_fundos:
            # Aceita fundos em assets/sprites e também na raiz de assets.
            candidatos = (self.pasta / (nome + '.png'),
                          self.pasta.parent / (nome + '.png'))
            self.cache_fundos[chave] = None
            for arquivo in candidatos:
                if not arquivo.is_file():
                    continue
                try:
                    imagem = pygame.image.load(str(arquivo)).convert()
                    self.cache_fundos[chave] = pygame.transform.smoothscale(imagem, tamanho)
                    break
                except (pygame.error, OSError):
                    continue
        return self.cache_fundos[chave]

    def carregar_personagem(self):
        if self.quadros_personagem is not None:
            return self.quadros_personagem
        self.quadros_personagem = {}
        arquivo = self.pasta / 'personagem_principal.png'
        if not arquivo.is_file():
            return self.quadros_personagem
        try:
            folha = pygame.image.load(str(arquivo)).convert_alpha()
            # A folha fornecida tem margens e espaçamentos irregulares.
            # Limites entre as poses, referenciados à imagem original 1230x1278.
            xs = [round(x * folha.get_width() / 1230) for x in (100, 350, 620, 880, 1150)]
            ys = [round(y * folha.get_height() / 1278) for y in (35, 320, 625, 930, 1230)]
            for linha, direcao in enumerate(('baixo', 'cima', 'esquerda', 'direita')):
                quadros = []
                for coluna in range(4):
                    celula = folha.subsurface((xs[coluna], ys[linha], xs[coluna + 1] - xs[coluna], ys[linha + 1] - ys[linha]))
                    limites = celula.get_bounding_rect(min_alpha=128)
                    quadros.append(celula.subsurface(limites).copy())
                self.quadros_personagem[direcao] = quadros
        except (pygame.error, OSError, ValueError):
            self.quadros_personagem = {}
        return self.quadros_personagem

    def desenhar_jogador(self, tela, jogador):
        self.desenhar(tela, 'pelezin', jogador.rect, (70, 225, 155),
                      jogador.direcao, jogador.quadro_animacao,
                      altura=getattr(jogador, 'altura_visual', None))

    def carregar_professor(self):
        if self.quadros_professor is not None:
            return self.quadros_professor
        self.quadros_professor = {}
        arquivo = self.pasta / 'joelinton.png'
        if not arquivo.is_file():
            return self.quadros_professor
        try:
            folha = pygame.image.load(str(arquivo)).convert_alpha()
            # A folha original de 1536x1024 já tem transparência e quatro direções.
            xs = [round(x * folha.get_width() / 1536) for x in (410, 590, 770, 950, 1130)]
            ys = [round(y * folha.get_height() / 1024) for y in (0, 272, 525, 768, 1024)]
            for linha, direcao in enumerate(('baixo', 'cima', 'direita', 'esquerda')):
                quadros = []
                for coluna in range(4):
                    celula = folha.subsurface((xs[coluna], ys[linha],
                                              xs[coluna + 1] - xs[coluna],
                                              ys[linha + 1] - ys[linha]))
                    limites = celula.get_bounding_rect(min_alpha=128)
                    quadros.append(celula.subsurface(limites).copy())
                self.quadros_professor[direcao] = quadros
        except (pygame.error, OSError, ValueError):
            self.quadros_professor = {}
        return self.quadros_professor

    def desenhar(self, tela, nome, rect, cor, direcao='baixo', quadro=0, altura=None):
        if nome in ('pelezin', 'professor'):
            quadros = self.carregar_personagem() if nome == 'pelezin' else self.carregar_professor()
            cache = self.cache_personagem if nome == 'pelezin' else self.cache_professor
            if quadros:
                altura = altura or round(rect.height * 1.7)
                quadro %= len(quadros[direcao])
                chave = (direcao, quadro, altura)
                if chave not in cache:
                    original = quadros[direcao][quadro]
                    largura = max(1, round(original.get_width() * altura / original.get_height()))
                    cache[chave] = pygame.transform.scale(original, (largura, altura))
                imagem = cache[chave]
                tela.blit(imagem, imagem.get_rect(midbottom=rect.midbottom))
                return
        chave = (nome, rect.size, altura, cor)
        if chave not in self.cache:
            nome_arquivo = 'mae' if nome == 'mãe' else nome
            arquivo = self.pasta / (nome_arquivo + '.png')
            imagem = None
            if arquivo.is_file():
                try:
                    imagem = pygame.image.load(str(arquivo)).convert_alpha()
                    if altura:
                        # Desconsidera margens transparentes para apoiar os pés no piso.
                        limites = imagem.get_bounding_rect(min_alpha=128)
                        if limites.width and limites.height:
                            imagem = imagem.subsurface(limites).copy()
                        largura = max(1, round(imagem.get_width() * altura / imagem.get_height()))
                        imagem = pygame.transform.scale(imagem, (largura, altura))
                    else:
                        imagem = pygame.transform.scale(imagem, rect.size)
                except (pygame.error, OSError):
                    pass
            self.cache[chave] = imagem
        imagem = self.cache[chave]
        if imagem is not None:
            if altura:
                tela.blit(imagem, imagem.get_rect(midbottom=rect.midbottom))
            else:
                tela.blit(imagem, rect)
        elif altura:
            self._desenhar_silhueta(tela, rect, cor, altura)
        else:
            pygame.draw.rect(tela, cor, rect, border_radius=5)

    @staticmethod
    def _desenhar_silhueta(tela, rect, cor, altura):
        altura = max(16, round(altura))
        largura = max(10, round(altura * 0.40))
        lado_cabeca = max(8, round(largura * 0.72))
        corpo = pygame.Rect(0, 0, largura, max(8, altura - lado_cabeca + 3))
        corpo.midbottom = (rect.centerx, rect.bottom)
        cabeca = pygame.Rect(0, 0, lado_cabeca, lado_cabeca)
        cabeca.midbottom = (rect.centerx, corpo.top + 3)
        contorno = (35, 43, 52)
        pygame.draw.rect(tela, cor, corpo, border_radius=max(3, largura // 4))
        pygame.draw.rect(tela, contorno, corpo, 2, border_radius=max(3, largura // 4))
        pygame.draw.ellipse(tela, cor, cabeca)
        pygame.draw.ellipse(tela, contorno, cabeca, 2)


sprites = GerenciadorSprites()
