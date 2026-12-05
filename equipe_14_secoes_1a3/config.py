"""
Configuração comum às seções 1 a 5 - Trabalho final, Parte 1.
Os únicos itens a editar são CAMINHO_BASE (opcional) e ID_EQUIPE.
"""
import os
from pathlib import Path

# ---------------------------------------------------------------------------
# 1) Caminho da pasta Embedded_WiFi_Sensing-main (a que contém Datasets/Activity).
#    Deixe "" para localizar automaticamente a pasta ao lado desta pasta do projeto.
#    Exemplo: CAMINHO_BASE = r"D:\dados\Embedded_WiFi_Sensing-main"
CAMINHO_BASE = ""

# 2) ID da equipe na tabela da seção 2.2 do enunciado (define os participantes).
ID_EQUIPE = 14
# ---------------------------------------------------------------------------

PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_REPOSITORIO = PASTA_PROJETO.parent


def _localizar_base():
    """Raiz da base Embedded_WiFi_Sensing-main (a pasta que contém Datasets/).

    Ordem de busca:
      1. CAMINHO_BASE, se preenchido acima;
      2. variável de ambiente RAIZ_BASE_CSI, se definida;
      3. <repositório>/Embedded_WiFi_Sensing-main/
      4. <repositório>/Embedded_WiFi_Sensing-main/Embedded_WiFi_Sensing-main/
         (estrutura criada ao descompactar o ZIP do GitHub).
    """
    informado = CAMINHO_BASE or os.environ.get("RAIZ_BASE_CSI")
    if informado:
        return Path(informado).expanduser().resolve()
    externa = PASTA_REPOSITORIO / "Embedded_WiFi_Sensing-main"
    for candidata in (externa, externa / "Embedded_WiFi_Sensing-main"):
        if (candidata / "Datasets" / "Activity").is_dir():
            return candidata
    return externa  # não encontrada: a mensagem de erro dos scripts mostrará este caminho


RAIZ_BASE = _localizar_base()

# Participantes da base atribuídos a cada equipe (tabela 2.2 do enunciado; equipe 9 cancelada).
PARTICIPANTES_POR_EQUIPE = {
    1: ["s1", "s2", "s3"],    2: ["s4", "s5", "s6"],    3: ["s7", "s8", "s9"],
    4: ["s10", "s11", "s12"], 5: ["s13", "s14", "s15"], 6: ["s16", "s17", "s19"],
    7: ["s21", "s22", "s23"], 8: ["s24", "s1", "s2"],   10: ["s6", "s7", "s8"],
    11: ["s9", "s10", "s11"], 12: ["s12", "s13", "s14"], 13: ["s15", "s16", "s17"],
    14: ["s19", "s21", "s22"], 15: ["s23", "s24", "s1"], 16: ["s2", "s3", "s4"],
    17: ["s5", "s6", "s7"],
}
PARTICIPANTES = PARTICIPANTES_POR_EQUIPE[ID_EQUIPE]

ATIVIDADES = ["FA", "GU", "LD", "SD", "WA"]
NOMES_ATIVIDADES = {"FA": "queda", "GU": "levantar-se", "LD": "deitar-se",
                    "SD": "sentar-se", "WA": "caminhar"}

PAR_ANALISADO = 20          # par de CSI (contado a partir de 1) usado na seção 3

PASTA_RESULTADOS = PASTA_PROJETO / "resultados"
PASTA_FIGURAS = PASTA_RESULTADOS / "figuras"
