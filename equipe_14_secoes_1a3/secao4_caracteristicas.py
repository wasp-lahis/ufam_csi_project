"""Seção 4: cinco características da série completa do par 20 em cada TXT selecionado."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

from comum import carregar_series_par, escrever_csv
from config import ATIVIDADES, PASTA_FIGURAS, PARTICIPANTES

METRICS = {
    "media": "Média", "mediana": "Mediana", "desvio_padrao": "Desvio padrão",
    "pico_a_pico": "Amplitude pico a pico",
    "media_diferencas_absolutas": "Média das diferenças absolutas consecutivas",
}
COLORS = ("#145982", "#a63d53", "#26705f")


def save(fig, path):
    fig.savefig(path, facecolor="white", dpi=155)
    plt.close(fig)


def caracteristicas(signal):
    return dict(zip(METRICS, [float(np.mean(signal)), float(np.median(signal)),
                              float(np.std(signal, ddof=0)), float(np.ptp(signal)),
                              float(np.abs(np.diff(signal)).mean())]))


def metric_plot(metric, participants, real_results, order, folder):
    fig, ax = plt.subplots(figsize=(8.2, 3.2), layout="constrained")
    for row in real_results:
        p = participants.index(row["participante"])
        rec = order[row["caminho_txt"]]
        x = ATIVIDADES.index(row["atividade"]) + (p - 1) * 0.17 + (rec - 1.5) * 0.07
        ax.scatter(x, row[metric], marker=("o", "D")[rec - 1], color=COLORS[p],
                   s=30, edgecolor="white", linewidth=0.35, zorder=3)
    ax.set(xticks=range(5), xticklabels=ATIVIDADES, ylabel="Amplitude (u.r.)",
           title=METRICS[metric], xlim=(-0.45, 4.45))
    ax.grid(axis="y", alpha=0.25)
    handles = [Line2D([], [], color=c, label=p, lw=3) for p, c in zip(participants, COLORS)]
    handles += [Line2D([], [], color="#475569", marker=m, ls="", label=f"Gravação {r}")
                for r, m in enumerate(("o", "D"), 1)]
    ax.legend(handles=handles, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.11),
              frameon=False, fontsize=9)
    save(fig, folder / f"caracteristica_{metric}.png")


def main(selecao=None, series=None):
    if selecao is None:
        selecao, series = carregar_series_par()
    PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)
    resultados = []
    ordem = {}
    for linha in selecao:
        caminho = linha["caminho_txt"]
        ordem[caminho] = int(linha["ordem_selecao"])
        resultados.append({
            "participante": linha["participante"],
            "atividade": linha["atividade"],
            "caminho_txt": caminho,
            "n_registros": len(series[caminho]),
            **caracteristicas(series[caminho]),
        })
    escrever_csv("caracteristicas_reais.csv", resultados, list(resultados[0]))
    for metrica in METRICS:
        metric_plot(metrica, PARTICIPANTES, resultados, ordem, PASTA_FIGURAS)
    print(f"Seção 4: {len(resultados)} séries reais e {len(METRICS)} gráficos.")


if __name__ == "__main__":
    main()
