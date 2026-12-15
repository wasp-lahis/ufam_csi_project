# Trabalho Final – Parte 1 (CSI Wi-Fi) – Equipe 14

Seções 1 a 5 do Trabalho Final – Parte 1, feitas sobre a base pública **Embedded_WiFi_Sensing**
(dados de CSI coletados com ESP32 para reconhecimento de atividades humanas).

- **Equipe 14:** Stephany Castro da Silva e Lahis Gomes de Almeida
- **Participantes da base analisados:** s19, s21 e s22

## Objetivo

O projeto inventaria a base, seleciona as gravações da equipe, visualiza as amplitudes do CSI,
calcula características das séries do par 20 e gera sinais sintéticos com EEMD.

| Seção | Código | Entrada | O que faz |
|---|---|---|---|
| 1 | `secao1_inventario.py` | Pasta `Datasets/Activity` | Inventário das 1647 gravações e tabela de contagens por participante e atividade |
| 2 | `secao2_selecao.py` | Inventário e ID da equipe | Seleção das 30 gravações da equipe |
| 3 | `secao3_amplitudes.py` | Seleção e TXT originais | Amplitudes de CSI, tabela de verificação e 5 painéis (30 gráficos) |
| 4 | `secao4_caracteristicas.py` | Par 20 das 30 séries completas | Cinco características por série e 5 gráficos |
| 5 | `secao5_eemd.py` | Duas séries do par 20 por participante e atividade | EEMD das 15 duplas e sinais sintéticos |
| 6 | `executar_parte_1.py` | — | Execução integrada e conferência dos entregáveis |

Artigo de referência: Armenta-Garcia et al. (2025), *Tools and Methods for Achieving Wi-Fi Sensing
in Embedded Devices*, Sensors 25(19), 6220 – <https://doi.org/10.3390/s25196220>
(cópia em `sensors-25-06220_artigo_base.pdf`).

O relatório completo está em **[relatorio/relatorio.pdf](relatorio/relatorio.pdf)**.

## ⚠️ A base de dados não está neste repositório

A pasta `Embedded_WiFi_Sensing-main/` está no `.gitignore` porque é grande. Para rodar o código:

1. **Baixe** o ZIP do repositório [Embedded_WiFi_Sensing](https://github.com/AlbanyArmenta0711/Embedded_WiFi_Sensing).
2. **Descompacte** o ZIP na raiz deste repositório, para criar a pasta `Embedded_WiFi_Sensing-main/`.
3. A raiz da base é a pasta que contém `Datasets/Activity`. Se o ZIP criar uma pasta dentro de outra
   (`Embedded_WiFi_Sensing-main/Embedded_WiFi_Sensing-main`), a base também é encontrada
   automaticamente.
4. Se a base estiver em outro lugar, informe o caminho em `CAMINHO_BASE`, no início de
   `equipe_14_secoes_1a5/config.py`, ou na variável de ambiente `RAIZ_BASE_CSI`.

## Estrutura esperada

```text
ufam_csi_project/
├── README.md                                 ← este arquivo
├── .gitignore
├── 1. Trabalho_Final_Parte_1_CSI_v5.pdf      ← enunciado do trabalho
├── sensors-25-06220_artigo_base.pdf          ← artigo de referência
├── utils/                                    ← capturas de tela da execução
│
├── Embedded_WiFi_Sensing-main/               ← BAIXAR E DESCOMPACTAR (não versionada)
│   ├── Datasets/                             ← (ou dentro de uma 2ª pasta Embedded_WiFi_Sensing-main/)
│   │   ├── Activity/
│   │   │   ├── FA/  s1/ ... s22/  csi_data_*.txt
│   │   │   ├── GU/
│   │   │   ├── LD/
│   │   │   ├── SD/
│   │   │   └── WA/
│   │   └── Breathing(experimental)/
│   ├── Embedded_Model/
│   ├── ESP32_CSI_Web_Collecting_Tool/
│   ├── Scripts/
│   └── README.md
│
├── relatorio/                                ← relatório da Parte 1
│   ├── relatorio.pdf                         ← versão para entrega
│   ├── relatorio.md / relatorio.html
│   └── gerar_relatorio_pdf.py
│
└── equipe_14_secoes_1a5/                     ← código e resultados da equipe
    ├── LEIA-ME.txt                           ← GUIA COMPLETO DE EXECUÇÃO
    ├── config.py                             ← caminho da base e ID da equipe
    ├── comum.py
    ├── secao1_inventario.py
    ├── secao2_selecao.py
    ├── secao3_amplitudes.py
    ├── secao4_caracteristicas.py
    ├── secao5_eemd.py
    ├── executar_parte_1.py                   ← roda as seções 1 → 5 e confere os entregáveis
    ├── requirements.txt
    └── resultados/                           ← CSVs, TXTs, NPZ e figuras gerados
        └── figuras/
```

## Execução rápida (Windows)

```powershell
cd equipe_14_secoes_1a5
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe executar_parte_1.py
```

Para refazer a partir de uma seção, reaproveitando os resultados já salvos das anteriores:
`executar_parte_1.py --a-partir-da-secao 4`.

## 📘 Guia completo

Versões utilizadas, configuração, comandos para Linux/macOS, reprodutibilidade da EEMD e a
descrição de cada arquivo gerado estão em
**[equipe_14_secoes_1a5/LEIA-ME.txt](equipe_14_secoes_1a5/LEIA-ME.txt)**.

## ✅ Como o terminal deve ficar numa execução sem problemas

Saída de `executar_parte_1.py` (cerca de 2 minutos). Confira principalmente:

- **Seção 1:** 1647 gravações e 22 participantes (iguais ao artigo), IDs ausentes `s18, s20`, 0 TXT com problema
  e a tabela de contagens com total **1647**.
- **Seção 2:** 30 gravações selecionadas (2 por participante × atividade) e 0 arquivos desconsiderados.
- **Seção 3:** 30 matrizes de amplitude, a linha de verificação
  (`csi_data_1724809062.txt | 1 | 20 | -25 | 14 | 28,65`) e os 5 painéis salvos.
- **Seção 4:** 30 séries reais e 5 gráficos.
- **Seção 5:** EEMD das 15 duplas (s19, s21 e s22 × FA, GU, LD, SD, WA), com 7 IMFs em A e em B.
- **Conferência final:** todos os itens com **`[OK]`**.

**Parte 1 – Seção 1 (inventário e contagens) e início da Seção 2**

![Execução – parte 1](utils/running_part_1.png)

**Parte 2 – Seções 2 e 3**

![Execução – parte 2](utils/running_part_2.png)

**Parte 3 – Seções 4 e 5 e conferência dos entregáveis**

![Execução – seções 4 e 5](utils/running_part_4-5.png)
