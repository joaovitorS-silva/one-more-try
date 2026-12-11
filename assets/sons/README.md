# Efeitos sonoros do One More Try

Efeitos originais gerados por síntese com a biblioteca padrão do Python.
Formato: WAV PCM, mono, 16 bits, 44.100 Hz. Não exigem downloads nem dependências extras.

| Arquivo | Uso |
| --- | --- |
| `passo.wav` | Passos discretos durante o movimento |
| `clique.wav`, `dialogo.wav` | Interface e avanço de conversas |
| `pagina.wav` | Abrir, fechar e folhear o caderno |
| `porta.wav` | Passagem entre cenários |
| `sentar.wav` | Sentar e levantar da carteira |
| `iniciar.wav` | Nova partida e nova manhã |
| `descoberta.wav` | Nova memória registrada |
| `sino.wav` | Início da prova |
| `acerto.wav`, `erro.wav` | Respostas da prova e dos desafios |
| `dica.wav` | Compra de uma dica |
| `alerta.wav` | Contagem dos últimos dez segundos |
| `vitoria.wav` | Aprovação |
| `viagem_tempo.wav` | Reprovação e retorno no tempo |

Para reproduzir os arquivos de forma determinística:

```bash
python scripts/gerar_sons.py
```

Os volumes e os canais ficam em `jogo/sistemas/sons.py`. **F2** alterna o silêncio.
