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

![Figura 3.1 - FA](../equipe_14_secoes_1a5/resultados/figuras/secao3_painel_1_FA.png)

*Figura 3.1 — Atividade FA (queda), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.2 - GU](../equipe_14_secoes_1a5/resultados/figuras/secao3_painel_2_GU.png)

*Figura 3.2 — Atividade GU (levantar-se), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.3 - LD](../equipe_14_secoes_1a5/resultados/figuras/secao3_painel_3_LD.png)

*Figura 3.3 — Atividade LD (deitar-se), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.4 - SD](../equipe_14_secoes_1a5/resultados/figuras/secao3_painel_4_SD.png)

*Figura 3.4 — Atividade SD (sentar-se), gravações de ordem_selecao = 1 de s19, s21 e s22: séries do par 20 (acima) e mapas de calor dos 64 pares (abaixo).*

![Figura 3.5 - WA](../equipe_14_secoes_1a5/resultados/figuras/secao3_painel_5_WA.png)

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

Nesta seção, o script `secao4_caracteristicas.py` resume cada uma das 30 gravações selecionadas na seção 2 por meio de cinco características. Os cálculos usam as amplitudes do par 20 obtidas na seção 3. Cada gravação é tratada como uma série independente, com todos os seus registros na ordem original e sem normalização, suavização ou corte temporal. Assim, as características da gravação 1 de queda (FA) de s19, que tem 990 registros, são calculadas sobre esses 990 valores, e nenhuma série é concatenada com a de outro arquivo. Como os 30 TXT já tinham passado pela verificação de formato da seção 1 sem nenhum erro, não foi preciso substituir arquivos.

Para uma série com N amplitudes, as cinco características são as seguintes.

A **média** é a soma das amplitudes dividida por N. Ela indica o nível em torno do qual o sinal se manteve durante a gravação e permite comparar esse patamar entre pessoas, atividades e sessões.

A **mediana** é o valor central das amplitudes ordenadas (ou a média dos dois valores centrais, quando N é par). Ela também descreve o nível típico do sinal, mas é menos afetada por picos e quedas isolados. Quando média e mediana se afastam, há indício de assimetria ou de valores extremos na série.

O **desvio padrão (DP)** é a raiz da média dos quadrados das diferenças entre cada amplitude e a média, com divisor N (`np.std(..., ddof=0)`). Ele mede quanto as amplitudes se espalham em torno da média ao longo de toda a gravação, ou seja, a dispersão global do sinal.

A **amplitude pico a pico (PP)** é a diferença entre a maior e a menor amplitude da série (`np.ptp`). Para [2, 5, 3, 8], por exemplo, ela vale 8 − 2 = 6. Ela mostra a extensão total dos valores observados, mas, por depender apenas dos dois extremos, é sensível a eventos isolados.

A **média das diferenças absolutas entre registros consecutivos (MDA)** é a soma de |x<sub>i+1</sub> − x<sub>i</sub>| dividida por N − 1. Para [2, 5, 3, 8], ela vale (3 + 2 + 5)/3 ≈ 3,33. Ela indica quanto a amplitude muda, em média, de um registro para o seguinte, e ajuda a distinguir sinais "agitados" de sinais que variam devagar. Trata-se de uma variação por registro, e não por segundo.

Antes de processar as gravações, o script confere as fórmulas com os exemplos do enunciado (PP = 6 e MDA ≈ 3,33 para [2, 5, 3, 8]).

### 4.4 Resultados (`resultados/caracteristicas_reais.csv`)

O arquivo `caracteristicas_reais.csv` tem 30 linhas de dados, uma para cada gravação (3 participantes × 5 atividades × 2 gravações), além do cabeçalho. As colunas são `participante`, `atividade`, `caminho_txt`, `n_registros`, `media`, `mediana`, `desvio_padrao`, `pico_a_pico` e `media_diferencas_absolutas`. A tabela abaixo reproduz, como exemplo, a primeira linha, e a tabela completa, com o TXT correspondente a cada linha, está no **Anexo A**.

| participante | atividade | caminho_txt | n_registros | media | desvio_padrao | pico_a_pico |
|---|---|---|---|---|---|---|
| s19 | FA | Datasets/Activity/FA/s19/csi_data_1724809062.txt | 990 | 23,9887 | 3,8511 | 21,4437 |

Essa linha resume apenas a série de amplitudes do par 20 de uma única gravação de queda de s19 e, portanto, não representa os demais pares de CSI nem as outras gravações de s19.

### 4.5 Gráficos comparativos

As Figuras 4.1 a 4.5 (`resultados/figuras/caracteristica_<nome>.png`) apresentam uma característica cada. No eixo horizontal estão as cinco atividades (FA, GU, LD, SD e WA), cada uma indicada uma única vez, e no eixo vertical está o valor da característica, em unidades relativas (u.r.). Cada ponto corresponde a uma gravação, de modo que cada atividade reúne seis pontos e cada gráfico, 30. A cor identifica o participante (s19 em azul, s21 em vermelho e s22 em verde) e é a mesma nos cinco gráficos, enquanto o símbolo distingue a primeira gravação selecionada (círculo) da segunda (losango). Dentro de cada atividade, os pontos foram levemente deslocados na horizontal para não se sobreporem.

![Figura 4.1](../equipe_14_secoes_1a5/resultados/figuras/caracteristica_media.png)

*Figura 4.1 — Média das amplitudes do par 20 nas 30 gravações.*

![Figura 4.2](../equipe_14_secoes_1a5/resultados/figuras/caracteristica_desvio_padrao.png)

*Figura 4.2 — Desvio padrão (divisor N) das amplitudes do par 20.*

![Figura 4.3](../equipe_14_secoes_1a5/resultados/figuras/caracteristica_pico_a_pico.png)

*Figura 4.3 — Amplitude pico a pico das amplitudes do par 20.*

![Figura 4.4](../equipe_14_secoes_1a5/resultados/figuras/caracteristica_mediana.png)

*Figura 4.4 — Mediana das amplitudes do par 20.*

![Figura 4.5](../equipe_14_secoes_1a5/resultados/figuras/caracteristica_media_diferencas_absolutas.png)

*Figura 4.5 — Média das diferenças absolutas entre registros consecutivos do par 20.*

### 4.6 Interpretação dos resultados

**1. Duas gravações da mesma pessoa e atividade apresentam características semelhantes ou diferenças acentuadas?**

A resposta depende do participante. Para s21 e s22, as duas gravações de uma mesma atividade costumam ter nível e MDA parecidos, enquanto o DP e a PP variam um pouco mais. Na queda (FA) de s21, por exemplo, as duas gravações ficaram próximas na média (18,88 e 18,66), no DP (1,96 e 2,03) e na MDA (2,09 e 2,08), como se vê nas Figuras 4.1, 4.2 e 4.5. Em WA de s22, as médias foram 14,76 e 14,72 e as MDA, 1,77 e 1,76. Já em SD de s21, apesar de médias próximas, o DP passou de 3,25 para 4,73. A principal exceção nesses dois participantes é LD de s22, cuja média subiu de 16,49 na primeira gravação para 20,23 na segunda, o que é coerente com a mudança de patamar perto do registro 600 observada na Figura 3.3.

Em s19, por outro lado, as duas gravações diferem de forma acentuada em quatro das cinco atividades. A média da segunda gravação foi muito menor que a da primeira em GU (27,52 contra 13,64), LD (28,00 contra 14,64), SD (27,82 contra 20,48) e WA (26,25 contra 10,16). Em LD, a mediana caiu de 27,01 para 13,00 e o DP subiu de 4,41 para 8,45 (Figuras 4.1, 4.2 e 4.4). Apenas a queda manteve médias próximas (23,99 e 22,11). Uma explicação provável está nas datas: como registrado na seção 2, a primeira gravação de s19 é de 28/08/2024 e a segunda, de 04/09/2024, enquanto as duas gravações de s21 e de s22 vêm da mesma sessão. Mudanças entre sessões, como a posição das antenas, o ambiente ou a própria pessoa, parecem afetar o nível do par 20 mais do que a repetição da atividade.

**2. Pessoas diferentes realizando a mesma atividade apresentam valores semelhantes ou diferentes?**

Os valores diferem entre participantes, sobretudo no nível do sinal. Na primeira gravação de GU, as médias de s19, s21 e s22 foram 27,52, 15,12 e 20,88, e os DP, 4,15, 2,44 e 2,56 (Figuras 4.1 e 4.2). Mesmo quando a dispersão é parecida, o nível pode mudar: s21 e s22 tiveram DP próximos nessa atividade (2,44 e 2,56), assim como PP próximas (23,56 e 21,85), mas suas médias ficaram 5,76 u.r. distantes. s19 se destaca dos demais: em sua primeira gravação, teve a maior média nas cinco atividades e também a maior MDA, entre 3,55 e 4,37, contra 1,52 a 2,94 nas primeiras gravações de s21 e s22 (Figura 4.5). Ou seja, o sinal de s19 muda mais de um registro para o seguinte, o que concorda com o aspecto "espinhoso" das suas séries nos painéis da seção 3.

**3. Uma mesma pessoa realizando atividades diferentes: quais características apresentam maior diferença?**

Como as características têm escalas diferentes, a comparação considerou tanto a diferença absoluta quanto a relativa entre a atividade de menor e a de maior valor, usando a média das duas gravações de cada atividade. Em valores absolutos, a média e a PP foram as que mais se afastaram. Para s21, a média foi de 13,28 em LD a 18,77 em FA, e a PP, de 11,99 em FA a 28,23 em SD, uma diferença de mais de 16 u.r. (Figuras 4.1 e 4.3). Para s22, a média foi de 13,51 em SD a 20,48 em GU, e a PP, de 15,36 em SD a 20,89 em GU.

Em termos relativos, porém, a característica que mais mudou entre atividades foi o DP, que praticamente dobrou da atividade mais estável para a mais dispersa nos três participantes: de 1,93 (LD) a 3,99 (SD) em s21, de 1,52 (FA) a 3,17 (LD) em s22 e de 3,11 (FA) a 6,43 (LD) em s19 (Figura 4.2). Em s21, a PP também mais que dobrou de FA para SD. A MDA foi a característica que menos variou em valor absoluto, com diferença inferior a 1,1 u.r. em todos os participantes (Figura 4.5). No caso de s19, a diferença entre as duas sessões é maior que a diferença entre atividades, o que torna difícil atribuir essas variações à atividade em si.

**4. As atividades apresentam valores sobrepostos? Isso dificulta distingui-las?**

Sim. Nas cinco características, os valores de atividades diferentes se sobrepõem (Figuras 4.1 a 4.5). A média de FA variou de 16,59 a 23,99, intervalo inteiramente contido na faixa de WA (10,16 a 26,25). GU e LD se sobrepuseram no DP entre 2,44 e 5,57 u.r., e a MDA de todas as atividades ficou entre 1,31 e 4,37, com faixas quase coincidentes. Portanto, nestas 30 gravações, um limiar aplicado a uma única característica não separaria as atividades. Além disso, como mostrado nas respostas 1 e 2, a diferença entre pessoas e entre sessões é da mesma ordem ou maior que a diferença entre atividades, o que reforça essa dificuldade.

Vale notar ainda que a MDA e o DP medem aspectos distintos do sinal. Em LD de s19, a segunda gravação teve DP maior que a primeira (8,45 contra 4,41), mas MDA menor (2,54 contra 4,37): o sinal percorreu uma faixa ampla ao longo da gravação, mas mudou pouco de um registro para o seguinte.

Essas conclusões se limitam às 30 gravações analisadas. Além disso, a separação visual dos pontos nos gráficos não demonstra, por si só, que um classificador reconheceria corretamente as atividades.

---

## 5. Gerar e analisar sinais sintéticos por EEMD

### 5.1–5.2 Conceitos e código de referência

O objetivo desta seção é gerar, para cada participante e atividade, um sinal sintético a partir de duas gravações reais e compará-lo com elas. A técnica usada pelos autores do artigo para isso é a EEMD, uma variante da EMD, e por isso convém apresentar brevemente os conceitos envolvidos.

A **EMD** (*Empirical Mode Decomposition*) decompõe uma série de forma adaptativa, sem recorrer a bases fixas como senos e cossenos. A partir dos máximos e mínimos locais do sinal, ela interpola uma envoltória superior e outra inferior e subtrai a média dessas envoltórias, repetindo o processo até isolar uma componente oscilatória. Cada componente extraída dessa forma é uma **IMF** (*Intrinsic Mode Function*): uma oscilação em torno de zero em que o número de extremos e o de cruzamentos por zero diferem no máximo em um. A IMF1 reúne as oscilações mais rápidas, e as IMFs de ordem maior representam oscilações cada vez mais lentas. O que sobra depois de retiradas todas as IMFs é o **resíduo**, que corresponde à tendência ou ao nível de fundo da série, de variação lenta. Assim, a série original é exatamente a soma das IMFs com o resíduo. A **EEMD** (*Ensemble EMD*) repete a EMD sobre várias cópias do sinal, cada uma com um ruído branco diferente adicionado, e faz a média, ponto a ponto, das componentes de mesma ordem. O ruído ajuda a separar melhor as escalas de oscilação e reduz a chamada "mistura de modos", em que uma mesma IMF da EMD acaba reunindo oscilações de escalas muito diferentes.

A dupla s19_FA (Figuras 5.1 e 5.2) ilustra esses conceitos. Na gravação A, a IMF1 concentra as variações de um registro para o seguinte, com picos de até cerca de 8 u.r. Já as IMF2 a IMF4 descrevem oscilações que duram dezenas de registros, enquanto as IMF5 a IMF7 são ondas lentas, de centenas de registros, com menos de 2 u.r. de amplitude. O resíduo de A permanece entre 23,6 e 24,8 u.r. e representa o nível de fundo da série.

O código da equipe, `secao5_eemd.py`, adapta três scripts dos autores localizados na pasta `Scripts`. A tabela abaixo resume o que foi mantido e o que foi alterado em cada um, e a mesma descrição está no início do próprio script.

| Script dos autores | Mantido | Adaptado pela equipe |
|---|---|---|
| `imf_generator.py` (decomposição) | EEMD do PyEMD com 100 ensaios, `noise_seed(5)` e no máximo 7 IMFs. | Apenas o par 20, enquanto os autores processam várias subportadoras. Comprimento N da dupla no lugar dos 850 registros fixos. Nenhum arquivo `.npy` intermediário salvo. Uso de `separate_trends=True` e de `get_imfs_and_residue()` para obter as IMFs e o resíduo separadamente. |
| `imf_sample_builder.py` (seleção) | Alternância de origens por índice: IMF1 de A, IMF2 de B, IMF3 de A, e assim por diante. | Apenas os índices de IMF presentes em A e em B são usados, e o resíduo fica fora da alternância (os autores o tratam como a última "IMF"). |
| `dataset_constructor.py` (soma) | Soma das componentes selecionadas, como no trecho *SYNTHETIC DATASET GENERATION*. | Acrescenta-se a média dos resíduos de A e B, e a divisão em treino e teste não é executada. |

### 5.3 Duplas de gravações

Os 30 TXT selecionados formam 15 duplas, uma para cada combinação de participante e atividade, identificadas no formato `participante_atividade` (por exemplo, `s19_FA`). Em cada dupla, a gravação **A** é a de `ordem_selecao = 1` e a gravação **B** é a de `ordem_selecao = 2`, de modo que nenhuma dupla mistura participantes ou atividades. Como as duas séries raramente têm o mesmo tamanho, foram mantidos os **primeiros N valores** de cada uma, sendo N o comprimento da mais curta. Esse corte é feito em cópias das séries na memória, sem alterar os TXT originais. Vale lembrar que o ajuste iguala os comprimentos, mas não alinha os instantes em que os movimentos acontecem em A e em B.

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

Para cada dupla, o código aplica a EEMD separadamente às séries A e B, já com N valores, seleciona IMFs alternadas das duas origens e soma essas IMFs com a média dos resíduos, obtendo um sinal sintético de N valores. Ao final, os 15 vetores são salvos em `resultados/sinais_sinteticos.npz`, cada um sob a chave da sua dupla.

**Biblioteca e configuração.** A decomposição usa a biblioteca EMD-signal, versão 1.6.4 (importada como PyEMD), por meio da classe `EEMD` com `trials=100`, `noise_width=0.05` (ruído gaussiano com desvio de 5% da amplitude pico a pico da série), `max_imf=7`, `separate_trends=True` e execução serial. A semente aleatória é 5 (`noise_seed(5)`), a mesma de `imf_generator.py`, e é reiniciada antes de cada série. Com isso, a execução é reproduzível: duas execuções completas geraram resultados idênticos.

**Como a biblioteca entrega IMFs e resíduo.** Com `separate_trends=True`, o método `get_imfs_and_residue()` devolve uma matriz com as IMFs e, na última linha, a tendência média, além de um erro de fechamento. O código separa as IMFs e define o resíduo como a soma da tendência com esse erro de fechamento, o que equivale exatamente à série menos a soma das IMFs. Em s19_FA, o erro de fechamento tem desvio padrão de cerca de 0,1 u.r., ou 0,5% da amplitude pico a pico da série. Ele corresponde ao ruído que os 100 ensaios não conseguiram cancelar totalmente e aparece como a oscilação fina visível no resíduo das Figuras 5.1 e 5.2.

**IMFs escolhidas e tratamento dos resíduos.** Todas as 30 decomposições produziram 7 IMFs, de modo que as 15 duplas usaram a mesma combinação:

> sintético = IMF1 A + IMF2 B + IMF3 A + IMF4 B + IMF5 A + IMF6 B + IMF7 A + (resíduo A + resíduo B) / 2

A média dos resíduos foi incluída porque é o resíduo que carrega o nível de fundo da série (cerca de 24 u.r. em s19_FA), enquanto as IMFs oscilam em torno de zero. Sem ele, o sinal sintético ficaria centrado em zero e teria valores negativos, que não fazem sentido como amplitude. Usar a média dos dois resíduos evita favorecer uma das origens. Para o caso de A e B terem quantidades diferentes de IMFs, a equipe adotou a regra sugerida no enunciado: usar apenas os índices presentes nas duas decomposições, mantendo a mesma alternância, sem completar os modos ausentes, e somar a média dos resíduos. Essa regra está implementada, mas não chegou a ser necessária, já que todas as séries resultaram em 7 IMFs.

**Exemplo (s19_FA).** As séries A (`csi_data_1724809062.txt`, com 990 valores) e B (`csi_data_1725413912.txt`, com 993 valores, dos quais os 3 últimos foram descartados) foram decompostas separadamente por EEMD, ambas com N = 990. O sinal sintético foi formado pelas IMF1, IMF3, IMF5 e IMF7 de A, pelas IMF2, IMF4 e IMF6 de B e pela média dos resíduos de A e B. O resultado tem 990 valores e está armazenado na chave `s19_FA` de `sinais_sinteticos.npz`.

### 5.5 Visualização

**Exemplo completo de decomposição (s19_FA).** As Figuras 5.1 e 5.2 mostram, para as gravações A e B, a série real do par 20 após o ajuste de comprimento, as 7 IMFs e o resíduo. O título de cada figura identifica a dupla (participante s19, atividade FA) e o TXT de origem.

![Figura 5.1](../equipe_14_secoes_1a5/resultados/figuras/decomposicao_s19_FA_A.png)

*Figura 5.1 — Decomposição EEMD da série real A de s19_FA (participante s19, atividade FA, `csi_data_1724809062.txt`, N = 990): série, IMF1 a IMF7 e resíduo.*

![Figura 5.2](../equipe_14_secoes_1a5/resultados/figuras/decomposicao_s19_FA_B.png)

*Figura 5.2 — Decomposição EEMD da série real B de s19_FA (participante s19, atividade FA, `csi_data_1725413912.txt`, N = 990): série, IMF1 a IMF7 e resíduo.*

Comparando as duas decomposições, as diferenças entre A e B aparecem em todas as escalas. Na série A, os picos são frequentes ao longo de toda a gravação, e a IMF1 é densa do início ao fim, com um trecho mais calmo apenas entre os registros 480 e 600. Na série B, o nível de base fica em torno de 22 u.r. e os picos são mais esparsos, de modo que a IMF1 aparece como rajadas separadas por intervalos tranquilos (por exemplo, perto dos registros 220 e 580). As IMFs de B também têm amplitude menor: a IMF2 de A chega a cerca de ±5 u.r., enquanto a de B fica em geral abaixo de ±3 u.r. Os modos intermediários localizam eventos específicos: a queda de A perto do registro 394 (mínimo de 15,56 u.r.), seguida do pico de 37,00 u.r. no registro 411, aparece como a maior oscilação da IMF4 e da IMF5 de A, enquanto em B a maior oscilação da IMF4 ocorre entre os registros 220 e 280. Os resíduos também seguem trajetórias diferentes: o de A desce de cerca de 24,5 para 23,9 u.r. por volta do registro 530 e depois volta a subir, e o de B cresce lentamente de cerca de 22,0 para 22,6 u.r. Esse contraste ajuda a entender o sinal sintético da Figura 5.3: como a IMF4 vem de B e apenas a IMF5 vem de A, o evento de A perto do registro 394 chega ao sintético só em parte.

**Comparação entre sinais reais e sintéticos (15 duplas).** As Figuras 5.3 a 5.17 (`resultados/figuras/comparacao_<dupla>.png`) trazem, cada uma, três gráficos alinhados verticalmente: Real A, Real B e Sintético, todos com N valores. O eixo horizontal é o índice do registro e o vertical é a amplitude em u.r., com os mesmos limites nos dois eixos para os três gráficos de cada figura, o que permite compará-los diretamente. Os nomes dos dois TXT de origem aparecem nos títulos dos gráficos e nas legendas das figuras. Após cada figura, um comentário descreve o que se observa nas três séries. Para isso, foram calculadas a média e o desvio padrão em blocos de 200 registros e a posição dos valores mínimo e máximo de cada série.

![Figura 5.3](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s19_FA.png)

*Figura 5.3 — s19_FA: Real A (`csi_data_1724809062.txt`), Real B (`csi_data_1725413912.txt`) e Sintético s19_FA, cada um com N = 990 valores do par 20.*

Na Figura 5.3, o sintético tem a textura densa da série A, com oscilações rápidas em toda a extensão, o que é esperado, já que a IMF1 vem de A. Os picos, porém, ficaram mais baixos: o máximo do sintético foi 33,81 u.r., contra 37,00 em A e 35,61 em B. Em blocos de 200 registros, a média do sintético variou de 22,7 a 23,3 u.r., sempre entre a de A (23,6 a 24,3) e a de B (21,6 a 22,4). A queda de A perto do registro 394 quase não aparece no sintético, como antecipado na análise das Figuras 5.1 e 5.2. Por outro lado, o mínimo do sintético (14,93 u.r., no registro 154) não corresponde a nenhuma queda visível em A ou em B e ficou abaixo do mínimo das duas séries, caso discutido na seção 5.7.

![Figura 5.4](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s19_GU.png)

*Figura 5.4 — s19_GU: Real A (`csi_data_1724809846.txt`), Real B (`csi_data_1725414992.txt`) e Sintético s19_GU, cada um com N = 983 valores do par 20.*

Na Figura 5.4, a série A permanece em torno de 27 u.r. durante toda a gravação, enquanto a série B fica perto de 17 u.r. até o registro 500, cai para cerca de 10 u.r. nos registros 601 a 800 e apresenta duas elevações rápidas perto dos registros 710 e 760 (máximo de 35,78 u.r.). O sintético acompanha essa trajetória de B, mas com metade do contraste: sua média em blocos de 200 registros cai gradualmente de 22,8 para 18,0 u.r. As elevações de B entre os registros 700 e 780 também aparecem no sintético (máximo de 35,41 u.r., no registro 726), porque são eventos lentos, captados por IMFs de ordem alta. Já o valor nulo de B no registro 587 não foi transferido: o mínimo do sintético foi 8,13 u.r., no registro 925.

![Figura 5.5](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s19_LD.png)

*Figura 5.5 — s19_LD: Real A (`csi_data_1724809773.txt`), Real B (`csi_data_1725414942.txt`) e Sintético s19_LD, cada um com N = 982 valores do par 20.*

A Figura 5.5 mostra o caso em que o sintético mais se parece com B. A série A é estável, em torno de 28 u.r., enquanto B tem uma queda brusca no registro 524 (mínimo de 1,00 u.r.) e permanece perto de 7 u.r. até o fim. O sintético reproduz esse degrau na mesma posição: seu mínimo (5,61 u.r.) ocorre exatamente no registro 524, e sua média passa de 26,7 u.r. nos primeiros 200 registros para cerca de 17 u.r. após o registro 600. Por combinar os picos de A (máximo de 40,79 u.r., no registro 134) com os valores baixos do final de B, o sintético teve amplitude pico a pico de 35,17 u.r., maior que a das duas séries reais.

![Figura 5.6](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s19_SD.png)

*Figura 5.6 — s19_SD: Real A (`csi_data_1724809477.txt`), Real B (`csi_data_1725413034.txt`) e Sintético s19_SD, cada um com N = 986 valores do par 20.*

Na Figura 5.6, A se mantém em torno de 28 u.r. com picos de até 41,68 u.r., enquanto B oscila perto de 21,5 u.r. nos primeiros 400 registros e depois se estabiliza em torno de 20 u.r., com desvio padrão de apenas 1,3 a 1,5 u.r. por bloco. O sintético fica em torno de 24 u.r. do início ao fim (médias de 23,6 a 24,6 u.r. por bloco) e conserva a agitação de A: depois do registro 600, seu desvio padrão por bloco foi de 3,2 u.r., mais próximo do de A (4,0 a 4,1) do que do de B. Assim, o trecho calmo da segunda metade de B não aparece no sintético. A queda de B perto do registro 402 (8,94 u.r.) deixa apenas uma marca leve, com valores um pouco mais baixos nessa região.

![Figura 5.7](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s19_WA.png)

*Figura 5.7 — s19_WA: Real A (`csi_data_1724809318.txt`), Real B (`csi_data_1725416650.txt`) e Sintético s19_WA, cada um com N = 977 valores do par 20.*

Na Figura 5.7, as duas séries reais estão em níveis muito diferentes: A fica entre 24,7 e 27,1 u.r. por bloco, com uma elevação perto do registro 265, e B fica entre 9,3 e 11,0 u.r., com oscilações amplas que vão de 0 a 35,38 u.r. O sintético ocupa uma faixa intermediária, em torno de 18 u.r., que não corresponde a nenhuma das duas gravações. Ele incorpora parte da elevação de A (sua média sobe de 16,4 u.r. nos primeiros 200 registros para cerca de 18,4 u.r. depois) e as oscilações lentas de B, como as elevações entre os registros 640 e 700. O mínimo do sintético (5,74 u.r., no registro 676) fica nessa mesma região.

![Figura 5.8](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s21_FA.png)

*Figura 5.8 — s21_FA: Real A (`csi_data_1726020381.txt`), Real B (`csi_data_1726020451.txt`) e Sintético s21_FA, cada um com N = 991 valores do par 20.*

Na Figura 5.8, A e B são muito parecidas, ambas entre 18 e 20 u.r., e as duas apresentam um trecho mais baixo entre os registros 250 e 300 (mínimos de 14,76 u.r. no registro 250 em A e de 13,93 u.r. no registro 295 em B). O sintético repete esse trecho, com mínimo de 13,97 u.r. também no registro 295, e mantém médias por bloco entre 18,3 e 19,7 u.r., entre as das duas origens. A diferença mais visível está nos picos, que foram atenuados: o máximo do sintético foi 23,72 u.r., contra 26,25 em A e 26,42 em B, o que explica a amplitude pico a pico menor (9,74 u.r.). Visualmente, é difícil distinguir o sintético das séries reais nessa dupla.

![Figura 5.9](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s21_GU.png)

*Figura 5.9 — s21_GU: Real A (`csi_data_1726021903.txt`), Real B (`csi_data_1726022026.txt`) e Sintético s21_GU, cada um com N = 985 valores do par 20.*

Na Figura 5.9, A tem uma tendência de subida (média de 13,6 u.r. nos primeiros 200 registros e de 16,6 u.r. nos últimos), com elevações rápidas perto dos registros 430 e 460, enquanto B fica entre 13 e 15 u.r., cai para 12,4 u.r. entre os registros 601 e 800 e volta a subir perto do registro 900. O sintético acompanha a subida de A e, no último bloco, chega a 17,3 u.r., acima de A e de B, porque soma o nível alto de A ao aumento final de B. A queda isolada de A no registro 74 (3,61 u.r.) também aparece no sintético, no mesmo registro (6,07 u.r.), já que eventos rápidos como esse ficam na IMF1 de A. O trecho baixo de B entre os registros 700 e 800 aparece apenas atenuado.

![Figura 5.10](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s21_LD.png)

*Figura 5.10 — s21_LD: Real A (`csi_data_1726021848.txt`), Real B (`csi_data_1726021977.txt`) e Sintético s21_LD, cada um com N = 986 valores do par 20.*

Na Figura 5.10, as duas séries reais têm comportamento semelhante: ficam em torno de 13 u.r., sobem para 14,3 u.r. (A) e 15,0 u.r. (B) nos registros 201 a 400 e depois voltam a cerca de 12,7 u.r. O sintético segue esse mesmo desenho, com médias por bloco de 12,7 a 14,4 u.r., sempre entre as das origens. O pico isolado de B no registro 934 (23,41 u.r.) não aparece no sintético, cujo máximo foi 19,17 u.r., o que é coerente com a IMF1 ter vindo de A.

![Figura 5.11](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s21_SD.png)

*Figura 5.11 — s21_SD: Real A (`csi_data_1726019371.txt`), Real B (`csi_data_1726019436.txt`) e Sintético s21_SD, cada um com N = 942 valores do par 20.*

A Figura 5.11 mostra o efeito de somar eventos que ocorrem em momentos diferentes. Em A, as maiores variações estão no início, com quedas perto dos registros 211 (2,24 u.r.) e 275. Em B, elas aparecem depois: uma oscilação ampla entre os registros 400 e 560 (pico de 30,02 u.r. no registro 516) e um vale entre 600 e 710 (mínimo de 1,00 u.r. no registro 700), antes do retorno a cerca de 14 u.r. O sintético reúne os dois conjuntos de eventos: tem o início elevado de A (17,9 u.r. nos primeiros 200 registros), a oscilação de B entre 400 e 560 e o vale perto do registro 700, todos com cerca de metade da profundidade (mínimo de 4,95 u.r., no registro 428). Por isso, o sintético mostra mais "movimentos" do que qualquer uma das gravações reais, consequência direta da falta de alinhamento entre A e B discutida na seção 5.7.

![Figura 5.12](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s21_WA.png)

*Figura 5.12 — s21_WA: Real A (`csi_data_1726018420.txt`), Real B (`csi_data_1726018540.txt`) e Sintético s21_WA, cada um com N = 980 valores do par 20.*

Na Figura 5.12, A e B são estáveis em torno de 16 u.r., com picos frequentes, e o sintético fica no mesmo nível (médias por bloco de 15,4 a 16,5 u.r.). O pico de B no registro 257 (30,87 u.r.) aparece no sintético no mesmo registro e com valor quase igual (30,77 u.r.), enquanto o pico de A no registro 453 (31,78 u.r.) aparece bem menor. Fora esses eventos, o sintético é um pouco menos disperso que as origens: o desvio padrão por bloco ficou entre 2,7 e 3,3 u.r., contra 2,8 a 3,9 u.r. nas séries reais.

![Figura 5.13](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s22_FA.png)

*Figura 5.13 — s22_FA: Real A (`csi_data_1726027482.txt`), Real B (`csi_data_1726027536.txt`) e Sintético s22_FA, cada um com N = 969 valores do par 20.*

A Figura 5.13 ilustra bem a alternância das IMFs. A série A tem quedas bruscas e isoladas, chegando a cerca de 4 u.r., perto dos registros 50 a 100, 265, 545 e 875, enquanto B é estável, em torno de 16,5 u.r., com uma única queda no registro 289 (5,10 u.r.). O sintético reproduz as quedas de A nas mesmas posições, embora atenuadas (o mínimo foi 5,99 u.r., no registro 77, mesmo registro do mínimo de A), mas não a queda de B no registro 289. Isso ocorre porque eventos de um único registro ficam quase inteiramente na IMF1, que vem de A. Fora dessas quedas, o sintético tem o mesmo nível das duas origens (16,1 a 16,8 u.r. por bloco).

![Figura 5.14](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s22_GU.png)

*Figura 5.14 — s22_GU: Real A (`csi_data_1726028622.txt`), Real B (`csi_data_1726028744.txt`) e Sintético s22_GU, cada um com N = 990 valores do par 20.*

Na Figura 5.14, A fica em torno de 21 u.r. e tem um trecho perturbado entre os registros 700 e 780, com queda a 12,17 u.r. no registro 714 e picos de até 34,01 u.r. no registro 756. B fica em torno de 20 u.r. e se agita nos últimos 150 registros (12,08 u.r. no registro 855 e 32,02 u.r. no registro 933). O sintético reproduz o trecho perturbado de A na mesma posição, com mínimo de 14,46 u.r. no registro 714 e máximo de 30,02 u.r. no registro 756, mas mostra a agitação final de B só de forma discreta. Seu nível médio ficou entre 20,0 e 20,6 u.r. por bloco, entre os de A e B.

![Figura 5.15](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s22_LD.png)

*Figura 5.15 — s22_LD: Real A (`csi_data_1726028574.txt`), Real B (`csi_data_1726028694.txt`) e Sintético s22_LD, cada um com N = 996 valores do par 20.*

Na Figura 5.15, a série A muda de patamar perto do registro 600, passando de cerca de 14 u.r. para cerca de 20 u.r., enquanto B permanece entre 19 e 21 u.r. durante toda a gravação. O sintético acompanha o degrau de A: sua média por bloco vai de 16,5 a 17,3 u.r. antes do registro 600 para 20,3 a 20,7 u.r. depois. Antes do degrau, portanto, o sintético fica no meio do caminho entre A e B, mas, depois dele, quando as duas origens têm o mesmo nível, coincide com elas. É por isso que a média global do sintético (18,37 u.r.) ficou distante das duas origens na Tabela 5.2.

![Figura 5.16](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s22_SD.png)

*Figura 5.16 — s22_SD: Real A (`csi_data_1726026566.txt`), Real B (`csi_data_1726026625.txt`) e Sintético s22_SD, cada um com N = 985 valores do par 20.*

Na Figura 5.16, A fica em torno de 14 u.r. e tem um trecho mais agitado entre os registros 250 e 380 (pico de 22,02 u.r. no registro 280 e queda para cerca de 9 u.r. perto do registro 360). B fica em torno de 12 u.r. e tem uma sequência de picos entre os registros 450 e 600 (máximo de 25,55 u.r. no registro 462). O sintético mostra a agitação de A entre 250 e 380 e, perto do registro 356, atinge 7,53 u.r., abaixo do mínimo das duas séries reais: nesse ponto, as quedas de A e de B (8,60 u.r. no registro 352) coincidem e se somam. Os picos de B entre 450 e 600 aparecem apenas como uma elevação do nível (14,1 u.r. no bloco de 401 a 600), sem os valores altos da série original.

![Figura 5.17](../equipe_14_secoes_1a5/resultados/figuras/comparacao_s22_WA.png)

*Figura 5.17 — s22_WA: Real A (`csi_data_1726025695.txt`), Real B (`csi_data_1726025760.txt`) e Sintético s22_WA, cada um com N = 987 valores do par 20.*

Na Figura 5.17, A e B são estáveis, em torno de 14,7 u.r., e o sintético fica no mesmo nível (14,4 a 15,2 u.r. por bloco), sendo visualmente muito parecido com as origens. A queda isolada de B no registro 909 (3,00 u.r.) aparece no sintético apenas como uma depressão pequena (10,25 u.r., no registro 908). Já o pico de B no registro 696 (22,36 u.r.) foi mantido quase igual (21,79 u.r., no registro 697). Com os extremos atenuados, a amplitude pico a pico do sintético (11,54 u.r.) foi a menor das três séries.

**Síntese das Figuras 5.3 a 5.17.** Alguns padrões se repetem nas 15 duplas. Eventos rápidos e isolados de A, como as quedas de s22_FA e de s21_GU, chegam ao sintético nas mesmas posições, enquanto os eventos rápidos de B tendem a desaparecer ou a ficar bem atenuados, como em s22_FA, s21_LD e s22_WA. Isso reflete a alternância usada, em que a IMF1, que carrega as variações de um registro para o seguinte, vem sempre de A. Mudanças lentas de nível, por outro lado, passam ao sintético a partir de qualquer uma das origens, em geral com cerca de metade da amplitude, como os degraus de B em s19_LD e de A em s22_LD. Quando A e B têm níveis muito diferentes, como em s19_GU, s19_LD, s19_SD e s19_WA, o sintético fica num nível intermediário. Como consequência dessa construção, o sintético se parece mais com A do que com B: a correlação de Pearson entre o sintético e A ficou entre 0,60 e 0,86, contra 0,27 a 0,76 com B, e foi maior com A em 14 das 15 duplas. A exceção é s19_LD, em que o degrau de B domina o sinal (correlação de 0,76 com B e 0,60 com A).

### 5.6 Características dos sinais comparados (`resultados/caracteristicas_emd.csv`)

As cinco características da seção 4 foram recalculadas para as três séries de cada dupla, sempre com os mesmos N valores. Para as séries reais, isso significa usar apenas os primeiros N valores, e não a série completa da seção 4, razão pela qual alguns valores reais diferem levemente dos do Anexo A. O resultado são 45 linhas: 30 referentes às séries reais ajustadas e 15 aos sinais sintéticos. O CSV tem as colunas `id_dupla`, `participante`, `atividade`, `tipo` (`real_A`, `real_B` ou `sintetico`), `arquivo_A`, `arquivo_B`, `n_registros` e as cinco características, com os caminhos de A e B repetidos nas três linhas de cada dupla. A tabela completa está no **Anexo B**.

### 5.7 Interpretação dos resultados

**1. Quais comportamentos das séries reais aparecem no sinal sintético?**

Para responder a essa pergunta, foram calculados a média e o desvio padrão em blocos de 100 registros nas séries de algumas duplas. Em s19_FA, no trecho dos registros 501 a 600 (Figura 5.3), o sintético oscila em torno de um nível intermediário entre A e B: as médias locais foram 23,3 (A), 22,0 (B) e 22,6 u.r. (sintético), e os desvios, 3,2, 2,1 e 2,6 u.r. Em s19_GU (Figura 5.4), a média de B cai de 17,1 u.r. nos registros 401 a 500 para 5,5 u.r. nos registros 601 a 700, enquanto a de A sobe de 26,6 para 27,9 u.r. O sintético incorpora parte dessa queda de B, passando de 22,0 para 16,6 u.r., mas com menos contraste. Em s22_LD (Figura 5.15), a média de A sobe de 13,9 u.r. (registros 401 a 500) para 20,5 u.r. (registros 701 a 800), o que corresponde à mudança de patamar já observada na seção 3, enquanto a de B se mantém estável (de 21,8 para 21,0 u.r.). O sintético, por sua vez, acompanha a elevação de A, indo de 16,9 para 21,1 u.r. Por fim, em s21_WA, nos registros 201 a 300 (Figura 5.12), as três séries têm a mesma média local (16,7 u.r.), mas o sintético apresenta dispersão menor (3,1 u.r.) do que A (3,4) e B (3,9).

De modo geral, o sintético herda o nível médio das duas origens, por causa da média dos resíduos, e as mudanças lentas de nível de uma delas, por meio das IMFs de ordem alta. Já os picos e quedas isolados das séries reais aparecem nele de forma atenuada.

**2. Para cada dupla, quais características do sintético ficaram próximas ou diferentes das de A e B?**

Como critério descritivo, uma característica do sintético foi considerada **próxima** de uma origem quando difere dela em no máximo 5%. Na Tabela 5.2, cada célula traz o valor sintético e indica de qual origem ele ficou próximo: **A**, **B**, **AB** (das duas) ou **—** (diferença acima de 5% em relação a ambas).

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

O nível do sinal, medido pela média e pela mediana, foi a característica mais bem preservada quando A e B tinham níveis parecidos. A média sintética ficou próxima das duas origens em 9 duplas (s19_FA, s21_FA, s21_LD, s21_SD, s21_WA, s22_FA, s22_GU, s22_SD e s22_WA) e próxima apenas de A em s21_GU. Nas outras 5 duplas (s19_GU, s19_LD, s19_SD, s19_WA e s22_LD), A e B têm níveis bem diferentes, e o sintético fica entre eles, longe de ambos. Em s19_WA, por exemplo, a média sintética foi de 18,06 u.r., contra 26,22 em A e 10,16 em B. A mediana seguiu o mesmo padrão.

A MDA ficou próxima da de A nas 15 duplas e, em 5 delas, também da de B. Esse resultado é coerente com a construção do sinal: a variação de um registro para o seguinte é dominada pela IMF1, que sempre vem de A. Em s19_WA, por exemplo, a MDA sintética foi de 4,10, próxima da de A (3,94).

O desvio padrão, por outro lado, ficou diferente das duas origens em 13 duplas. Em nenhum caso ele superou o de ambas: foi menor que os dois em 7 duplas e ficou entre eles nas outras 8. Isso sugere que somar modos de séries diferentes, sem alinhamento entre elas, tende a atenuar a dispersão. A amplitude pico a pico também se afastou das duas origens em 11 duplas, nas quais foi menor que a de A e a de B. Nas demais, ficou entre elas em 3 duplas e acima de ambas em 1. Ela pode diminuir bastante, como em s22_GU (15,56 u.r., contra 21,85 em A e 19,93 em B) e em s22_WA (11,54, contra 12,49 e 19,36), mas também pode aumentar, como em s19_LD (35,17, acima de 25,66 em A e 33,44 em B).

**3. Surgiram valores negativos ou amplitudes fora da faixa das séries reais?**

Nenhum dos 15 sinais sintéticos teve valores negativos ou acima do máximo das duas séries reais da sua dupla. Apenas três valores, em duas duplas, ficaram abaixo do mínimo das séries reais:

| Dupla | Mínimo das séries reais (u.r.) | Registro (valor sintético, u.r.) |
|---|---|---|
| s19_FA (Fig. 5.3) | 15,556 | 154 (14,933) |
| s22_SD (Fig. 5.16) | 8,246 | 356 (7,533) e 358 (7,641) |

Esses valores foram mantidos, sem nenhum recorte. Como continuam positivos, ainda são amplitudes possíveis, mas mostram que a soma de modos de duas origens pode criar extremos que não existiam em nenhuma delas: quando IMFs de A e de B estão em fase num mesmo trecho, suas oscilações se somam. Manter a saída sem tratamento permite observar esse efeito. As outras 13 duplas ficaram inteiramente dentro da faixa das séries reais.

**4. Quais limitações foram observadas na geração e na comparação?**

A primeira limitação é que o sinal sintético foi gerado a partir de um único par de CSI, o 20, e o comportamento pode ser diferente em outras subportadoras. Além disso, as IMFs são combinadas pela ordem de extração, mas, como a EMD se adapta a cada série, IMFs de mesma ordem em A e em B podem representar oscilações de escalas diferentes. O corte nos primeiros N valores também iguala os comprimentos sem alinhar os movimentos: como a base não anota o instante em que cada movimento ocorre, um evento de A pode acabar somado a um trecho parado de B. No caso de s19, A e B vêm de sessões diferentes e têm níveis muito distintos, de modo que o sintético fica num nível intermediário que não corresponde a nenhuma das duas gravações. A própria EEMD, com 100 ensaios, deixa um ruído residual (erro de fechamento com desvio de cerca de 0,1 u.r.) e apresenta efeitos de borda no início e no fim das séries. Por fim, a análise usa o índice do registro, e não o tempo físico, e as cinco características resumem apenas alguns aspectos do sinal.

É importante ressaltar que a semelhança visual ou estatística entre os sinais sintéticos e os reais não comprova, por si só, que os sintéticos melhoram o reconhecimento das atividades. Nesta etapa, eles têm finalidade exploratória. Seu eventual uso no treinamento de um classificador, na Parte 2, dependerá da divisão entre treinamento, validação e teste, e apenas gravações de treinamento poderão dar origem a sinais sintéticos.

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

A primeira etapa do trabalho mostrou que a base está íntegra. Foram inventariadas 1.647 gravações de 22 participantes, todas no formato esperado, número que confere com o informado no artigo. A partir desse inventário, a seleção das 30 gravações da equipe (duas por atividade para s19, s21 e s22) foi feita sem nenhum descarte, já que os primeiros TXT de cada pasta eram todos válidos. Na análise das amplitudes, observou-se ainda que os pares 1, 2 e 28 a 38 são constantes ou nulos e, portanto, não trazem informação útil para o reconhecimento das atividades.

A análise do par 20 indicou que as diferenças entre pessoas e entre sessões de coleta são da mesma ordem ou maiores que as diferenças entre as próprias atividades. O caso mais evidente é o de s19: suas duas gravações de cada atividade vêm de sessões com uma semana de intervalo e diferem muito em nível em quatro das cinco atividades, o que sugere que as condições da sessão pesam tanto quanto o movimento realizado.

Entre as cinco características calculadas, a média e a amplitude pico a pico (PP) foram as que mais se afastaram entre atividades em valores absolutos, e o desvio padrão, em termos relativos, chegando a dobrar de uma atividade para outra. Já a média das diferenças absolutas (MDA) foi a mais estável. Ainda assim, os valores das cinco características se sobrepõem entre as atividades, de modo que nenhuma delas, isoladamente, é capaz de separar as classes nestas gravações.

Quanto aos sinais sintéticos, a recombinação de IMFs por EEMD preservou o nível médio quando as gravações A e B tinham níveis parecidos, como nas duplas de s21 e s22, e manteve a MDA em todas as duplas. Por outro lado, o desvio padrão e a PP mudaram na maioria das duplas. Apenas três valores sintéticos ficaram abaixo do mínimo das séries reais de origem, e nenhum foi negativo.

Esses resultados devem ser lidos à luz de algumas limitações. A análise usou um único par de CSI e 30 gravações de apenas 3 participantes. A base não anota o instante em que cada movimento ocorre, e o corte das séries no tamanho N da dupla não alinha os eventos de A e B. Além disso, as IMFs foram combinadas pela ordem de extração, e foi testada uma única configuração de EEMD. Por esses motivos, os sinais sintéticos devem ser considerados exploratórios: não foi avaliado se eles melhoram o desempenho de um classificador, o que fica como etapa para trabalhos futuros.

## Referências

1. ARMENTA-GARCIA, J. A. et al. *Tools and Methods for Achieving Wi-Fi Sensing in Embedded Devices*. Sensors, v. 25, n. 19, art. 6220, 2025. https://doi.org/10.3390/s25196220
2. Repositório *Embedded_WiFi_Sensing* (arquivo `Embedded_WiFi_Sensing-main.zip` fornecido pelo professor), https://github.com/AlbanyArmenta0711/Embedded_WiFi_Sensing. Utilizados como referência e adaptados: `Datasets/Activity`, `Scripts/CSI.py` (função `get_amps`, cálculo das amplitudes), `Scripts/imf_generator.py` (EEMD), `Scripts/imf_sample_builder.py` (alternância de IMFs) e `Scripts/dataset_constructor.py` (soma das componentes).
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
