"""
Trabalho Final - Parte 1 - Equipe 14: executa as seções 1 a 5 em ordem e confere os entregáveis.

Uso (nesta pasta):
  python executar_parte_1.py                      seções 1 a 5
  python executar_parte_1.py --a-partir-da-secao 4  reaproveita os resultados das seções 1 a 3

Caminho da base e ID da equipe: config.py. Resultados: pasta resultados/ (figuras em resultados/figuras/).
"""
import argparse
import time

import numpy as np

import secao1_inventario
import secao2_selecao
import secao3_amplitudes
import secao4_caracteristicas
import secao5_eemd
from comum import carregar_series_par, ler_csv
from config import ATIVIDADES, ID_EQUIPE, PARTICIPANTES, PASTA_FIGURAS, PASTA_RESULTADOS, RAIZ_BASE

TITULOS = {
    1: "Seção 1 - inventário e contagens",
    2: "Seção 2 - seleção das 30 gravações",
    3: "Seção 3 - amplitudes, verificação e painéis",
    4: "Seção 4 - características das 30 séries do par 20",
    5: "Seção 5 - EEMD e sinais sintéticos das 15 duplas",
}


def cabecalho(texto):
    print(f"\n{'=' * 70}\n{texto}\n{'=' * 70}")


def conferir_resultados():
    """Checklist da seção 6.4 do enunciado. Retorna True se todos os itens estiverem corretos."""
    ids = {f"{p}_{a}" for p in PARTICIPANTES for a in ATIVIDADES}
    n_duplas = len(ids)
    n_gravacoes = 2 * n_duplas
    checagens = []

    def checar(descricao, condicao):
        checagens.append((descricao, bool(condicao)))

    def linhas(nome):
        return ler_csv(nome) if (PASTA_RESULTADOS / nome).is_file() else []

    # CSVs (contagens sem o cabeçalho)
    checar("inventario_gravacoes.csv com 1647 linhas (uma por TXT)", len(linhas("inventario_gravacoes.csv")) == 1647)
    checar("contagem_gravacoes.csv com 22 participantes + linha Total", len(linhas("contagem_gravacoes.csv")) == 23)
    checar(f"selecao_30_gravacoes.csv com {n_gravacoes} linhas", len(linhas("selecao_30_gravacoes.csv")) == n_gravacoes)
    checar("verificacao_amplitude.txt gerado", (PASTA_RESULTADOS / "verificacao_amplitude.txt").is_file())
    checar(f"caracteristicas_reais.csv com {n_gravacoes} linhas",
           len(linhas("caracteristicas_reais.csv")) == n_gravacoes)
    comparacao = linhas("caracteristicas_emd.csv")
    checar(f"caracteristicas_emd.csv com {3 * n_duplas} linhas (real_A, real_B e sintético por dupla)",
           len(comparacao) == 3 * n_duplas
           and all(sorted(r["tipo"] for r in comparacao if r["id_dupla"] == i) == sorted(secao5_eemd.KINDS)
                   for i in ids))
    duplas = {r["id_dupla"]: r for r in linhas("duplas_eemd.csv")}
    checar(f"duplas_eemd.csv com as {n_duplas} duplas da equipe", set(duplas) == ids)

    # NPZ: 15 vetores, chave = id da dupla, comprimento N da dupla
    npz_ok = False
    caminho_npz = PASTA_RESULTADOS / "sinais_sinteticos.npz"
    if caminho_npz.is_file() and set(duplas) == ids:
        with np.load(caminho_npz) as sinais:
            npz_ok = set(sinais.files) == ids and all(
                sinais[i].shape == (int(duplas[i]["n_registros"]),)
                and int(duplas[i]["n_registros"]) == min(int(duplas[i]["n_original_A"]),
                                                         int(duplas[i]["n_original_B"]))
                and np.isfinite(sinais[i]).all()
                and all(int(r["n_registros"]) == int(duplas[i]["n_registros"])
                        for r in comparacao if r["id_dupla"] == i)
                for i in ids)
    checar(f"sinais_sinteticos.npz com {n_duplas} vetores, cada um com o N da dupla", npz_ok)

    # Figuras das seções 3, 4 e 5
    figuras = {
        "seção 3: 5 painéis (30 gráficos)":
            {f"secao3_painel_{i}_{a}.png" for i, a in enumerate(ATIVIDADES, 1)},
        "seção 4: 5 gráficos de características":
            {f"caracteristica_{m}.png" for m in secao4_caracteristicas.METRICS},
        f"seção 5: {n_duplas} comparações real A / real B / sintético":
            {f"comparacao_{i}.png" for i in ids},
        "seção 5: decomposição completa (A e B) de uma dupla":
            {f"decomposicao_{PARTICIPANTES[0]}_{ATIVIDADES[0]}_{o}.png" for o in "AB"},
    }
    for descricao, nomes in figuras.items():
        ausentes = sorted(n for n in nomes if not (PASTA_FIGURAS / n).is_file())
        checar(descricao + (f" - ausentes: {', '.join(ausentes)}" if ausentes else ""), not ausentes)

    cabecalho(f"Conferência dos entregáveis - equipe {ID_EQUIPE}, participantes {', '.join(PARTICIPANTES)}")
    for descricao, ok in checagens:
        print(f"  [{'OK' if ok else 'FALHOU'}] {descricao}")
    return all(ok for _, ok in checagens)


def main():
    parser = argparse.ArgumentParser(description="Executa as seções 1 a 5 da Parte 1 e confere os entregáveis.")
    parser.add_argument("--a-partir-da-secao", type=int, choices=range(1, 6), default=1, metavar="{1..5}",
                        help="Seção inicial (padrão: 1). As anteriores reaproveitam os resultados já salvos.")
    args = parser.parse_args()

    if not (RAIZ_BASE / "Datasets" / "Activity").is_dir():
        raise SystemExit(f"Base não encontrada em {RAIZ_BASE}\n"
                         "Informe CAMINHO_BASE em config.py ou defina a variável de ambiente RAIZ_BASE_CSI.")
    print(f"Equipe {ID_EQUIPE} - participantes {', '.join(PARTICIPANTES)}\nBase: {RAIZ_BASE}")

    t0 = time.time()
    selecao = series = None
    for secao in range(args.a_partir_da_secao, 6):
        cabecalho(TITULOS[secao])
        if secao <= 3:
            (secao1_inventario, secao2_selecao, secao3_amplitudes)[secao - 1].main()
        else:
            if selecao is None:  # séries do par 20 lidas uma única vez para as seções 4 e 5
                selecao, series = carregar_series_par()
            (secao4_caracteristicas, secao5_eemd)[secao - 4].main(selecao, series)

    ok = conferir_resultados()
    print(f"\nTempo total: {time.time() - t0:.0f} s. Resultados em: {PASTA_RESULTADOS}")
    if not ok:
        raise SystemExit("Há itens com FALHOU na conferência.")


if __name__ == "__main__":
    main()
