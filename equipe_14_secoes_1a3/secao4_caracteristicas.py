"""Seção 4: cinco características da série completa do par 20 em cada TXT selecionado.

O que este script faz:
  1. Carrega as amplitudes do par 20 das 30 gravações selecionadas na seção 2
     (calculadas com a mesma função da seção 3).
  2. Calcula, para cada gravação separadamente, cinco características:
     média, mediana, desvio padrão (divisor N), amplitude pico a pico e
     média das diferenças absolutas entre registros consecutivos (MDA).
  3. Grava os resultados em resultados/caracteristicas_reais.csv (30 linhas).
  4. Gera 5 gráficos comparativos, um por característica, em resultados/figuras/.

Regras do enunciado (seção 4.2) respeitadas aqui:
  - cada gravação usa TODOS os seus registros, na ordem original;
  - não há normalização, suavização nem corte temporal;
  - as séries de arquivos diferentes nunca são juntadas.

Uso: python secao4_caracteristicas.py
(ou via executar_parte_1.py, que roda todas as seções em ordem)
"""
import matplotlib
# Backend "Agg": desenha direto em arquivo, sem abrir janela. Permite rodar o script
# em qualquer terminal e garante que os PNG saiam iguais a cada execução.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

# comum.py: funções compartilhadas entre as seções.
#   carregar_series_par() -> lê a seleção da seção 2 e devolve as séries do par 20;
#   escrever_csv()        -> grava uma lista de dicionários em resultados/<nome>.csv.
from comum import carregar_series_par, escrever_csv
# config.py: parâmetros do projeto.
#   ATIVIDADES    = ["FA", "GU", "LD", "SD", "WA"]  (ordem usada no eixo horizontal)
#   PARTICIPANTES = ["s19", "s21", "s22"]            (participantes da equipe 14)
#   PASTA_FIGURAS = resultados/figuras
from config import ATIVIDADES, PASTA_FIGURAS, PARTICIPANTES

# Dicionário central da seção. Para cada característica:
#   chave -> nome da coluna no CSV e parte do nome do PNG (caracteristica_<chave>.png);
#   valor -> título exibido no gráfico.
# A ORDEM das chaves importa: é a ordem das colunas no CSV e precisa coincidir com a
# ordem dos valores calculados na função caracteristicas() logo abaixo.
METRICS = {
    "media": "Média", "mediana": "Mediana", "desvio_padrao": "Desvio padrão",
    "pico_a_pico": "Amplitude pico a pico",
    "media_diferencas_absolutas": "Média das diferenças absolutas consecutivas",
}

# Uma cor por participante, na mesma ordem de PARTICIPANTES:
#   s19 -> azul, s21 -> vermelho, s22 -> verde.
# Como todos os gráficos usam esta mesma tupla, cada participante mantém a mesma cor
# nos cinco gráficos (exigência da seção 4.5). A seção 5 também importa estas cores.
COLORS = ("#145982", "#a63d53", "#26705f")


def save(fig, path):
    """Salva a figura em PNG (fundo branco, 155 dpi) e a fecha para liberar memória.

    Fechar é importante: o projeto gera mais de 20 figuras na mesma execução e, sem
    plt.close(), todas ficariam abertas na memória. Também é usada pela seção 5.
    """
    fig.savefig(path, facecolor="white", dpi=155)
    plt.close(fig)


def caracteristicas(signal):
    """Calcula as cinco características de UMA série de amplitudes.

    Parâmetro:
      signal: vetor NumPy com as N amplitudes do par 20 de uma gravação.

    Retorna um dicionário {nome_da_caracteristica: valor}, por exemplo:
      {"media": 23.98, "mediana": 22.82, "desvio_padrao": 3.85, ...}

    Fórmulas (seção 4.3 do enunciado):
      média          np.mean        -> soma dos valores / N
      mediana        np.median      -> valor central da série ordenada
                                       (com N par, média dos dois centrais)
      desvio padrão  np.std(ddof=0) -> raiz( soma((x_i - média)^2) / N )
                                       ddof=0 => divisor N, como exige o enunciado
                                       (ddof=1 daria divisor N - 1)
      pico a pico    np.ptp         -> "peak to peak": máximo - mínimo
      MDA            |diff|.mean()  -> média dos módulos das diferenças consecutivas

    Como a MDA é obtida, com o exemplo do enunciado [2, 5, 3, 8]:
      np.diff  -> [5-2, 3-5, 8-3] = [3, -2, 5]   (N - 1 = 3 diferenças)
      np.abs   -> [3, 2, 5]
      .mean()  -> (3 + 2 + 5) / 3 ≈ 3,33          (o divisor N - 1 sai naturalmente)
    A MDA mede variação POR REGISTRO, não por segundo.

    zip(METRICS, [...]) associa cada chave de METRICS ao valor na mesma posição da
    lista, por isso a lista deve seguir a ordem das chaves. float() converte os
    escalares do NumPy (np.float64) em float comum do Python, mais simples de gravar.

    Esta mesma função é reutilizada na seção 5 (caracteristicas_emd.csv), garantindo
    que as duas seções usem exatamente as mesmas fórmulas.
    """
    return dict(zip(METRICS, [float(np.mean(signal)), float(np.median(signal)),
                              float(np.std(signal, ddof=0)), float(np.ptp(signal)),
                              float(np.abs(np.diff(signal)).mean())]))


def conferir_exemplos_enunciado():
    """Confere PP e MDA com o exemplo [2, 5, 3, 8] do enunciado (6 e 10/3 ≈ 3,33).

    Funciona como um teste rápido: se alguém alterar uma fórmula por engano, o assert
    interrompe a execução antes de gerar resultados errados. Usa-se np.isclose em vez
    de == porque contas com ponto flutuante podem ter erros mínimos de arredondamento
    (por exemplo, 10/3 = 3.3333333333333335).
    """
    exemplo = caracteristicas(np.array([2.0, 5.0, 3.0, 8.0]))
    assert np.isclose(exemplo["pico_a_pico"], 6.0)              # 8 - 2 = 6
    assert np.isclose(exemplo["media_diferencas_absolutas"], 10 / 3)  # (3 + 2 + 5) / 3


def metric_plot(metric, participants, real_results, order, folder):
    """Gera o gráfico comparativo de UMA característica (30 pontos).

    Parâmetros:
      metric       chave da característica (ex.: "media");
      participants lista de participantes, ex.: ["s19", "s21", "s22"];
      real_results as 30 linhas de resultados (as mesmas gravadas no CSV);
      order        dicionário caminho_txt -> 1 ou 2 (gravação 1 ou 2 da seleção);
      folder       pasta onde o PNG será salvo.

    Layout exigido pela seção 4.5:
      eixo horizontal -> as 5 atividades, cada uma indicada uma única vez;
      eixo vertical   -> valor da característica em unidades relativas;
      cor             -> participante (igual nos 5 gráficos);
      símbolo         -> gravação 1 (círculo) ou gravação 2 (losango);
      1 ponto por gravação -> 6 pontos por atividade, 30 por gráfico.
    """
    fig, ax = plt.subplots(figsize=(8.2, 3.2), layout="constrained")

    for row in real_results:
        p = participants.index(row["participante"])  # índice do participante: 0, 1 ou 2
        rec = order[row["caminho_txt"]]              # 1 = primeira gravação, 2 = segunda

        # Posição horizontal do ponto = coluna da atividade + dois pequenos deslocamentos.
        #   ATIVIDADES.index(...) -> coluna da atividade: FA=0, GU=1, LD=2, SD=3, WA=4.
        #   (p - 1) * 0.17        -> separa os participantes dentro da coluna:
        #                            s19 = -0,17 (esquerda), s21 = 0 (centro), s22 = +0,17 (direita).
        #   (rec - 1.5) * 0.07    -> separa as duas gravações do mesmo participante:
        #                            gravação 1 = -0,035, gravação 2 = +0,035.
        # Exemplo: gravação 2 de s22 em LD -> x = 2 + 0,17 + 0,035 = 2,205.
        # Sem esse deslocamento, os 6 pontos de cada atividade ficariam empilhados na
        # mesma vertical e uns esconderiam os outros.
        x = ATIVIDADES.index(row["atividade"]) + (p - 1) * 0.17 + (rec - 1.5) * 0.07

        # Desenha o ponto:
        #   altura      -> valor da característica nesta gravação;
        #   marker      -> ("o", "D")[rec - 1]: círculo para a gravação 1, losango ("Diamond")
        #                  para a gravação 2;
        #   color       -> cor do participante;
        #   edgecolor   -> borda branca fina que destaca pontos muito próximos;
        #   zorder=3    -> desenha os pontos à frente da grade.
        ax.scatter(x, row[metric], marker=("o", "D")[rec - 1], color=COLORS[p],
                   s=30, edgecolor="white", linewidth=0.35, zorder=3)

    # Eixos: os rótulos ficam nas posições inteiras 0..4, então cada atividade aparece
    # uma única vez, mesmo com os pontos deslocados. xlim dá uma pequena margem para os
    # pontos deslocados de FA e WA não ficarem colados nas bordas.
    ax.set(xticks=range(5), xticklabels=ATIVIDADES, ylabel="Valor (u.r.)",
           title=METRICS[metric], xlim=(-0.45, 4.45))
    ax.grid(axis="y", alpha=0.25)  # grade horizontal leve para facilitar a leitura dos valores

    # Legenda montada "à mão" com elementos fictícios (Line2D sem dados). Se cada ponto
    # gerasse sua própria entrada, a legenda teria 30 itens repetidos. Aqui ela tem só 5:
    #   - 3 linhas coloridas, uma por participante;
    #   - 2 símbolos cinza, um por gravação (cinza para deixar claro que o símbolo
    #     indica a gravação, e não o participante).
    handles = [Line2D([], [], color=c, label=p, lw=3) for p, c in zip(participants, COLORS)]
    handles += [Line2D([], [], color="#475569", marker=m, ls="", label=f"Gravação {r}")
                for r, m in enumerate(("o", "D"), 1)]
    # bbox_to_anchor=(0.5, -0.11): legenda centralizada abaixo do gráfico, sem cobrir pontos.
    ax.legend(handles=handles, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.11),
              frameon=False, fontsize=9)

    save(fig, folder / f"caracteristica_{metric}.png")


def main(selecao=None, series=None):
    """Executa a seção 4 completa.

    Os parâmetros são opcionais e permitem dois modos de uso:
      - sozinho (python secao4_caracteristicas.py): o script carrega a seleção e
        calcula as amplitudes por conta própria;
      - pelo executar_parte_1.py: o orquestrador já carregou as séries e as passa
        prontas, evitando ler os TXT de novo.

    selecao: lista com as 30 linhas de resultados/selecao_30_gravacoes.csv (seção 2);
    series:  dicionário caminho_txt -> vetor NumPy com as amplitudes do par 20.
    """
    if selecao is None:
        # carregar_series_par() (comum.py):
        #   1. lê selecao_30_gravacoes.csv e confere se há as ordens 1 e 2 para cada
        #      participante e atividade da equipe;
        #   2. lê cada TXT e confere se o número de registros bate com a seleção;
        #   3. calcula as amplitudes (mesma função da seção 3) e separa a coluna do
        #      par 20 (índice PAR_ANALISADO - 1, pois o Python conta a partir de 0).
        selecao, series = carregar_series_par()

    conferir_exemplos_enunciado()                     # testa as fórmulas antes de usá-las
    PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)  # cria resultados/figuras se não existir

    resultados = []  # uma linha (dicionário) por gravação -> vira o CSV
    ordem = {}       # caminho_txt -> 1 ou 2, usado para escolher o símbolo no gráfico

    # Uma iteração por gravação (30 no total). Cada série é processada separadamente:
    # nenhuma amplitude de um arquivo é misturada com a de outro.
    for linha in selecao:
        caminho = linha["caminho_txt"]
        ordem[caminho] = int(linha["ordem_selecao"])
        resultados.append({
            "participante": linha["participante"],
            "atividade": linha["atividade"],
            "caminho_txt": caminho,
            # N = quantidade de amplitudes usadas nas contas (todos os registros do TXT).
            "n_registros": len(series[caminho]),
            # series[caminho] é a série COMPLETA, na ordem original, sem normalização,
            # suavização ou corte. O ** "desempacota" o dicionário das cinco
            # características dentro desta linha, que fica com 9 colunas no total.
            **caracteristicas(series[caminho]),
        })

    # Cabeçalho do CSV = chaves da primeira linha, na ordem em que foram inseridas:
    # participante, atividade, caminho_txt, n_registros, media, mediana,
    # desvio_padrao, pico_a_pico, media_diferencas_absolutas.
    escrever_csv("caracteristicas_reais.csv", resultados, list(resultados[0]))

    # Um gráfico por característica (5 no total), na ordem das chaves de METRICS.
    for metrica in METRICS:
        metric_plot(metrica, PARTICIPANTES, resultados, ordem, PASTA_FIGURAS)

    print(f"Seção 4: {len(resultados)} séries reais e {len(METRICS)} gráficos.")


# Só executa main() quando o arquivo é rodado diretamente. Quando a seção 5 faz
# "from secao4_caracteristicas import caracteristicas, COLORS, save", nada é calculado
# nem salvo: ela apenas ganha acesso a essas funções.
if __name__ == "__main__":
    main()
