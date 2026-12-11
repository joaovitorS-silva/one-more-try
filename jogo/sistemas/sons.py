from pathlib import Path
import pygame


class GerenciadorSons:
    # Volumes baixos para os passos e a interface; resultados ficam em um canal próprio.
    EFEITOS = {
        'passo': (0.12, 'passos'),
        'clique': (0.20, 'interface'),
        'dialogo': (0.20, 'interface'),
        'pagina': (0.22, 'interface'),
        'porta': (0.28, 'interface'),
        'sentar': (0.22, 'interface'),
        'iniciar': (0.30, 'interface'),
        'descoberta': (0.28, 'interface'),
        'sino': (0.30, 'interface'),
        'acerto': (0.30, 'resposta'),
        'erro': (0.25, 'resposta'),
        'dica': (0.25, 'interface'),
        'alerta': (0.18, 'interface'),
        'vitoria': (0.38, 'resultado'),
        'viagem_tempo': (0.32, 'resultado'),
    }

    def __init__(self, pasta=None):
        self.pasta = Path(pasta) if pasta else Path(__file__).resolve().parents[2] / 'assets' / 'sons'
        self.cache = {}
        self.canais = {}
        self.mudo = False

    def iniciar(self):
        self.cache.clear()
        self.canais.clear()
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)
            pygame.mixer.set_num_channels(max(8, pygame.mixer.get_num_channels()))
            pygame.mixer.set_reserved(4)
            self.canais = {nome: pygame.mixer.Channel(i) for i, nome in
                           enumerate(('interface', 'passos', 'resposta', 'resultado'))}
        except pygame.error:
            # O jogo continua funcionando em computadores sem dispositivo de áudio.
            return False
        for nome, (volume, _) in self.EFEITOS.items():
            try:
                som = pygame.mixer.Sound(str(self.pasta / (nome + '.wav')))
                som.set_volume(volume)
                self.cache[nome] = som
            except (pygame.error, OSError):
                continue
        return bool(self.cache)

    def tocar(self, nome):
        if self.mudo or not pygame.mixer.get_init() or nome not in self.cache:
            return False
        _, canal = self.EFEITOS[nome]
        if canal == 'resultado':
            self.parar()
        self.canais[canal].play(self.cache[nome])
        return True

    def parar(self):
        if pygame.mixer.get_init():
            for canal in self.canais.values():
                canal.stop()

    def alternar_mudo(self):
        self.mudo = not self.mudo
        if self.mudo:
            self.parar()
        return self.mudo


sons = GerenciadorSons()
