"""Gera os efeitos originais do jogo sem downloads ou bibliotecas adicionais."""

from array import array
from math import exp, pi, sin
from pathlib import Path
import random
import sys
import wave


TAXA = 44100
DESTINO = Path(__file__).resolve().parents[1] / 'assets' / 'sons'


def nota(frequencia, duracao, harmonicos=0.20):
    quantidade = round(duracao * TAXA)
    amostras = []
    for i in range(quantidade):
        t = i / TAXA
        envelope = min(1, t / 0.006) * min(1, (duracao - t) / 0.025)
        envelope *= exp(-2.5 * t / duracao)
        fase = 2 * pi * frequencia * t
        timbre = sin(fase) + harmonicos * sin(2 * fase) + harmonicos / 2 * sin(3 * fase)
        amostras.append(timbre * envelope)
    return amostras


def misturar(destino, fonte, inicio=0, volume=1):
    deslocamento = round(inicio * TAXA)
    faltam = deslocamento + len(fonte) - len(destino)
    if faltam > 0:
        destino.extend([0.0] * faltam)
    for i, valor in enumerate(fonte):
        destino[deslocamento + i] += valor * volume


def melodia(frequencias, intervalo, duracao=None):
    resultado = []
    for i, frequencia in enumerate(frequencias):
        misturar(resultado, nota(frequencia, duracao or intervalo * 1.5), i * intervalo)
    return resultado


def ruido(duracao, semente, suave=0.75):
    gerador = random.Random(semente)
    resultado = []
    anterior = 0
    for i in range(round(duracao * TAXA)):
        t = i / TAXA
        anterior = suave * anterior + (1 - suave) * gerador.uniform(-1, 1)
        envelope = sin(pi * t / duracao) ** 2
        resultado.append(anterior * envelope)
    return resultado


def deslizar(inicio, fim, duracao):
    resultado = []
    fase = 0
    for i in range(round(duracao * TAXA)):
        t = i / TAXA
        fracao = t / duracao
        frequencia = inicio * (fim / inicio) ** fracao
        fase += 2 * pi * frequencia / TAXA
        envelope = sin(pi * fracao) ** 2
        resultado.append((sin(fase) + 0.15 * sin(2 * fase)) * envelope)
    return resultado


def salvar(nome, amostras):
    pico = max(abs(valor) for valor in amostras) or 1
    # Fade nas bordas elimina estalos de corte; deixa margem para a mistura no jogo.
    borda = min(round(TAXA * 0.004), len(amostras) // 2)
    pcm = array('h')
    for i, valor in enumerate(amostras):
        fade = min(1, i / borda, (len(amostras) - 1 - i) / borda)
        pcm.append(round(valor / pico * 0.72 * 32767 * fade))
    if sys.byteorder != 'little':
        pcm.byteswap()
    with wave.open(str(DESTINO / (nome + '.wav')), 'wb') as arquivo:
        arquivo.setnchannels(1)
        arquivo.setsampwidth(2)
        arquivo.setframerate(TAXA)
        arquivo.writeframes(pcm.tobytes())


def gerar():
    efeitos = {
        'clique': nota(880, 0.065, 0.08),
        'dialogo': melodia((440, 554.37), 0.045, 0.085),
        'pagina': ruido(0.23, 10, suave=0.35),
        'iniciar': melodia((261.63, 329.63, 392, 523.25), 0.12, 0.24),
        'descoberta': melodia((659.25, 783.99, 1046.50), 0.10, 0.22),
        'acerto': melodia((523.25, 659.25, 783.99), 0.085, 0.17),
        'erro': melodia((220, 174.61), 0.11, 0.19),
        'dica': melodia((783.99, 987.77, 1318.51), 0.07, 0.18),
        'alerta': nota(698.46, 0.075, 0.05),
        'vitoria': melodia((523.25, 659.25, 783.99, 1046.50), 0.18, 0.42),
        'viagem_tempo': deslizar(1100, 65, 1.7),
    }
    passo = ruido(0.11, 20, suave=0.90)
    misturar(passo, nota(85, 0.10, 0.04), volume=0.35)
    efeitos['passo'] = passo
    porta = deslizar(210, 145, 0.20)
    misturar(porta, ruido(0.11, 30, suave=0.85), 0.19, volume=1.3)
    misturar(porta, nota(100, 0.10, 0.03), 0.20, volume=0.6)
    efeitos['porta'] = porta
    sentar = ruido(0.18, 40, suave=0.80)
    misturar(sentar, deslizar(180, 130, 0.17), volume=0.15)
    efeitos['sentar'] = sentar
    sino = []
    for inicio in (0, 0.17):
        for frequencia, volume in ((880, 1), (1302.4, 0.25), (1821.6, 0.12)):
            misturar(sino, nota(frequencia, 0.70, 0), inicio, volume)
    efeitos['sino'] = sino
    misturar(efeitos['vitoria'], nota(523.25, 0.65), 0.54, volume=0.35)
    misturar(efeitos['vitoria'], nota(659.25, 0.65), 0.54, volume=0.25)
    misturar(efeitos['viagem_tempo'], ruido(1.7, 50, suave=0.97), volume=0.5)
    DESTINO.mkdir(parents=True, exist_ok=True)
    for nome, amostras in efeitos.items():
        salvar(nome, amostras)
    print(f'{len(efeitos)} efeitos gerados em {DESTINO}')


if __name__ == '__main__':
    gerar()
