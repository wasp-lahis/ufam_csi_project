# Trabalho final — Parte 1

**Tópicos em Redes Móveis 2026**

**Equipe 14:** Stephany Castro da Silva; Lahis Gomes de Almeida

**Participantes da base atribuídos:** s19, s21 e s22

## Objetivo

Organizar e verificar as gravações de CSI de cinco atividades humanas: FA (queda), GU (levantar-se), LD (deitar-se), SD (sentar-se) e WA (caminhar). Em seguida:

- selecionar as 30 gravações da equipe e calcular e visualizar as amplitudes de CSI (seções 1 a 3);
- calcular cinco características da amplitude do par 20 e comparar participantes, atividades e repetições (seção 4);
- gerar sinais sintéticos por EEMD a partir de duas gravações reais da mesma pessoa e atividade e compará-los com as séries de origem (seção 5).

A base vem do repositório *Embedded_WiFi_Sensing* e do artigo *Tools and Methods for Achieving Wi-Fi Sensing in Embedded Devices* (Sensors, 2025).

Todos os resultados foram gerados pelos scripts da equipe, executados em ordem por um único comando, `python executar_parte_1.py`:

- `secao1_inventario.py`, `secao2_selecao.py`, `secao3_amplitudes.py`, `secao4_caracteristicas.py` e `secao5_eemd.py`, um por seção;
- `config.py` (caminho da base e ID da equipe) e `comum.py` (funções compartilhadas).

As instruções de execução estão em `LEIA-ME.txt`. Os arquivos gerados ficam em `resultados/` e as figuras em `resultados/figuras/`.

---

## 1. Organizar e verificar as gravações de atividades

### 1.1 Organização da base

A pasta `Datasets/Activity` contém cinco subpastas, uma por atividade. Cada atividade tem 22 subpastas de participantes (s1 a s24, sem s18 e s20), e cada subpasta guarda os arquivos `csi_data_<timestamp>.txt`. Cada arquivo é **uma gravação**. Cada linha é **um registro de CSI**, ou seja, um pacote Wi-Fi recebido, com 129 valores: 1 valor temporal e 64 pares (imaginária, real).

### 1.2 Inventário das gravações (`resultados/inventario_gravacoes.csv`)

O código percorre as cinco atividades e as subpastas de participantes. Ele grava uma linha por TXT com as colunas `atividade`, `participante`, `caminho_txt`, `total_registros`, `registros_formato_valido` e `problemas_leitura`. Exemplo das primeiras linhas:

| atividade | participante | caminho_txt | total_registros | registros_formato_valido | problemas_leitura |
|---|---|---|---|---|---|
| FA | s1 | Datasets/Activity/FA/s1/csi_data_1720464506.txt | 994 | 994 | nenhum |
| FA | s1 | Datasets/Activity/FA/s1/csi_data_1720464592.txt | 991 | 991 | nenhum |

**Resultado da verificação:**

- **TXT inventariados:** 1.647, ou seja, 1.647 linhas de dados no CSV, sem contar o cabeçalho.
- **Registros:** 1.623.376 linhas não vazias. Todas têm 129 valores numéricos finitos.
- **Problemas:** nenhum arquivo vazio, ilegível ou com linha fora do formato. `problemas_leitura = nenhum` em todos.
- **Registros por gravação:** entre 866 e 1.001. Essa variação é esperada e não é um erro.
- **Conferência:** a linha de exemplo do enunciado, `FA/s1/csi_data_1720464506.txt`, tem 994 registros válidos de 994.

### 1.3 Contagem de gravações por participante e atividade (`resultados/contagem_gravacoes.csv`)

Cada célula informa **quantos arquivos TXT** existem na pasta. Não informa quantos registros há dentro deles.

| Participante | FA | GU | LD | SD | WA | Total |
|---|---|---|---|---|---|---|
| s1 | 14 | 15 | 15 | 15 | 15 | 74 |
| s2 | 15 | 15 | 15 | 15 | 15 | 75 |
| s3 | 15 | 15 | 15 | 15 | 15 | 75 |
| s4 | 15 | 15 | 15 | 15 | 15 | 75 |
| s5 | 15 | 14 | 15 | 15 | 15 | 74 |
| s6 | 15 | 15 | 15 | 15 | 15 | 75 |
| s7 | 14 | 15 | 15 | 15 | 15 | 74 |
| s8 | 15 | 15 | 15 | 15 | 15 | 75 |
| s9 | 15 | 15 | 15 | 15 | 16 | 76 |
| s10 | 15 | 15 | 15 | 15 | 15 | 75 |
| s11 | 15 | 15 | 15 | 15 | 15 | 75 |
| s12 | 15 | 14 | 14 | 16 | 15 | 74 |
| s13 | 15 | 15 | 15 | 15 | 15 | 75 |
| s14 | 15 | 15 | 15 | 16 | 14 | 75 |
| s15 | 15 | 15 | 15 | 15 | 15 | 75 |
| s16 | 14 | 15 | 15 | 15 | 15 | 74 |
| s17 | 15 | 15 | 15 | 15 | 15 | 75 |
| **s19** | 15 | 16 | 16 | 15 | 15 | 77 |
| **s21** | 15 | 15 | 15 | 15 | 15 | 75 |
| **s22** | 15 | 15 | 15 | 15 | 15 | 75 |
| s23 | 15 | 15 | 15 | 15 | 15 | 75 |
| s24 | 15 | 15 | 14 | 15 | 15 | 74 |
| **Total** | **327** | **329** | **329** | **332** | **330** | **1.647** |

**Comparação com o artigo (1.647 gravações e 22 participantes):**

- **Gravações:** o total obtido, 1.647, é igual ao do artigo.
- **Participantes:** existem 22 pastas de participantes em cada atividade, e as 22 têm gravações nas cinco atividades. Não há pasta vazia. O número de pastas existentes e o de participantes com gravações coincidem, e são iguais ao valor do artigo (22).
- **Numeração:** os identificadores vão até s24, mas **s18 e s20 não existem**. Por isso o maior identificador (24) é diferente do número de participantes (22). A lacuna é só de numeração e não indica gravações perdidas.
- **Distribuição:** o protocolo de 15 gravações por célula daria 22 × 5 × 15 = 1.650. Treze células são diferentes de 15:
  - oito têm 14 gravações: s1-FA, s5-GU, s7-FA, s12-GU, s12-LD, s14-WA, s16-FA e s24-LD;
  - cinco têm 16 gravações: s9-WA, s12-SD, s14-SD, s19-GU e s19-LD.

  A conta fecha: 1.650 − 8 + 5 = 1.647. A diferença está na distribuição, não no total.

### Desafios da seção 1 e como foram resolvidos

1. **Gravação × registro.** Para não confundir os dois termos, definimos que gravação é um arquivo TXT e registro é uma linha não vazia. A tabela 1.3 conta arquivos. O inventário conta linhas.
2. **Escopo.** O repositório também tem `Breathing(experimental)`, arquivos NPY, modelos e `CMakeLists.txt`. O código percorre apenas `Datasets/Activity/{FA,GU,LD,SD,WA}` e aceita somente nomes no padrão `csi_data_<números>.txt`. Qualquer outro arquivo seria listado como ignorado. Nenhum foi encontrado.
3. **Ordem dos participantes.** A ordem alfabética coloca s10 antes de s2. Usamos ordenação numérica (função `chave_participante`).
4. **Formato válido.** Linhas vazias não contam como registro. Uma linha válida tem exatamente 129 campos convertíveis em número finito (`float` e `math.isfinite`). Quando há erro, o número da linha e o motivo ficam registrados em `problemas_leitura`.
5. **Falhas de leitura.** A leitura usa `utf-8-sig` (que remove um eventual BOM) e `errors="replace"`, dentro de `try/except`. Assim, um arquivo com defeito é registrado no inventário em vez de interromper a execução.
6. **Diferenças em relação ao artigo.** O código separa pastas existentes, participantes com gravações e participantes com as cinco atividades. Ele também lista os IDs ausentes e as células diferentes de 15 (`resultados/resumo_secao1.txt`).
7. **Portabilidade.** A raiz da base é configurável em `config.py` (`CAMINHO_BASE`), pela variável de ambiente `RAIZ_BASE_CSI` ou localizada automaticamente ao lado da pasta do projeto. O `caminho_txt` é gravado relativo à raiz, com separador `/`.

---

## 2. Selecionar as 30 gravações de análise

**ID da equipe:** 14. **Participantes da base:** s19, s21 e s22.

Para cada participante e atividade, o código (`secao2_selecao.py`):

1. pega no inventário os TXT da pasta `Datasets/Activity/<atividade>/<participante>`;
2. ordena os nomes em ordem crescente;
3. escolhe os dois primeiros com `total_registros > 0`, `registros_formato_valido = total_registros` e `problemas_leitura = nenhum`.

**Resultado:**

- `resultados/selecao_30_gravacoes.csv` tem 30 linhas de dados, com as colunas `participante`, `atividade`, `caminho_txt`, `ordem_selecao` e `n_registros`.
- As 30 gravações estão identificadas nesse CSV.

**Arquivos desconsiderados, motivos e substitutos:** nenhum. Os dois primeiros TXT de cada pasta eram válidos, então não houve substituição. O arquivo `resultados/arquivos_desconsiderados.csv` contém só o cabeçalho. Se houvesse descartes, cada linha registraria o arquivo, o motivo e o substituto.

**Observação sobre s19:**

- Os timestamps dos nomes mostram que, em todas as atividades de s19, o **1º TXT foi gravado em 28/08/2024** e os demais em **04/09/2024** (horário UTC).
- Assim, as gravações de ordem 1 e 2 de s19 vêm de sessões de coleta diferentes, com uma semana de intervalo.
- Em s21 e s22, as duas gravações selecionadas são da mesma sessão (11/09/2024), com poucos minutos de diferença.
- Conforme o enunciado, a seleção não foi alterada por causa disso.

---

## 3. Calcular e visualizar as amplitudes de CSI

### 3.2 Cálculo das amplitudes dos 30 arquivos

O código (`secao3_amplitudes.py`, função `amplitudes` em `comum.py`) faz o seguinte para cada linha de cada TXT selecionado:

1. separa a primeira coluna, que é temporal e não entra no cálculo;
2. agrupa os 128 valores restantes em 64 pares (imaginária, real);
3. calcula |H| = √(Re² + Im²).

É a mesma convenção de `get_amps` em `Scripts/CSI.py`. Cada TXT gera uma matriz *registros × 64*. O código confere esse formato contra o `n_registros` da seleção. Por exemplo, s19-FA ordem 1 tem 990 registros e gera uma matriz 990 × 64.

### 3.3 Verificação de uma amplitude (`resultados/verificacao_amplitude.txt`)

| TXT | Linha | Par | Imaginária | Real | Amplitude |
|---|---|---|---|---|---|
| csi_data_1724809062.txt | 1 | 20 | −25 | 14 | 28,65 |

- **Origem:** s19, FA, `ordem_selecao = 1`.
- **Localização:** a imaginária está na coluna 40 do TXT, a real na coluna 41, e a amplitude na coluna 20 da matriz.
- **Conferência:** √(14² + (−25)²) = √821 = 28,65.

### 3.4–3.5 Painéis das 15 gravações de ordem_selecao = 1

São cinco painéis, um por atividade (Figuras 3.1 a 3.5, `resultados/figuras/secao3_painel_<n>_<atividade>.png`). Em cada um:

- na linha superior, as **3 séries temporais** da amplitude do par 20, uma por participante;
- na linha inferior, os **3 mapas de calor** dos 64 pares.

Ao todo são 30 gráficos: 15 séries e 15 mapas. Nos dois tipos, o eixo horizontal é o índice do registro, começando em 1. Os títulos e legendas identificam o participante, a atividade e o TXT.

**Escalas comuns:**

- **Séries temporais:** o eixo vertical vai de 0 a 45 nas 15 séries.
- **Mapas de calor:** a escala de cores vai de 0 a 39 nos 15 mapas. Esse limite é o percentil 99,9 de todas as amplitudes, sem o par 1.
- **Saturação:** o par 1 vale cerca de 115 e é quase constante. Se ele entrasse na escala, os demais pares ficariam com cor praticamente uniforme. Por isso, valores acima de 39 aparecem saturados, o que é indicado pela seta na barra de cores.

![Figura 3.1 - FA](resultados/figuras/secao3_painel_1_FA.png)

*Figura 3.1 — Atividade FA (queda), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.2 - GU](resultados/figuras/secao3_painel_2_GU.png)

*Figura 3.2 — Atividade GU (levantar-se), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.3 - LD](resultados/figuras/secao3_painel_3_LD.png)

*Figura 3.3 — Atividade LD (deitar-se), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.4 - SD](resultados/figuras/secao3_painel_4_SD.png)

*Figura 3.4 — Atividade SD (sentar-se), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.5 - WA](resultados/figuras/secao3_painel_5_WA.png)

*Figura 3.5 — Atividade WA (caminhar), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

### Comentários comparativos

**1. Mesma atividade, pessoas diferentes**

- **Padrão comum:** nas cinco figuras, os três participantes têm a mesma estrutura nos mapas de calor:
  - faixa escura nos pares 28–38;
  - par 1 saturado (amarelo);
  - par 2 escuro;
  - amplitudes moderadas nos pares 3–27 e 39–64.
- **Diferenças de nível:** o nível do par 20 muda bastante entre as pessoas.
  - Figura 3.1 (FA): as médias são 23,99 (s19), 18,88 (s21) e 16,59 (s22).
  - A série de s19 é mais "espinhosa", com picos até 37 e quedas frequentes até 16,4.
  - A de s21 oscila em torno de 19, sem eventos isolados.
  - A de s22 fica em torno de 16,6, com quedas isoladas até cerca de 4–5 nos registros ≈60–100, ≈265, ≈545 e ≈875.
- **s19 nas outras atividades:** nas Figuras 3.2 a 3.5, s19 tem sempre o nível mais alto (médias de 26–28). No mapa de calor, isso aparece como pares 3–27 mais claros que os de s21 e s22.
- **Natureza das quedas de s19:** as quedas recorrentes de s19 até 16,40 correspondem sempre ao mesmo valor bruto (Im = 13, Re = 10). O valor (13, 10) também aparece em s21 e s22, mas lá fica perto do nível médio e não se destaca. Isso indica um valor característico da medição, e não um movimento.

**2. Mesma pessoa, atividades diferentes**

- **s21** é o participante com mais diferença visual entre atividades:
  - FA (Fig. 3.1): estável em torno de 19.
  - GU (Fig. 3.2): sobe aos poucos, com rajadas nos registros ≈400–450 e ≈720–800.
  - LD (Fig. 3.3): estável em torno de 13, com uma pequena elevação em ≈200–300.
  - SD (Fig. 3.4): perturbação forte nos registros ≈180–290, com mínimo de 2,24. Ela aparece em quase todos os pares do mapa: faixa vertical escura nos pares 3–27 e clara nos pares 39–50.
  - WA (Fig. 3.5): flutuação contínua ao longo de toda a gravação.
- **s22:**
  - LD (Fig. 3.3): mudança de patamar perto do registro 600, de ≈14 para ≈20, visível também no mapa.
  - GU (Fig. 3.2): rajada nos registros ≈700–800, com pico de 34.
  - FA, SD e WA: mais estacionárias.
- **s19:** as cinco atividades parecem muito semelhantes entre si (nível alto, picos e quedas recorrentes). Pela inspeção visual, é difícil distingui-las.

**3. Variação durante a gravação**

Os valores abaixo são o desvio padrão do par 20 em janelas de 100 registros (`resultados/estatisticas_secao3.txt`).

| Gravação | Trecho de maior variação | Trecho de menor variação |
|---|---|---|
| s21-SD | 201–300 (dp 4,64) | 701–800 (dp 1,70) |
| s21-GU | 401–500 (dp 3,04) | 101–200 (dp 1,16) |
| s22-GU | 701–800 (dp 4,43) | 201–300 (dp 1,77) |
| s22-FA | 1–100 (dp 2,83, devido às quedas isoladas) | 601–700 (dp 1,03) |
| s22-LD | 601–700 (dp 3,09, transição de patamar) | 1–100 (dp 1,77) |

Nas gravações de s19, a variação é alta e parecida em todas as janelas (dp entre 2,7 e 5,4). Sem anotação, não identificamos o instante exato da queda. Os trechos citados são só os de maior variação de amplitude.

**4. Comportamento dos pares** (15 gravações juntas)

- **Par 1:** média ≈115,3 e desvio padrão de 0,91. É praticamente constante e muito acima dos demais pares.
- **Par 2:** média ≈4,0 e desvio padrão de 0,04. Também é constante.
- **Pares 30–38:** média abaixo de 1, ou seja, próxima de zero.
- **Pares 28 e 29:** médias de 5,6 e 2,3, uma transição para a faixa nula.
- **Coincidência com os autores:** essas posições (pares 1 e 28–38) são as que os autores excluem como subportadoras nulas (`nulls = [0, 27, …, 37]` em `Scripts/imf_generator.py`, índices a partir de 0).
- **Pares 3–27 e 39–64:** amplitudes úteis, de 17 a 21 em média.
  - Os pares das bordas da faixa nula variam mais: 25–27 e 39–41, com dp entre 6,1 e 7,9.
  - Os pares das extremidades variam menos: 3–10 e 53–61, com dp entre 3,2 e 3,7.

---

## 4. Calcular e comparar características das amplitudes

### 4.1–4.3 Sinais utilizados e cálculo das características

O código (`secao4_caracteristicas.py`) usa as amplitudes do par 20 calculadas na seção 3 para os 30 TXT selecionados na seção 2. Cada gravação é uma série separada, com **todos os seus registros na ordem original**, sem normalização, suavização ou corte. Por exemplo, s19-FA ordem 1 tem 990 registros e as cinco características são calculadas sobre esses 990 valores. Os 30 TXT estavam sem erros de formato (seção 1), então não houve substituição.

As características são calculadas separadamente para cada série de N valores:

| Característica | Como é calculada | O que mede e para que serve |
|---|---|---|
| Média | Soma das amplitudes dividida por N. | Nível médio da amplitude na gravação. Serve para comparar o patamar do sinal entre pessoas, atividades e sessões. |
| Mediana | Valor central das amplitudes ordenadas (média dos dois centrais quando N é par). | Nível típico, menos influenciado por picos e quedas isolados. Quando difere da média, indica assimetria ou extremos. |
| Desvio padrão (DP) | Raiz da média dos quadrados das diferenças em relação à média, com divisor N (`np.std(..., ddof=0)`). | Quanto a amplitude se espalha em torno da média ao longo de toda a gravação: dispersão global. |
| Amplitude pico a pico (PP) | Maior amplitude menos a menor (`np.ptp`). Para [2, 5, 3, 8]: 8 − 2 = 6. | Extensão total dos valores. Depende só dos dois extremos, por isso é sensível a eventos isolados. |
| Média das diferenças absolutas (MDA) | Soma de \|x<sub>i+1</sub> − x<sub>i</sub>\| dividida por N − 1. Para [2, 5, 3, 8]: (3 + 2 + 5)/3 ≈ 3,33. | Mudança típica de um registro para o seguinte: variação por registro, não por segundo. Distingue sinais "agitados" de sinais que mudam devagar. |

O código confere as fórmulas com os exemplos do enunciado (PP = 6 e MDA ≈ 3,33 para [2, 5, 3, 8]).

### 4.4 Resultados (`resultados/caracteristicas_reais.csv`)

O CSV tem 30 linhas de dados, uma por gravação (3 participantes × 5 atividades × 2 gravações), com as colunas `participante`, `atividade`, `caminho_txt`, `n_registros`, `media`, `mediana`, `desvio_padrao`, `pico_a_pico` e `media_diferencas_absolutas`. A tabela completa, com o TXT de cada linha, está no **Anexo A**. Exemplo da primeira linha:

| participante | atividade | caminho_txt | n_registros | media | desvio_padrao | pico_a_pico |
|---|---|---|---|---|---|---|
| s19 | FA | Datasets/Activity/FA/s19/csi_data_1724809062.txt | 990 | 23,9945 | 3,8496 | 21,4364 |

### 4.5 Gráficos comparativos

As Figuras 4.1 a 4.5 (`resultados/figuras/caracteristica_<nome>.png`) mostram uma característica cada. O eixo horizontal tem as cinco atividades (FA, GU, LD, SD e WA), cada uma indicada uma vez. O eixo vertical é o valor da característica em unidades relativas (u.r.). Cada ponto é uma gravação, então cada atividade tem seis pontos e cada gráfico tem 30. A **cor** identifica o participante (s19 azul, s21 vermelho, s22 verde), a mesma nos cinco gráficos, e o **símbolo** distingue a gravação 1 (círculo) da gravação 2 (losango). Os pontos de cada atividade foram deslocados lateralmente para não se sobreporem.

![Figura 4.1](resultados/figuras/caracteristica_media.png)

*Figura 4.1 — Média das amplitudes do par 20 nas 30 gravações.*

![Figura 4.2](resultados/figuras/caracteristica_desvio_padrao.png)

*Figura 4.2 — Desvio padrão (divisor N) das amplitudes do par 20.*

![Figura 4.3](resultados/figuras/caracteristica_pico_a_pico.png)

*Figura 4.3 — Amplitude pico a pico das amplitudes do par 20.*

![Figura 4.4](resultados/figuras/caracteristica_mediana.png)

*Figura 4.4 — Mediana das amplitudes do par 20.*

![Figura 4.5](resultados/figuras/caracteristica_media_diferencas_absolutas.png)

*Figura 4.5 — Média das diferenças absolutas entre registros consecutivos do par 20.*

### 4.6 Interpretação dos resultados

**1. Duas gravações da mesma pessoa e atividade: características semelhantes ou diferenças acentuadas?**

Depende do participante.

- **s21 e s22: em geral semelhantes no nível e na MDA; DP e PP variam mais** (ex.: DP de 3,25 e 4,73 em SD de s21). Em FA de s21, as duas gravações ficaram próximas em média (18,88 e 18,66), DP (1,96 e 2,03) e MDA (2,09 e 2,08) (Figs. 4.1, 4.2 e 4.5). Em WA de s22, as médias foram 14,76 e 14,72 e as MDA 1,77 e 1,76. A exceção é LD de s22, com média de 16,49 na gravação 1 e 20,23 na 2, coerente com a mudança de patamar perto do registro 600 vista na Figura 3.3.
- **s19: diferenças acentuadas em quatro das cinco atividades.** A média da gravação 2 foi muito menor que a da gravação 1 em GU (27,52 → 13,64), LD (28,00 → 14,64), SD (27,82 → 20,48) e WA (26,25 → 10,16). Em LD, a mediana caiu de 27,01 para 13,00 e o DP subiu de 4,41 para 8,45 (Figs. 4.1, 4.2 e 4.4). FA foi a exceção (23,99 e 22,11).
- **Por que s19 é diferente:** como registrado na seção 2, a gravação 1 de s19 é de 28/08/2024 e a gravação 2 de 04/09/2024, ou seja, de sessões diferentes. Em s21 e s22 as duas gravações são da mesma sessão. A mudança de sessão (posição de antenas, ambiente, pessoa) afeta o nível do par 20 mais do que a repetição da atividade.

**2. Pessoas diferentes realizando a mesma atividade: valores semelhantes ou diferentes?**

Diferentes, principalmente no nível. Na gravação 1 de GU, as médias de s19, s21 e s22 foram 27,52, 15,12 e 20,88, e os DP 4,15, 2,44 e 2,56 (Figs. 4.1 e 4.2). s21 e s22 tiveram DP e PP próximos (2,44 e 2,56; 23,56 e 21,85), mas suas médias diferiram 5,76 u.r. Na gravação 1, s19 teve a maior média nas cinco atividades e também a maior MDA (3,55 a 4,37, contra 1,52 a 2,94 de s21 e s22; Fig. 4.5): seu sinal muda mais de um registro para o seguinte, coerente com a série "espinhosa" vista nos painéis da seção 3.

**3. Uma mesma pessoa em atividades diferentes: quais características mais diferem?**

- **s21:** as médias de FA (18,66–18,88) superaram as de LD (13,12–13,45). A maior diferença ocorreu no **PP**: 11,48–12,49 em FA contra 27,45–29,02 em SD (Fig. 4.3). O maior DP de s21 foi na gravação 2 de SD (4,73) e o menor na gravação 1 de LD (1,80). A MDA mudou pouco entre atividades (1,73 a 2,94).
- **s22:** a média variou de 13,05 (SD) a 20,88 (GU) e o PP de 12,49 (WA) a 21,85 (GU).
- **s19:** a diferença entre suas duas sessões supera a diferença entre atividades, o que dificulta atribuir as variações à atividade.

Em resumo, nível (média e mediana) e extremos (PP) foram as características que mais variaram entre atividades de uma mesma pessoa; a MDA foi a mais estável.

**4. As atividades se sobrepõem? Isso dificulta distingui-las?**

Sim. As cinco características se sobrepõem entre as atividades (Figs. 4.1 a 4.5). A média de FA variou de 16,59 a 23,99, dentro da faixa de WA (10,16 a 26,25). GU e LD se sobrepuseram no DP entre 2,44 e 5,57 u.r. A MDA de todas as atividades ficou entre 1,31 e 4,37, com faixas quase coincidentes. Por isso, um limiar sobre uma única característica não separaria as atividades nestas 30 gravações. A diferença entre pessoas e sessões (item 2 e s19 no item 1) é da mesma ordem ou maior que a diferença entre atividades.

**Outra observação.** A MDA e o DP medem coisas diferentes. Em LD de s19, a gravação 2 teve DP maior que a 1 (8,45 contra 4,41), mas MDA menor (2,54 contra 4,37): o sinal ocupou uma faixa ampla ao longo da gravação, mas mudou pouco de um registro para o seguinte.

As conclusões se limitam às 30 gravações analisadas. A separação visual dos pontos não demonstra, por si só, que um classificador reconhecerá as atividades.

---

## 5. Gerar e analisar sinais sintéticos por EEMD

### 5.1–5.2 Conceitos e código de referência

- **EMD** (*Empirical Mode Decomposition*) decompõe uma série de forma adaptativa, sem bases fixas. A partir dos máximos e mínimos locais, interpola envoltórias superior e inferior e subtrai sua média repetidamente até extrair uma componente oscilatória.
- **IMF** (*Intrinsic Mode Function*) é cada componente extraída: oscila em torno de zero, com número de extremos e de cruzamentos por zero diferindo no máximo de um. A IMF1 tem as oscilações mais rápidas; as de ordem maior, oscilações cada vez mais lentas.
- **Resíduo** é o que sobra da série depois de retiradas as IMFs: a tendência ou nível de fundo, que muda lentamente. A série é igual à soma das IMFs mais o resíduo.
- **EEMD** (*Ensemble EMD*) repete a EMD em várias cópias do sinal com ruído branco adicionado e faz a média, ponto a ponto, das componentes de mesma ordem. O ruído ajuda a separar as escalas e reduz a "mistura de modos" da EMD.

Na dupla s19_FA (Figuras 5.1 e 5.2), a IMF1 de A concentra as variações registro a registro (cerca de ±5 u.r.), as IMF2 a IMF4 oscilações de dezenas de registros, e as IMF5 a IMF7 ondas lentas de centenas de registros, com menos de ±2 u.r. O resíduo de A fica perto de 24 u.r. (entre cerca de 23,7 e 24,8): é o nível de fundo da série.

O código da equipe (`secao5_eemd.py`) adapta três scripts dos autores, da pasta `Scripts`:

| Script dos autores | Mantido | Adaptado pela equipe |
|---|---|---|
| `imf_generator.py` (decomposição) | EEMD do PyEMD com 100 ensaios, `noise_seed(5)` e no máximo 7 IMFs. | Só o par 20 (os autores processam várias subportadoras); N da dupla em vez de 850 registros fixos; sem salvar arquivos `.npy` intermediários; IMFs e resíduo obtidos com `get_imfs_and_residue()`. |
| `imf_sample_builder.py` (seleção) | Alternância de origens por índice: IMF1 de A, IMF2 de B, IMF3 de A… | Usa só os índices de IMF presentes em A e em B; o resíduo não entra na alternância (os autores o tratam como a última "IMF"). |
| `dataset_constructor.py` (soma) | Soma das componentes selecionadas (trecho *SYNTHETIC DATASET GENERATION*). | Soma da média dos resíduos de A e B; sem a divisão de treino e teste. |

A origem e as alterações também estão descritas no início de `secao5_eemd.py`.

### 5.3 Duplas de gravações

Os 30 TXT formam 15 duplas, uma por participante e atividade, identificadas como `participante_atividade` (ex.: `s19_FA`). A gravação **A** é a de `ordem_selecao = 1` e a **B** a de `ordem_selecao = 2`. Para igualar os comprimentos, mantivemos os **primeiros N valores** de cada série, com N igual ao comprimento da mais curta. O corte é feito em cópias das séries na memória; os TXT originais não são alterados. Esse ajuste iguala os comprimentos, mas não alinha os instantes dos movimentos.

*Tabela 5.1 — Duplas: TXT de origem, quantidades originais, N utilizado e valores removidos (`resultados/duplas_eemd.csv`).*

| Dupla | TXT A | TXT B | Originais A | Originais B | N | Removidos A | Removidos B |
|---|---|---|---|---|---|---|---|
| s19_FA | csi_data_1724809062.txt | csi_data_1725413912.txt | 990 | 993 | 990 | 0 | 3 |
| s19_GU | csi_data_1724809846.txt | csi_data_1725414992.txt | 985 | 983 | 983 | 2 | 0 |
| s19_LD | csi_data_1724809773.txt | csi_data_1725414942.txt | 990 | 982 | 982 | 8 | 0 |
| s19_SD | csi_data_1724809477.txt | csi_data_1725413034.txt | 986 | 996 | 986 | 0 | 10 |
| s19_WA | csi_data_1724809318.txt | csi_data_1725416650.txt | 987 | 977 | 977 | 10 | 0 |
| s21_FA | csi_data_1726020381.txt | csi_data_1726020451.txt | 991 | 991 | 991 | 0 | 0 |
| s21_GU | csi_data_1726021903.txt | csi_data_1726022026.txt | 985 | 989 | 985 | 0 | 4 |
| s21_LD | csi_data_1726021848.txt | csi_data_1726021977.txt | 988 | 986 | 986 | 2 | 0 |
| s21_SD | csi_data_1726019371.txt | csi_data_1726019436.txt | 942 | 967 | 942 | 0 | 25 |
| s21_WA | csi_data_1726018420.txt | csi_data_1726018540.txt | 983 | 980 | 980 | 3 | 0 |
| s22_FA | csi_data_1726027482.txt | csi_data_1726027536.txt | 969 | 978 | 969 | 0 | 9 |
| s22_GU | csi_data_1726028622.txt | csi_data_1726028744.txt | 990 | 994 | 990 | 0 | 4 |
| s22_LD | csi_data_1726028574.txt | csi_data_1726028694.txt | 998 | 996 | 996 | 2 | 0 |
| s22_SD | csi_data_1726026566.txt | csi_data_1726026625.txt | 985 | 988 | 985 | 0 | 3 |
| s22_WA | csi_data_1726025695.txt | csi_data_1726025760.txt | 989 | 987 | 987 | 2 | 0 |

### 5.4 Decomposição e geração dos sinais sintéticos

Para cada dupla, o código:

1. aplica a EEMD **separadamente** às séries A e B, já com N valores;
2. seleciona IMFs alternadas das duas origens;
3. soma as IMFs selecionadas e a média dos resíduos, gerando um sinal sintético de N valores;
4. salva os 15 vetores em `resultados/sinais_sinteticos.npz`, com o identificador da dupla como chave.

**Biblioteca e configuração.** EMD-signal 1.6.4 (importada como PyEMD), classe `EEMD` com `trials=100`, `noise_width=0.05` (ruído gaussiano com desvio de 5% da amplitude pico a pico da série), `max_imf=7`, `separate_trends=True` e execução serial. A **semente aleatória 5** (`noise_seed(5)`, a mesma de `imf_generator.py`) é reiniciada antes de cada série, então a execução é reproduzível: duas execuções completas geraram resultados idênticos.

**Como a biblioteca entrega IMFs e resíduo.** Com `separate_trends=True`, `get_imfs_and_residue()` devolve as IMFs com a tendência média na última linha, mais um erro de fechamento. O código separa as IMFs e define o **resíduo** como tendência + erro de fechamento, que é exatamente a série menos a soma das IMFs. Em s19_FA, o erro de fechamento tem desvio de cerca de 0,1 u.r. (0,5% do pico a pico da série): é o ruído que os 100 ensaios não cancelaram totalmente e aparece como a oscilação fina no resíduo das Figuras 5.1 e 5.2.

**IMFs escolhidas e tratamento dos resíduos.** As 30 decomposições produziram 7 IMFs cada. Por isso, as 15 duplas usaram a mesma combinação:

> sintético = IMF1 A + IMF2 B + IMF3 A + IMF4 B + IMF5 A + IMF6 B + IMF7 A + (resíduo A + resíduo B) / 2

A média dos resíduos foi adicionada porque o resíduo carrega o nível de fundo da série (≈24 u.r. em s19_FA), enquanto as IMFs oscilam em torno de zero. Sem ele, o sinal sintético ficaria centrado em zero, com valores negativos que não fazem sentido como amplitude. A média usa os dois resíduos, sem favorecer nenhuma origem. **Regra para quantidades diferentes de IMFs:** o código usa apenas os índices presentes nas duas decomposições, mantendo a mesma alternância sem completar modos ausentes, e soma a média dos resíduos. A regra está implementada, mas não foi necessária, porque todas as séries deram 7 IMFs.

**Exemplo (s19_FA).** As séries A (`csi_data_1724809062.txt`, 990 valores) e B (`csi_data_1725413912.txt`, 993 valores, dos quais os 3 últimos foram removidos) foram decompostas separadamente por EEMD, ambas com N = 990. O sinal sintético foi formado por IMF1, IMF3, IMF5 e IMF7 de A, IMF2, IMF4 e IMF6 de B e a média dos resíduos de A e B. Ele tem 990 valores e está na chave `s19_FA` de `sinais_sinteticos.npz`.

### 5.5 Visualização

**Exemplo completo de decomposição (s19_FA).** As Figuras 5.1 e 5.2 mostram, para A e B, a série real do par 20 após o ajuste de comprimento, as 7 IMFs e o resíduo. O título identifica a dupla (participante s19, atividade FA) e o TXT de origem.

![Figura 5.1](resultados/figuras/decomposicao_s19_FA_A.png)

*Figura 5.1 — Decomposição EEMD da série real A de s19_FA (participante s19, atividade FA, `csi_data_1724809062.txt`, N = 990): série, IMF1 a IMF7 e resíduo.*

![Figura 5.2](resultados/figuras/decomposicao_s19_FA_B.png)

*Figura 5.2 — Decomposição EEMD da série real B de s19_FA (participante s19, atividade FA, `csi_data_1725413912.txt`, N = 990): série, IMF1 a IMF7 e resíduo.*

**Comparação entre reais e sintéticos (15 duplas).** As Figuras 5.3 a 5.17 (`resultados/figuras/comparacao_<dupla>.png`) têm três gráficos alinhados verticalmente: Real A, Real B e Sintético, todos com N valores. O eixo horizontal é o índice do registro e o vertical a amplitude em u.r., com os **mesmos limites nos dois eixos** nos três gráficos de cada figura. Os nomes dos TXT de origem estão nos títulos dos gráficos e nas legendas abaixo.

![Figura 5.3](resultados/figuras/comparacao_s19_FA.png)

*Figura 5.3 — s19_FA: Real A (`csi_data_1724809062.txt`), Real B (`csi_data_1725413912.txt`) e Sintético s19_FA, cada um com N = 990 valores do par 20.*

![Figura 5.4](resultados/figuras/comparacao_s19_GU.png)

*Figura 5.4 — s19_GU: Real A (`csi_data_1724809846.txt`), Real B (`csi_data_1725414992.txt`) e Sintético s19_GU, cada um com N = 983 valores do par 20.*

![Figura 5.5](resultados/figuras/comparacao_s19_LD.png)

*Figura 5.5 — s19_LD: Real A (`csi_data_1724809773.txt`), Real B (`csi_data_1725414942.txt`) e Sintético s19_LD, cada um com N = 982 valores do par 20.*

![Figura 5.6](resultados/figuras/comparacao_s19_SD.png)

*Figura 5.6 — s19_SD: Real A (`csi_data_1724809477.txt`), Real B (`csi_data_1725413034.txt`) e Sintético s19_SD, cada um com N = 986 valores do par 20.*

![Figura 5.7](resultados/figuras/comparacao_s19_WA.png)

*Figura 5.7 — s19_WA: Real A (`csi_data_1724809318.txt`), Real B (`csi_data_1725416650.txt`) e Sintético s19_WA, cada um com N = 977 valores do par 20.*

![Figura 5.8](resultados/figuras/comparacao_s21_FA.png)

*Figura 5.8 — s21_FA: Real A (`csi_data_1726020381.txt`), Real B (`csi_data_1726020451.txt`) e Sintético s21_FA, cada um com N = 991 valores do par 20.*

![Figura 5.9](resultados/figuras/comparacao_s21_GU.png)

*Figura 5.9 — s21_GU: Real A (`csi_data_1726021903.txt`), Real B (`csi_data_1726022026.txt`) e Sintético s21_GU, cada um com N = 985 valores do par 20.*

![Figura 5.10](resultados/figuras/comparacao_s21_LD.png)

*Figura 5.10 — s21_LD: Real A (`csi_data_1726021848.txt`), Real B (`csi_data_1726021977.txt`) e Sintético s21_LD, cada um com N = 986 valores do par 20.*

![Figura 5.11](resultados/figuras/comparacao_s21_SD.png)

*Figura 5.11 — s21_SD: Real A (`csi_data_1726019371.txt`), Real B (`csi_data_1726019436.txt`) e Sintético s21_SD, cada um com N = 942 valores do par 20.*

![Figura 5.12](resultados/figuras/comparacao_s21_WA.png)

*Figura 5.12 — s21_WA: Real A (`csi_data_1726018420.txt`), Real B (`csi_data_1726018540.txt`) e Sintético s21_WA, cada um com N = 980 valores do par 20.*

![Figura 5.13](resultados/figuras/comparacao_s22_FA.png)

*Figura 5.13 — s22_FA: Real A (`csi_data_1726027482.txt`), Real B (`csi_data_1726027536.txt`) e Sintético s22_FA, cada um com N = 969 valores do par 20.*

![Figura 5.14](resultados/figuras/comparacao_s22_GU.png)

*Figura 5.14 — s22_GU: Real A (`csi_data_1726028622.txt`), Real B (`csi_data_1726028744.txt`) e Sintético s22_GU, cada um com N = 990 valores do par 20.*

![Figura 5.15](resultados/figuras/comparacao_s22_LD.png)

*Figura 5.15 — s22_LD: Real A (`csi_data_1726028574.txt`), Real B (`csi_data_1726028694.txt`) e Sintético s22_LD, cada um com N = 996 valores do par 20.*

![Figura 5.16](resultados/figuras/comparacao_s22_SD.png)

*Figura 5.16 — s22_SD: Real A (`csi_data_1726026566.txt`), Real B (`csi_data_1726026625.txt`) e Sintético s22_SD, cada um com N = 985 valores do par 20.*

![Figura 5.17](resultados/figuras/comparacao_s22_WA.png)

*Figura 5.17 — s22_WA: Real A (`csi_data_1726025695.txt`), Real B (`csi_data_1726025760.txt`) e Sintético s22_WA, cada um com N = 987 valores do par 20.*

### 5.6 Características dos sinais comparados (`resultados/caracteristicas_emd.csv`)

As cinco características foram recalculadas para as três séries de cada dupla, usando os mesmos N valores: 30 séries reais ajustadas e 15 sintéticas, total de **45 linhas**. O CSV tem as colunas `id_dupla`, `participante`, `atividade`, `tipo` (`real_A`, `real_B` ou `sintetico`), `arquivo_A`, `arquivo_B`, `n_registros` e as cinco características, com os caminhos de A e B repetidos nas três linhas da dupla. A tabela completa está no **Anexo B**.

### 5.7 Interpretação dos resultados

**1. Quais comportamentos das séries reais aparecem no sinal sintético?**

Valores locais (média e desvio em blocos de 100 registros) calculados sobre as séries das Figuras 5.3, 5.4, 5.15 e 5.12:

- **s19_FA, registros 501–600 (Fig. 5.3):** o sintético oscila em torno de um nível entre A e B. Médias locais de 23,3 (A), 22,0 (B) e 22,6 (sintético); desvios de 3,2, 2,1 e 2,6 u.r.
- **s19_GU, registros 401–500 → 601–700 (Fig. 5.4):** a média de B cai de 17,1 para 5,5 u.r. e a de A sobe de 26,6 para 27,9. O sintético incorpora parte da queda de B, passando de 22,0 para 16,6 u.r., com menos contraste.
- **s22_LD, registros 401–500 → 701–800 (Fig. 5.15):** a média de A sobe de 13,9 para 20,5 u.r. (a mudança de patamar vista na seção 3) e a de B fica estável (21,8 → 21,0). O sintético acompanha a elevação de A, de 16,9 para 21,1 u.r.
- **s21_WA, registros 201–300 (Fig. 5.12):** as três médias são 16,7 u.r., mas o sintético tem menor dispersão local (3,1) que A (3,4) e B (3,9).

Em geral, o sintético herda o nível médio das duas origens (pela média dos resíduos) e as mudanças lentas de nível de uma delas (pelas IMFs de ordem alta). Os picos e quedas isolados das séries reais aparecem com menos intensidade.

**2. Para cada dupla, quais características do sintético ficaram próximas ou diferentes de A e B?**

Como critério descritivo, consideramos uma característica **próxima** quando o valor sintético difere no máximo 5% do valor da origem. Na Tabela 5.2, cada célula traz o valor sintético e as origens das quais ele ficou próximo: **A**, **B**, **AB** (ambas) ou **—** (diferença acima de 5% das duas).

*Tabela 5.2 — Valores sintéticos (u.r.) e proximidade com as origens ajustadas.*

| Dupla | Fig. | Média | Mediana | DP | PP | MDA |
|---|---|---|---|---|---|---|
| s19_FA | 5.3 | 23,00 (AB) | 22,32 (AB) | 3,28 (—) | 18,88 (B) | 3,98 (A) |
| s19_GU | 5.4 | 20,51 (—) | 20,43 (—) | 4,42 (—) | 27,27 (A) | 4,00 (A) |
| s19_LD | 5.5 | 21,24 (—) | 20,81 (—) | 5,77 (—) | 35,17 (—) | 4,38 (A) |
| s19_SD | 5.6 | 24,16 (—) | 23,85 (—) | 3,26 (—) | 23,27 (B) | 3,54 (A) |
| s19_WA | 5.7 | 18,06 (—) | 17,42 (—) | 4,57 (A) | 30,52 (—) | 4,10 (A) |
| s21_FA | 5.8 | 18,75 (AB) | 18,71 (AB) | 1,84 (—) | 9,74 (—) | 2,05 (AB) |
| s21_GU | 5.9 | 14,73 (A) | 14,47 (A) | 2,22 (—) | 16,47 (—) | 1,84 (A) |
| s21_LD | 5.10 | 13,25 (AB) | 13,10 (AB) | 1,71 (A) | 10,31 (—) | 1,76 (A) |
| s21_SD | 5.11 | 14,44 (AB) | 14,15 (AB) | 3,57 (—) | 22,04 (—) | 2,33 (A) |
| s21_WA | 5.12 | 16,07 (AB) | 15,80 (AB) | 3,07 (—) | 23,88 (B) | 2,89 (AB) |
| s22_FA | 5.13 | 16,60 (AB) | 16,59 (AB) | 1,46 (—) | 15,34 (—) | 1,49 (A) |
| s22_GU | 5.14 | 20,43 (AB) | 20,33 (AB) | 2,19 (—) | 15,56 (—) | 2,29 (AB) |
| s22_LD | 5.15 | 18,37 (—) | 18,00 (—) | 2,75 (—) | 16,72 (—) | 2,20 (AB) |
| s22_SD | 5.16 | 13,58 (AB) | 13,55 (A) | 1,69 (—) | 11,68 (—) | 1,74 (A) |
| s22_WA | 5.17 | 14,76 (AB) | 14,70 (AB) | 1,63 (—) | 11,54 (—) | 1,74 (AB) |

- **Nível (média e mediana):** a média ficou próxima das duas origens em 9 duplas (s19_FA, s21_FA, s21_LD, s21_SD, s21_WA, s22_FA, s22_GU, s22_SD e s22_WA) e só de A em s21_GU. Nas outras 5 (s19_GU, s19_LD, s19_SD, s19_WA e s22_LD), A e B têm níveis afastados e o sintético fica entre eles, longe dos dois. Em s19_WA, por exemplo, a média sintética foi 18,06 u.r., frente a 26,22 (A) e 10,16 (B). A mediana seguiu o mesmo padrão.
- **MDA:** próxima de A nas 15 duplas (em 5 delas, também de B). Isso é coerente com a IMF1, que domina a variação registro a registro e vem de A. Em s19_WA, a MDA de 4,10 ficou próxima da de A (3,94).
- **DP:** diferente das duas origens em 13 duplas. Nunca ficou acima das duas: foi menor que ambas em 7 duplas e ficou entre elas em 8. A soma de modos de séries diferentes, sem alinhamento, tende a atenuar a dispersão.
- **PP:** diferente das duas origens em 11 duplas. Foi menor que o das duas origens em 11 duplas, ficou entre elas em 3 e acima em 1. Pode diminuir bastante, como em s22_GU (15,56, contra 21,85 em A e 19,93 em B) e s22_WA (11,54, contra 12,49 e 19,36), ou aumentar, como em s19_LD (35,17, maior que 25,66 de A e 33,44 de B).

**3. Surgiram valores negativos ou amplitudes fora da faixa das séries reais?**

Nenhum dos 15 vetores teve valores negativos ou acima do máximo das duas séries reais da dupla. Três valores ficaram **abaixo do mínimo** da dupla:

| Dupla | Mínimo das séries reais (u.r.) | Registro (valor sintético, u.r.) |
|---|---|---|
| s19_FA (Fig. 5.3) | 15,556 | 154 (14,933) |
| s22_SD (Fig. 5.16) | 8,246 | 356 (7,533) e 358 (7,641) |

Os valores foram **mantidos**, sem recorte. Eles continuam positivos, então ainda são amplitudes possíveis, mas mostram que somar modos de duas origens pode criar extremos que não existiam em nenhuma delas: quando IMFs de A e de B estão em fase num mesmo trecho, suas oscilações se somam. Manter a saída permite medir esse efeito. As outras 13 duplas ficaram dentro da faixa das séries reais.

**4. Quais limitações foram observadas?**

- O sinal sintético usa um único par de CSI (o 20); o comportamento pode ser outro em outras subportadoras.
- A combinação é feita por **ordem de IMF**. IMFs de mesma ordem em A e B podem representar oscilações de escalas diferentes, porque a EMD é adaptativa a cada série.
- O corte nos primeiros N valores iguala os comprimentos, mas não alinha os movimentos. Sem anotação dos instantes, um evento de A pode ser somado a um trecho parado de B.
- Em s19, A e B vêm de sessões diferentes, com níveis muito diferentes. O sintético fica num nível intermediário que não corresponde a nenhuma das duas gravações.
- A EEMD com 100 ensaios deixa um ruído residual (erro de fechamento de ≈0,1 u.r. de desvio) e tem efeitos de borda no início e no fim das séries.
- A análise usa o índice do registro, não o tempo físico.
- As cinco características resumem só alguns aspectos do sinal. Semelhança visual ou estatística não comprova que os sintéticos melhoram o reconhecimento das atividades. Eles têm finalidade exploratória nesta etapa: seu uso em treinamento na Parte 2 dependerá da divisão entre treinamento, validação e teste, e só gravações de treinamento poderão originar sintéticos.

---

## 6. Entrega e reprodução

O comando `python executar_parte_1.py` executa as seções 1 a 5 e confere os entregáveis. Na execução final, todos os itens foram conferidos sem divergência:

| Item | Esperado | Obtido |
|---|---|---|
| `inventario_gravacoes.csv` | 1.647 linhas | 1.647 |
| `selecao_30_gravacoes.csv` | 30 linhas | 30 |
| `caracteristicas_reais.csv` | 30 linhas | 30 |
| `caracteristicas_emd.csv` | 45 linhas | 45 |
| `sinais_sinteticos.npz` | 15 vetores, cada um com o N da dupla | 15 vetores, com os N da Tabela 5.1 |
| Figuras | seções 3, 4 e 5 | 5 painéis (seção 3), 5 gráficos (seção 4), 2 decomposições e 15 comparações (seção 5): 27 PNG |

As contagens não incluem o cabeçalho. Como a semente da EEMD é fixa, a execução repetida gera os mesmos arquivos. Os participantes (s19, s21, s22), as atividades (FA, GU, LD, SD, WA), os TXT (`caminho_txt`) e as duplas (`participante_atividade`) são identificados da mesma forma no relatório, no código e nos arquivos de resultados.

---

## Conclusões e limitações

- **Base:** os dados estão íntegros. São 1.647 gravações de 22 participantes, todas no formato correto, o que confere com o artigo.
- **Seleção:** as 30 gravações da equipe foram escolhidas sem nenhum descarte.
- **Pares sem informação:** os pares 1, 2 e 28–38 são constantes ou nulos e não trazem informação útil.
- **Variabilidade:** no par 20, as diferenças entre pessoas e entre sessões são da mesma ordem ou maiores que as diferenças entre atividades. O caso mais forte é s19, cujas duas gravações vêm de sessões com uma semana de intervalo e diferem muito em nível em quatro atividades.
- **Características:** média, mediana e PP foram as que mais variaram entre atividades; a MDA foi a mais estável. As cinco se sobrepõem entre as atividades, então nenhuma isolada separa as classes nestas gravações.
- **Sinais sintéticos:** a recombinação por EEMD preservou o nível médio quando A e B tinham níveis parecidos (s21 e s22) e a MDA em todas as duplas. O DP e o PP mudaram na maioria das duplas. Três valores ficaram abaixo do mínimo real, sem valores negativos.
- **Limitações:** um único par de CSI; 30 gravações de 3 participantes; sem anotação do instante dos movimentos; corte que não alinha os eventos; combinação de IMFs por ordem; uma única configuração de EEMD. Os sinais sintéticos são exploratórios e não foi avaliado se melhoram a classificação.

## Referências

1. ARMENTA-GARCIA, J. A. et al. *Tools and Methods for Achieving Wi-Fi Sensing in Embedded Devices*. Sensors, v. 25, n. 19, art. 6220, 2025. https://doi.org/10.3390/s25196220
2. Repositório *Embedded_WiFi_Sensing* (arquivo `Embedded_WiFi_Sensing-main.zip` fornecido pelo professor), https://github.com/AlbanyArmenta0711/Embedded_WiFi_Sensing. Utilizados como referência e adaptados: `Datasets/Activity`; `Scripts/CSI.py` (função `get_amps`, cálculo das amplitudes); `Scripts/imf_generator.py` (EEMD); `Scripts/imf_sample_builder.py` (alternância de IMFs); `Scripts/dataset_constructor.py` (soma das componentes).
3. WU, Z.; HUANG, N. E. *Ensemble Empirical Mode Decomposition: A Noise-Assisted Data Analysis Method*. Advances in Adaptive Data Analysis, v. 1, n. 1, p. 1–41, 2009. https://doi.org/10.1142/S1793536909000047
4. LASZUK, D. *PyEMD: Python implementation of Empirical Mode Decomposition* (pacote EMD-signal 1.6.4). https://github.com/laszukdawid/PyEMD

---

## Anexo A — Características das 30 séries reais completas (par 20)

Valores em u.r., com 4 casas decimais. A coluna "Ordem" é a `ordem_selecao` (1 = gravação A, 2 = gravação B na seção 5). Caminhos relativos a `Datasets/Activity/`.

| Participante | Atividade | Ordem | TXT | N | Média | Mediana | DP | PP | MDA |
|---|---|---|---|---|---|---|---|---|---|
| s19 | FA | 1 | FA/s19/csi_data_1724809062.txt | 990 | 23,9887 | 22,8254 | 3,8511 | 21,4437 | 3,9338 |
| s19 | FA | 2 | FA/s19/csi_data_1725413912.txt | 993 | 22,1087 | 21,9317 | 2,3733 | 19,2078 | 2,0042 |
| s19 | GU | 1 | GU/s19/csi_data_1724809846.txt | 985 | 27,5205 | 26,2488 | 4,1480 | 26,0841 | 3,9586 |
| s19 | GU | 2 | GU/s19/csi_data_1725414992.txt | 983 | 13,6438 | 13,6015 | 5,5715 | 35,7771 | 2,9486 |
| s19 | LD | 1 | LD/s19/csi_data_1724809773.txt | 990 | 27,9984 | 27,0093 | 4,4055 | 25,6583 | 4,3685 |
| s19 | LD | 2 | LD/s19/csi_data_1725414942.txt | 982 | 14,6378 | 13,0000 | 8,4517 | 33,4384 | 2,5364 |
| s19 | SD | 1 | SD/s19/csi_data_1724809477.txt | 986 | 27,8232 | 27,2029 | 3,8349 | 25,2761 | 3,5504 |
| s19 | SD | 2 | SD/s19/csi_data_1725413034.txt | 996 | 20,4828 | 20,2485 | 2,6704 | 24,2973 | 2,0561 |
| s19 | WA | 1 | WA/s19/csi_data_1724809318.txt | 987 | 26,2471 | 25,4558 | 4,4152 | 26,3188 | 3,9571 |
| s19 | WA | 2 | WA/s19/csi_data_1725416650.txt | 977 | 10,1588 | 9,2195 | 5,5213 | 35,3836 | 3,3863 |
| s21 | FA | 1 | FA/s21/csi_data_1726020381.txt | 991 | 18,8784 | 18,6011 | 1,9570 | 11,4840 | 2,0872 |
| s21 | FA | 2 | FA/s21/csi_data_1726020451.txt | 991 | 18,6641 | 18,3848 | 2,0337 | 12,4913 | 2,0823 |
| s21 | GU | 1 | GU/s21/csi_data_1726021903.txt | 985 | 15,1161 | 14,8661 | 2,4400 | 23,5606 | 1,8863 |
| s21 | GU | 2 | GU/s21/csi_data_1726022026.txt | 989 | 13,6844 | 13,6015 | 2,5180 | 17,5610 | 1,9475 |
| s21 | LD | 1 | LD/s21/csi_data_1726021848.txt | 988 | 13,1160 | 12,8062 | 1,7969 | 11,3054 | 1,7349 |
| s21 | LD | 2 | LD/s21/csi_data_1726021977.txt | 986 | 13,4453 | 13,1529 | 2,0562 | 13,9754 | 1,9209 |
| s21 | SD | 1 | SD/s21/csi_data_1726019371.txt | 942 | 14,9231 | 14,5602 | 3,2536 | 27,4456 | 2,3458 |
| s21 | SD | 2 | SD/s21/csi_data_1726019436.txt | 967 | 14,1565 | 14,4222 | 4,7259 | 29,0167 | 2,1910 |
| s21 | WA | 1 | WA/s21/csi_data_1726018420.txt | 983 | 16,2690 | 16,0000 | 3,5307 | 27,7805 | 2,9384 |
| s21 | WA | 2 | WA/s21/csi_data_1726018540.txt | 980 | 15,8210 | 15,5242 | 3,3639 | 23,7996 | 2,7861 |
| s22 | FA | 1 | FA/s22/csi_data_1726027482.txt | 969 | 16,5907 | 16,5529 | 1,7519 | 18,8667 | 1,5210 |
| s22 | FA | 2 | FA/s22/csi_data_1726027536.txt | 978 | 16,6016 | 16,5529 | 1,2870 | 16,3019 | 1,3145 |
| s22 | GU | 1 | GU/s22/csi_data_1726028622.txt | 990 | 20,8757 | 20,8087 | 2,5614 | 21,8492 | 2,2644 |
| s22 | GU | 2 | GU/s22/csi_data_1726028744.txt | 994 | 20,0847 | 20,1246 | 2,5169 | 19,9326 | 2,3600 |
| s22 | LD | 1 | LD/s22/csi_data_1726028574.txt | 998 | 16,4949 | 15,6525 | 3,8262 | 20,1678 | 2,1832 |
| s22 | LD | 2 | LD/s22/csi_data_1726028694.txt | 996 | 20,2319 | 20,1246 | 2,5063 | 20,4746 | 2,2364 |
| s22 | SD | 1 | SD/s22/csi_data_1726026566.txt | 985 | 13,9721 | 13,6015 | 1,7813 | 13,7765 | 1,7664 |
| s22 | SD | 2 | SD/s22/csi_data_1726026625.txt | 988 | 13,0456 | 12,6491 | 2,1208 | 16,9515 | 1,6500 |
| s22 | WA | 1 | WA/s22/csi_data_1726025695.txt | 989 | 14,7586 | 14,7648 | 1,8140 | 12,4891 | 1,7685 |
| s22 | WA | 2 | WA/s22/csi_data_1726025760.txt | 987 | 14,7212 | 14,7648 | 1,8617 | 19,3607 | 1,7575 |

## Anexo B — Características das 45 séries da comparação por EEMD

Valores em u.r., com 4 casas decimais, calculados com os mesmos N valores nas três séries de cada dupla. Os TXT de A e B de cada dupla estão na Tabela 5.1 e em `caracteristicas_emd.csv`.

| id_dupla | Tipo | N | Média | Mediana | DP | PP | MDA |
|---|---|---|---|---|---|---|---|
| s19_FA | real_A | 990 | 23,9887 | 22,8254 | 3,8511 | 21,4437 | 3,9338 |
| s19_FA | real_B | 990 | 22,1132 | 21,9317 | 2,3754 | 19,2078 | 2,0076 |
| s19_FA | sintetico | 990 | 22,9988 | 22,3193 | 3,2824 | 18,8806 | 3,9827 |
| s19_GU | real_A | 983 | 27,5127 | 26,2488 | 4,1486 | 26,0841 | 3,9657 |
| s19_GU | real_B | 983 | 13,6438 | 13,6015 | 5,5715 | 35,7771 | 2,9486 |
| s19_GU | sintetico | 983 | 20,5118 | 20,4305 | 4,4162 | 27,2749 | 4,0005 |
| s19_LD | real_A | 982 | 28,0028 | 27,0000 | 4,4218 | 25,6583 | 4,3835 |
| s19_LD | real_B | 982 | 14,6378 | 13,0000 | 8,4517 | 33,4384 | 2,5364 |
| s19_LD | sintetico | 982 | 21,2416 | 20,8142 | 5,7672 | 35,1741 | 4,3812 |
| s19_SD | real_A | 986 | 27,8232 | 27,2029 | 3,8349 | 25,2761 | 3,5504 |
| s19_SD | real_B | 986 | 20,4919 | 20,2485 | 2,6785 | 24,2973 | 2,0567 |
| s19_SD | sintetico | 986 | 24,1593 | 23,8511 | 3,2628 | 23,2743 | 3,5404 |
| s19_WA | real_A | 977 | 26,2246 | 25,3180 | 4,4108 | 26,3188 | 3,9441 |
| s19_WA | real_B | 977 | 10,1588 | 9,2195 | 5,5213 | 35,3836 | 3,3863 |
| s19_WA | sintetico | 977 | 18,0570 | 17,4229 | 4,5680 | 30,5238 | 4,1045 |
| s21_FA | real_A | 991 | 18,8784 | 18,6011 | 1,9570 | 11,4840 | 2,0872 |
| s21_FA | real_B | 991 | 18,6641 | 18,3848 | 2,0337 | 12,4913 | 2,0823 |
| s21_FA | sintetico | 991 | 18,7509 | 18,7096 | 1,8389 | 9,7418 | 2,0461 |
| s21_GU | real_A | 985 | 15,1161 | 14,8661 | 2,4400 | 23,5606 | 1,8863 |
| s21_GU | real_B | 985 | 13,6820 | 13,6015 | 2,5191 | 17,5610 | 1,9504 |
| s21_GU | sintetico | 985 | 14,7337 | 14,4713 | 2,2203 | 16,4730 | 1,8390 |
| s21_LD | real_A | 986 | 13,1187 | 12,9031 | 1,7977 | 11,3054 | 1,7367 |
| s21_LD | real_B | 986 | 13,4453 | 13,1529 | 2,0562 | 13,9754 | 1,9209 |
| s21_LD | sintetico | 986 | 13,2479 | 13,0955 | 1,7109 | 10,3072 | 1,7613 |
| s21_SD | real_A | 942 | 14,9231 | 14,5602 | 3,2536 | 27,4456 | 2,3458 |
| s21_SD | real_B | 942 | 14,1782 | 14,5602 | 4,7803 | 29,0167 | 2,2008 |
| s21_SD | sintetico | 942 | 14,4423 | 14,1487 | 3,5694 | 22,0428 | 2,3261 |
| s21_WA | real_A | 980 | 16,2678 | 16,0000 | 3,5354 | 27,7805 | 2,9428 |
| s21_WA | real_B | 980 | 15,8210 | 15,5242 | 3,3639 | 23,7996 | 2,7861 |
| s21_WA | sintetico | 980 | 16,0704 | 15,7974 | 3,0737 | 23,8821 | 2,8928 |
| s22_FA | real_A | 969 | 16,5907 | 16,5529 | 1,7519 | 18,8667 | 1,5210 |
| s22_FA | real_B | 969 | 16,6095 | 16,5529 | 1,2852 | 16,3019 | 1,3140 |
| s22_FA | sintetico | 969 | 16,5958 | 16,5853 | 1,4579 | 15,3406 | 1,4897 |
| s22_GU | real_A | 990 | 20,8757 | 20,8087 | 2,5614 | 21,8492 | 2,2644 |
| s22_GU | real_B | 990 | 20,0582 | 20,1246 | 2,4679 | 19,9326 | 2,3582 |
| s22_GU | sintetico | 990 | 20,4331 | 20,3276 | 2,1931 | 15,5612 | 2,2868 |
| s22_LD | real_A | 996 | 16,4856 | 15,6525 | 3,8243 | 20,1678 | 2,1870 |
| s22_LD | real_B | 996 | 20,2319 | 20,1246 | 2,5063 | 20,4746 | 2,2364 |
| s22_LD | sintetico | 996 | 18,3707 | 17,9997 | 2,7481 | 16,7234 | 2,2045 |
| s22_SD | real_A | 985 | 13,9721 | 13,6015 | 1,7813 | 13,7765 | 1,7664 |
| s22_SD | real_B | 985 | 13,0472 | 12,6491 | 2,1238 | 16,9515 | 1,6531 |
| s22_SD | sintetico | 985 | 13,5751 | 13,5512 | 1,6921 | 11,6794 | 1,7449 |
| s22_WA | real_A | 987 | 14,7556 | 14,7648 | 1,8108 | 12,4891 | 1,7642 |
| s22_WA | real_B | 987 | 14,7212 | 14,7648 | 1,8617 | 19,3607 | 1,7575 |
| s22_WA | sintetico | 987 | 14,7624 | 14,6998 | 1,6319 | 11,5387 | 1,7355 |
