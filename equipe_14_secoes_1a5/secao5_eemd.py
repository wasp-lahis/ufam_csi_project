"""Seção 5: decomposição EEMD, alternância de IMFs e síntese das 15 duplas.

Origem e adaptações (scripts dos autores em Embedded_WiFi_Sensing-main/Scripts):
  imf_generator.py       Mantido: EEMD do PyEMD com trials=100, noise_seed(5) e max_imf=7.
                         Adaptado: só o par 20 (os autores usam várias subportadoras), séries com os
                         primeiros N valores da dupla (os autores truncam em 850) e sem salvar .npy
                         intermediários; IMFs e resíduo obtidos por get_imfs_and_residue().
  imf_sample_builder.py  Mantido: alternância de origens por índice (IMF1 de A, IMF2 de B, ...).
                         Adaptado: usa só os índices de IMF existentes em A e em B; o resíduo não entra
                         na alternância (os autores tratam o resíduo como a última "IMF").
  dataset_constructor.py Mantido: soma das componentes (trecho SYNTHETIC DATASET GENERATION).
                         Adaptado: soma-se a média dos resíduos de A e B; não há divisão treino/teste.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PyEMD import EEMD

from comum import carregar_series_par, escrever_csv
from config import ATIVIDADES, PAR_ANALISADO, PASTA_FIGURAS, PASTA_RESULTADOS, PARTICIPANTES
from secao4_caracteristicas import COLORS, caracteristicas, save

KINDS = ("real_A", "real_B", "sintetico")
SEED, TRIALS, NOISE_WIDTH, MAX_IMF = 5, 100, 0.05, 7


def decompose(signal):
    # Scripts/imf_generator.py: preserva ensaios, semente e máximo de IMFs.
    engine = EEMD(trials=TRIALS, noise_width=NOISE_WIDTH, parallel=False,
                  separate_trends=True, noise_kind="normal")
    engine.noise_seed(SEED)
    engine.eemd(signal, np.arange(1, len(signal) + 1, dtype=float), max_imf=MAX_IMF)
    modes_with_trend, closure = engine.get_imfs_and_residue()
    return modes_with_trend[:-1], modes_with_trend[-1] + closure


def compare_plot(key, paths, signals, folder):
    fig, axes = plt.subplots(3, 1, figsize=(8.5, 5), sharex=True, sharey=True, layout="constrained")
    n = len(signals[0])
    low = min(s.min() for s in signals)
    high = max(s.max() for s in signals)
    padding = max((high - low) * 0.06, 0.01)
    fig.suptitle(f"{key} · Par {PAR_ANALISADO} · N = {n}", fontweight="bold")
    labels = [f"Real A · {Path(paths[0]).name}", f"Real B · {Path(paths[1]).name}", f"Sintético {key}"]
    for ax, series, label, color in zip(axes, signals, labels, COLORS):
        ax.plot(np.arange(1, n + 1), series, color=color, lw=0.85)
        ax.set(title=label, xlim=(1, n), ylim=(low - padding, high + padding), ylabel="Amp. (u.r.)")
        ax.grid(alpha=0.20)
    axes[-1].set_xlabel("Índice do registro")
    save(fig, folder / f"comparacao_{key}.png")


def decomposition_plot(key, label, source, signal, modes, residue, folder):
    fig, axes = plt.subplots(len(modes) + 2, 1, sharex=True, figsize=(8.5, 9), layout="constrained")
    fig.suptitle(f"{key} · Real {label} · {Path(source).name}", fontweight="bold")
    labels = ["Série real (u.r.)", *[f"IMF{i + 1}" for i in range(len(modes))], "Resíduo (u.r.)"]
    for ax, values, title in zip(axes, [signal, *modes, residue], labels):
        ax.plot(np.arange(1, len(signal) + 1), values, lw=0.7, color="#145982")
        ax.set(xlim=(1, len(signal)), ylabel=title)
        ax.grid(alpha=0.18)
    axes[-1].set_xlabel("Índice do registro")
    save(fig, folder / f"decomposicao_{key}_{label}.png")


def main(selecao=None, series=None):
    if selecao is None:
        selecao, series = carregar_series_par()
    PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)
    grupos = {(r["participante"], r["atividade"], r["ordem_selecao"]): r["caminho_txt"]
              for r in selecao}
    sinteticos, comparacoes, duplas = {}, [], []
    for participante in PARTICIPANTES:
        for atividade in ATIVIDADES:
            chave = f"{participante}_{atividade}"
            caminhos = [grupos[participante, atividade, ordem] for ordem in ("1", "2")]
            n_a, n_b = (len(series[caminho]) for caminho in caminhos)
            n = min(n_a, n_b)
            a, b = (series[caminho][:n] for caminho in caminhos)
            modos_a, residuo_a = decompose(a)
            modos_b, residuo_b = decompose(b)
            comuns = min(len(modos_a), len(modos_b))

            # imf_sample_builder.py alterna origens e dataset_constructor.py soma os modos.
            # A média dos resíduos incorpora as contribuições de baixa frequência de A e B.
            sintetico = (residuo_a + residuo_b) / 2
            origens = []
            for i in range(comuns):
                de_a = i % 2 == 0
                sintetico += (modos_a if de_a else modos_b)[i]
                origens.append(f"IMF{i + 1} {'A' if de_a else 'B'}")
            sinteticos[chave] = sintetico

            arquivos = dict(arquivo_A=caminhos[0], arquivo_B=caminhos[1], n_registros=n)
            for tipo, sinal in zip(KINDS, (a, b, sintetico)):
                comparacoes.append(dict(id_dupla=chave, participante=participante, atividade=atividade,
                                        tipo=tipo, **arquivos, **caracteristicas(sinal)))
            minimo, maximo = min(a.min(), b.min()), max(a.max(), b.max())
            duplas.append(dict(id_dupla=chave, **arquivos, n_original_A=n_a, n_original_B=n_b,
                               removidos_A=n_a - n, removidos_B=n_b - n,
                               imfs_A=len(modos_a), imfs_B=len(modos_b),
                               componentes=" + ".join(origens),
                               minimo_reais=minimo, maximo_reais=maximo,
                               minimo_sintetico=sintetico.min(), maximo_sintetico=sintetico.max(),
                               negativos=int((sintetico < 0).sum()),
                               abaixo=int((sintetico < minimo).sum()),
                               acima=int((sintetico > maximo).sum())))
            compare_plot(chave, caminhos, (a, b, sintetico), PASTA_FIGURAS)
            if (participante, atividade) == (PARTICIPANTES[0], ATIVIDADES[0]):
                decomposition_plot(chave, "A", caminhos[0], a, modos_a, residuo_a, PASTA_FIGURAS)
                decomposition_plot(chave, "B", caminhos[1], b, modos_b, residuo_b, PASTA_FIGURAS)
            print(f"EEMD: {chave}, N={n}, IMFs em A/B={len(modos_a)}/{len(modos_b)}")

    escrever_csv("caracteristicas_emd.csv", comparacoes, list(comparacoes[0]))
    escrever_csv("duplas_eemd.csv", duplas, list(duplas[0]))
    np.savez_compressed(PASTA_RESULTADOS / "sinais_sinteticos.npz", **sinteticos)


if __name__ == "__main__":
    main()
