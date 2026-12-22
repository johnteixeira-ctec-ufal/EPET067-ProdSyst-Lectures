# -*- coding: utf-8 -*-
"""Conteúdo editorial e técnico expandido para os 11 Manuscripts de EPET-067.

Fundamentado em:
- Guo, B.; Liu, X.; Tan, X. (2017). Petroleum Production Engineering, 2nd ed., Elsevier.
- Stanko, M. (2022). Petroleum Production Systems — Compendium (TPG4230/TPG4245), NTNU.
- Jansen, J.-D. (2020). Nodal Analysis of Oil and Gas Production Systems, SPE Textbook Series Vol. 20.

Estrutura de cada entrada D[sid]:
- abstract: resumo técnico expandido
- keywords: lista de palavras-chave
- sections: [(título_seção, substring_1o_slide, texto_introdutório_expandido), ...]
- notes: [(substring_slide_ou_subtítulo, classe_callout, rótulo_tipo, título_nota, texto_markdown), ...]
- synthesis: texto markdown completo da seção '# Síntese de Engenharia e Integração Sistêmica {#sec-sintese}'
- review: lista de questões conceituais e aplicadas
- extra_refs: referências complementares específicas dos livros-base (adicionadas sem duplicar as dos slides)
"""

D = {}

# ==============================================================================
# 00a — Revisão de Ferramentas Computacionais
# ==============================================================================
D["00a-review-comp-tools"] = dict(
    abstract=(
        "Estas notas revisam e aprofundam o ferramental computacional empregado ao longo de EPET-067 para modelagem, "
        "simulação e auditoria de sistemas de produção de petróleo e gás natural: ambientes reprodutíveis em notebooks "
        "(Deepnote, Jupyter e Colab), estruturas de dados e *data frames* para séries operacionais e tabelas PVT, "
        "visualização diagnóstica com Matplotlib e métodos numéricos do ecossistema NumPy/SciPy (busca de raízes de "
        "equações não lineares, resolução de equações cúbicas de estado, regressão e calibração de modelos, interpolação "
        "monotônica e funções especiais). Discutem-se armadilhas clássicas de engenharia — inconsistência dimensional "
        "entre unidades SI e de campo, seleção espúria de raízes termodinâmicas, instabilidade na interseção nodal e "
        "confusão entre convergência numérica, calibração e validação física (Jansen, 2020, Apêndices A e D; Stanko, 2022, §3.2)."
    ),
    keywords=[
        "Python", "SciPy", "métodos numéricos", "equação de estado",
        "Peng-Robinson", "ajuste de curvas", "interpolação", "consistência dimensional"
    ],
    sections=[
        (
            "Ambiente de trabalho, reprodutibilidade e linguagem",
            "O quê é o deepnote",
            "Na engenharia de produção integrada, cálculos de perda de carga, balanço de materiais e equilíbrio de fases "
            "precisam ser auditáveis por outros engenheiros (memória de cálculo viva). Notebooks interativos unificam "
            "hipóteses físicas, equacionamento em LaTeX, código-fonte e gráficos diagnósticos em um único documento. "
            "Independentemente da plataforma adotada (Jupyter local, VS Code, Deepnote ou Google Colab), todo cálculo de "
            "engenharia deve explicitar unidades, condições-padrão adotadas e critérios de convergência (Stanko, 2022, Apêndice J)."
        ),
        (
            "Estruturas de dados, séries de produção e *data frames*",
            "Principais tipos",
            "Dados reais de produção — pressões de fundo ($p_{wf}$) e de cabeça ($p_{wh}$), aberturas de *choke*, testes de "
            "poço, análises composicionais e tabelas PVT (*Black-Oil*) — são naturalmente multivariados e tabulares. "
            "Vetores NumPy garantem desempenho numérico vetorizado, dicionários organizam metadados de poços e equipamentos, "
            "e *data frames* (`pandas` em Python, `DataFrames.jl` em Julia) estruturam séries históricas para limpeza, "
            "filtragem e reconciliação."
        ),
        (
            "Visualização diagnóstica em engenharia de produção",
            "Plotagem de dados",
            "Em sistemas acoplados reservatório–poço–superfície, o gráfico não é mero ornamento: é instrumento primário de "
            "verificação física. Inspecionar visualmente curvas IPR $\\times$ TPR/VLP, envelopes de fases $p$–$T$, mapas "
            "operacionais de *chokes*/compressores e resíduos de regressão permite detectar imediatamente multiplicidade de "
            "raízes, cruzamentos do ponto de bolha e extrapolações indevidas (Jansen, 2020, Cap. 1 e Cap. 8)."
        ),
        (
            "SciPy: raízes não lineares, EOS cúbicas, calibração e interpolação",
            "Biblioteca Scipy",
            "Quase todos os modelos estacionários desta disciplina recaem em quatro operações numéricas fundamentais "
            "(Jansen, 2020, Apêndice D): (i) resolução de equações algébricas não lineares escalares ou em rede (ponto de "
            "operação na [Aula 04](../04-nodal-analysis/index.html) e equação de Rachford–Rice na [Aula 06](../06-phase-diagram-flash-calcs/index.html)); "
            "(ii) raízes polinomiais de equações de estado cúbicas; (iii) estimação de parâmetros por mínimos quadrados "
            "(calibração de IPR e declínio); e (iv) interpolação de tabelas PVT e curvas de bombas/compressores."
        ),
        (
            "Funções especiais em escoamento e transferência de calor",
            "Funções Especiais",
            "Soluções analíticas de problemas transientes de difusividade hidráulica no reservatório (regime infinito atuante "
            "em testes de pressão e *tight gas*) e de difusão térmica radial/axial em poços e dutos submarinos apoiam-se na "
            "integral exponencial $E_1(x)$ e na função erro $\\mathrm{erf}(x)$, implementadas em `scipy.special`."
        ),
    ],
    notes=[
        (
            '"Duck" Tipagem',
            "callout-note",
            "Nota de engenharia",
            "Consistência dimensional e conversão entre unidades SI e de campo",
            "Linguagens de tipagem dinâmica manipulam números puros sem carregar unidades físicas automaticamente. "
            "Conforme destaca **Jansen (2020, Apêndice A-4)**, erros de unidades estão entre as falhas mais graves em projetos "
            "de produção. Adote uma disciplina estrita nos códigos:\n\n"
            "1. **Condições-padrão (*Standard Conditions*)**: no SI prático de petróleo usam-se $p_{sc} = 1{,}01325\\text{ bar}$ "
            "($101\\,325\\text{ Pa}$) e $T_{sc} = 15\\ ^\\circ\\text{C}$ ($288{,}15\\text{ K}$) ou $15{,}56\\ ^\\circ\\text{C}$ ($60\\ ^\\circ\\text{F}$), "
            "enquanto em unidades de campo americanas (*Field Units*) usam-se $14{,}696\\text{ psia}$ e $60\\ ^\\circ\\text{F}$ ($519{,}67\\ ^\\circ\\text{R}$). "
            "Sempre documente qual convenção define o $\\text{Sm}^3$ ou $\\text{scf}$ (**Guo et al., 2017, Apêndice A**).\n"
            "2. **Pressão absoluta vs. manométrica**: todas as equações termodinâmicas (fator $Z$, EOS de Peng–Robinson, balanço "
            "$p/Z$ e IPR/TPR de gás em $p^2$) exigem **pressão absoluta** (`bara`, `psia`) e **temperatura absoluta** (`K`, `°R`). "
            "Usar `barg` ou `°C` diretamente em $pV = ZnRT$ invalida todo o cálculo.\n"
            "3. **Padrão recomendado**: converta todas as entradas para SI coerente (`Pa`, `K`, `m`, `kg`, `s`, `mol`) na fronteira "
            "de entrada das funções e só converta para unidades práticas de engenharia (`bar`, `°C`, `Sm³/d`, `STB/d`) na exibição "
            "de tabelas e gráficos."
        ),
        (
            "Lista | array (Python)",
            "callout-tip",
            "Observação",
            "Vetorização NumPy em varreduras de análise nodal e malhas PVT",
            "Evite usar listas puras do Python (`list`) para cálculos matemáticos elemento a elemento. Um `numpy.ndarray` "
            "executa operações compiladas em C sobre vetores inteiros de vazão $q$ ou pressão $p$, acelerando em $50\\times$ a "
            "$200\\times$ a geração de curvas IPR/TPR ([Aula 03](../03-prod-profile-calcs/index.html) e [Aula 04](../04-nodal-analysis/index.html)) "
            "e envelopes de fases ([Aula 06](../06-phase-diagram-flash-calcs/index.html)), além de aproximar a escrita do código "
            "da própria notação vetorial da engenharia."
        ),
        (
            "Data frames",
            "callout-note",
            "Observação",
            "Distinção entre variáveis medidas, derivadas e previstas em *data frames*",
            "Ao estruturar dados operacionais de campo em `pandas.DataFrame`, mantenha colunas separadas e claramente nomeadas para: "
            "(a) **variáveis medidas** diretamente por instrumentos (`p_wh_bar`, `T_wh_C`, `choke_pct`), sujeitas a ruído, deriva e falhas "
            "de sensor; (b) **variáveis derivadas/alocadas** (`q_oil_Sm3d` rateada de teste de poço); e (c) **predições do modelo** "
            "(`p_wf_calc_bar`). Jamais sobrescreva o dado bruto medido com valores filtrados ou imputados."
        ),
        (
            "Gráfico 1D (Python)",
            "callout-tip",
            "Nota de engenharia",
            "Boas práticas gráficas para memoriais de cálculo (EPET-067)",
            "Segundo as diretrizes de comunicação técnica compiladas por **Stanko (2022, Apêndice J)** a partir das notas de "
            "Standing e Golan, todo gráfico técnico submetido nas listas e projetos da disciplina deve conter:\n\n"
            "- Rótulos nos eixos com grandeza física, símbolo e **unidade explícita** entre colchetes, ex.: `Vazão de gás, q_g [10⁶ Sm³/d]` e `Pressão de fundo, p_wf [bara]`;\n"
            "- Diferenciação clara entre **dados medidos** (marcadores discretos: `'o'`, `'s'`, sem linha ligando ruído) e **modelos/correlações** (curvas contínuas ou tracejadas);\n"
            "- Indicação explícita de limites operacionais (ex.: pressão de bolha $p_b$, razão crítica do *choke*, velocidade erosional ou capacidade máxima do separador)."
        ),
        (
            "Zero de funções",
            "callout-warning",
            "Atenção / Armadilha",
            "Convergência numérica não é validação física: métodos fechados vs. abertos",
            "Em problemas de produção (**Jansen, 2020, Apêndice D-1**), a escolha do algoritmo de busca de raízes para $f(x)=0$ "
            "tem implicações físicas diretas:\n\n"
            "- **Métodos de confinamento (`scipy.optimize.brentq`, bisseção, *regula falsi*)**: exigem um intervalo $[a, b]$ físico "
            "com troca de sinal, $f(a)\\cdot f(b) < 0$, e **garantem** convergência dentro do domínio válido — ideais para a equação "
            "monotônica de Rachford–Rice ($V \\in [0, 1]$ na [Aula 06](../06-phase-diagram-flash-calcs/index.html)) e para o balanço "
            "de materiais $p/Z$ de gás seco ($p_R \\in [p_{ab}, p_i]$ na [Aula 03](../03-prod-profile-calcs/index.html)).\n"
            "- **Métodos abertos (`newton`, `fsolve` / Newton–Raphson)**: convergem quadraticamente perto da raiz, mas dependem da "
            "estimativa inicial $x_0$ e da derivada $f'(x)$. Na análise nodal multifásica ([Aula 04](../04-nodal-analysis/index.html)), "
            "a curva TPR em formato de \"J\" pode cruzar a IPR em **dois pontos** (um instável à esquerda e um estável à direita): um "
            "`fsolve` inicializado em baixa vazão pode convergir exatamente para o ponto fisicamente **instável**, ou divergir para "
            "vazões/pressões negativas! Sempre inspecione o gráfico de $f(x)$, verifique $|f(x^*)| < \\text{tol}$ e teste a estabilidade física."
        ),
        (
            "EOS de Peng-Robinson algoritmo",
            "callout-important",
            "Fundamentação teórica",
            "Forma polinomial em $Z$ e seleção termodinâmica das raízes líquida e vapor",
            "Reescrevendo a EOS de Peng–Robinson (1976) em termos do fator de compressibilidade $Z = p\\hat{v}/(RT)$, "
            "obtém-se o polinômio cúbico adimensional (**Jansen, 2020, §2.5; Aula 06**):\n\n"
            "$$Z^3 - (1 - B)Z^2 + (A - 3B^2 - 2B)Z - (AB - B^2 - B^3) = 0$$\n\n"
            "com $A = \\dfrac{a\\alpha\\, p}{(RT)^2}$ e $B = \\dfrac{b\\, p}{RT}$ (onde a covolume físico impõe que toda raiz válida "
            "satisfaça $Z > B$, equivalente a $\\hat{v} > b$). Usar `np.roots([1, -(1-B), A-3*B**2-2*B, -(A*B-B**2-B**3)])` é muito mais "
            "seguro que `fsolve` com um único chute inicial, porque revela **todas** as três raízes:\n\n"
            "- **1 raiz real ($Z > B$)** e 2 complexas conjugadas: sistema monofásico/supercrítico;\n"
            "- **3 raízes reais distintas**: a menor raiz ($Z_L > B$) representa a fase **líquida**, a maior ($Z_V$) representa a fase "
            "**vapor**, e a raiz intermediária corresponde a uma região mecanicamente instável ($\\partial p/\\partial \\hat{v} > 0$) sem "
            "significado físico. Se uma única fase estiver presente dentro da região de três raízes reais, a raiz termodinamicamente "
            "estável é aquela que apresenta **menor energia livre de Gibbs** (menor coeficiente de fugacidade $\\phi$)."
        ),
        (
            "Ajustando curvas (linear",
            "callout-note",
            "Observação",
            "Calibração vs. validação independente em dados de teste de poço",
            "Um coeficiente de determinação $R^2 \\approx 0{,}99$ ao ajustar `scipy.optimize.curve_fit` sobre um teste isócrono de gás "
            "($q_g = C(p_R^2 - p_{wf}^2)^n$, como na [Lista de Revisão B](../../assignments/revisao-b.html)) ou sobre curvas de declínio "
            "de Arps (**Guo et al., 2017, Cap. 8**) não valida o modelo fora das condições ensaiadas. Sempre:\n\n"
            "1. Inspecione a matriz de covariância `pcov` retornada por `curve_fit` ($\\sigma_i = \\sqrt{\\mathrm{diag}(\\mathrm{pcov})_i}$): "
            "com apenas 3 ou 4 pontos ruidosos, $C$ e $n$ apresentam forte colinearidade;\n"
            "2. Verifique se os parâmetros estimados respeitam os **limites físicos** (por exemplo, $0{,}5 \\le n \\le 1{,}0$ na equação de "
            "*backpressure*; se o ajuste livre fornecer $n = 1{,}25$, houve não estabilização transiente no teste e o parâmetro não pode "
            "ser extrapolado!);\n"
            "3. Distinga **calibração** (ajuste aos dados históricos disponíveis) de **validação** (teste preditivo frente a medições "
            "independentes não utilizadas na regressão, **Stanko, 2022, §3.2**)."
        ),
        (
            "Interpolação de funções",
            "callout-warning",
            "Nota de engenharia",
            "Interpolar não é extrapolar: preservação de monotonicidade em tabelas PVT",
            "Tabelas de propriedades de fluidos ($B_o(p)$, $R_s(p)$, $Z(p,T)$, $\\mu_o(p)$) e curvas características de bombas (BCS/ESP) "
            "possuem derivadas descontínuas em pontos físicos críticos — notadamente na **pressão de bolha $p_b$**, onde $B_o(p)$ passa "
            "de crescente ($p < p_b$, liberação de gás) a decrescente ($p > p_b$, compressão de líquido subsaturado) (**Stanko, 2022, §4.1**). "
            "Aplicar *spline* cúbico global através de $p_b$ gera oscilações não físicas (efeito de Gibbs/overshoot) que podem impedir a "
            "convergência de simuladores de rede. Prefira interpolação linear por partes (`np.interp`) ou interpolação cúbica monotônica "
            "(`scipy.interpolate.PchipInterpolator`), interpolando separadamente os ramos saturado e subsaturado, e **sinalize "
            "explicitamente qualquer extrapolação** fora do intervalo experimental."
        ),
        (
            "Função exponencial integral",
            "callout-tip",
            "Fundamentação teórica",
            "Convenção de sinal entre $E_1(x)$ e $\\mathrm{Ei}(-x)$ no SciPy e aplicações em E&P",
            "Atenção à convenção matemática no `scipy.special`: em muitos livros de engenharia de reservatórios (**Jansen, 2020, Cap. 6; "
            "Guo et al., 2017, Cap. 3**), a solução da linha-fonte para fluxo radial transiente em reservatório infinito escreve-se com "
            "$\\mathrm{Ei}(-x)$, relacionada a $E_1(x)$ para $x > 0$ por:\n\n"
            "$$E_1(x) = -\\mathrm{Ei}(-x) = \\int_x^\\infty \\frac{e^{-\\xi}}{\\xi}\\,d\\xi$$\n\n"
            "Logo, a queda de pressão transiente é $p_i - p(r,t) = \\dfrac{q\\mu B}{4\\pi k h} E_1\\!\\left(\\dfrac{\\phi \\mu c_t r^2}{4 k t}\\right)$, "
            "que em Python pode ser avaliada diretamente como `scipy.special.exp1(x)` (positiva para $x>0$) ou `-scipy.special.expi(-x)`. "
            "Para $x < 0{,}01$ (tempos suficientemente longos no poço $r=r_w$), vale a aproximação logarítmica clássica "
            "$E_1(x) \\approx -\\ln(\\gamma x) = \\ln(1/x) - 0{,}5772$, origem da constante $-3{,}23$ na equação transiente da IPR em unidades "
            "de campo ([Aula 03](../03-prod-profile-calcs/index.html)). Já a função erro `scipy.special.erf` governa perfis transientes "
            "de resfriamento (*cooldown*) de linhas submarinas após parada de produção — cálculo crítico para determinar a janela de tempo "
            "livre de formação de hidratos (**Stanko, 2022, Cap. 7–8**)."
        ),
    ],
    synthesis=r"""
Ao longo de toda a disciplina, cada módulo físico será traduzido em algoritmos numéricos. A tabela a seguir sintetiza o mapeamento entre os problemas de engenharia de produção de EPET-067, suas formulações matemáticas e as ferramentas numéricas recomendadas (**Jansen, 2020, Apêndice D**):

| Problema de Engenharia na Disciplina | Aula / Projeto Associado | Natureza Matemática | Ferramenta Python / SciPy Recomendada | Verificação Física Obrigatória |
|:---|:---|:---|:---|:---|
| Fator $Z$ e volume molar por EOS cúbica (SRK / PR) | [Aula 00a](index.html) · [Aula 06](../06-phase-diagram-flash-calcs/index.html) · [Lista Rev. A](../../assignments/revisao-a.html) | Polinômio cúbico em $Z$ | `numpy.roots` (preferível a `fsolve`) | Filtrar raízes reais com $Z > B$; escolher menor ($L$) e maior ($V$) ou menor energia de Gibbs |
| Balanço de materiais de gás seco ($p_R/Z_R$ acoplado) | [Aula 03](../03-prod-profile-calcs/index.html) · [Projeto 1](../../assignments/projeto-01.html) | Ponto fixo / raiz escalar monótona | Substituição sucessiva ou `scipy.optimize.brentq` | $p_{ab} \le p_R \le p_i$ e $0 < Z_R(p_R, T_R) < 2$ |
| Fração vaporizada no cálculo *flash* (Rachford–Rice) | [Aula 06](../06-phase-diagram-flash-calcs/index.html) · [Aula 07](../07-prod-syst-calc/index.html) · [Projeto 2](../../assignments/projeto-02.html) | Raiz escalar monótona com polos assintóticos | `scipy.optimize.brentq` em $[0, 1]$ (após checar sub-resfriamento/superaquecimento) | Testar $\sum z_i K_i > 1$ e $\sum z_i / K_i > 1$ antes de chamar `brentq`; conferir $\sum x_i = \sum y_i = 1$ |
| Integração de gradiente $dp/ds$ em poço e linha (TPR / FPR) | [Aula 03](../03-prod-profile-calcs/index.html) · [Lista Rev. B](../../assignments/revisao-b.html) | EDO de 1ª ordem acoplada a $T(s)$ e PVT | `scipy.integrate.solve_ivp` (RK45) ou marcha espacial $\ge 100$ segmentos | Verificar sinal dos termos gravitacional, friccional e convectivo; checar transição bifásica ($p < p_b$) |
| Ponto de operação nodal (IPR $\cap$ TPR) e redes | [Aula 04](../04-nodal-analysis/index.html) · [Lista 01](../../assignments/lista-01.html) · [Projeto 1](../../assignments/projeto-01.html) | Raiz não linear (possivelmente múltipla) ou sistema algébrico | Varredura gráfica + `brentq` no ramo de alta vazão; `scipy.optimize.root` para redes | Estabilidade dinâmica ($dp_{req}/dq > dp_{disp}/dq$) e razão crítica no *choke* |
| Calibração de testes de poço ($C, n$; $J$) e declínio | [Aula 02](../02-prod-profile/index.html) · [Aula 03](../03-prod-profile-calcs/index.html) · [Lista Rev. B](../../assignments/revisao-b.html) | Regressão não linear de mínimos quadrados | `scipy.optimize.curve_fit` com limites físicos `bounds=(...)` | Resíduos sem tendência sistemática, incerteza dos parâmetros e $0{,}5 \le n \le 1{,}0$ |
""",
    review=[
        "Qual a diferença conceitual e prática entre convergência numérica, calibração de parâmetros e validação física independente de um modelo de produção?",
        "Por que a equação cúbica de estado de Peng–Robinson na forma $Z$ pode apresentar uma ou três raízes reais? Qual condição física ($Z > B$) toda raiz válida deve respeitar e como selecionar as raízes das fases líquida e vapor?",
        "Compare `scipy.optimize.brentq` e `scipy.optimize.fsolve` na determinação do ponto de operação entre uma curva IPR e uma curva TPR multifásica em formato de 'J'. Qual o risco de usar um método aberto sem inspeção gráfica?",
        "Por que interpolar uma tabela *Black-Oil* de $B_o(p)$ com um único *spline* cúbico cruzando a pressão de bolha $p_b$ produz erros físicos, e como contorná-los?",
        "Explique a relação entre `scipy.special.exp1(x)` e `scipy.special.expi(-x)` e cite um problema de reservatório e um problema térmico de garantia de escoamento onde essas funções especiais aparecem.",
        "Quais erros ocorrem ao alimentar pressão manométrica (`barg` ou `psig`) ou temperatura em `°C` diretamente em cálculos de fator de compressibilidade $Z$ e equações de fluxo de gás em termos de $p^2$?",
    ],
    extra_refs=[
        "Guo, B.; Liu, X.; Tan, X. *Petroleum Production Engineering*. 2nd ed., Elsevier, 2017 (Cap. 2 e Apêndice A — Propriedades de fluidos e fatores de conversão).",
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, Society of Petroleum Engineers, 2020 (Apêndice A — Sistemas de unidades SI e de campo; Apêndice D — Métodos numéricos para busca de raízes e integração de EDOs).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (§3.2 — Incertezas em modelos de produção; Apêndice J — Comunicação técnica em engenharia).",
    ],
)

# ==============================================================================
# 00b — Cadeia de Valor da Indústria de Petróleo e Gás
# ==============================================================================
D["00b-value-chain"] = dict(
    abstract=(
        "Estas notas situam as instalações de produção petrolíferas na cadeia de valor de óleo e gás (*upstream*, "
        "*midstream* e *downstream*) e detalham o ciclo de vida completo de desenvolvimento de um campo: prospecção e "
        "licenciamento, exploração e avaliação probabilística de reservas, estudos de viabilidade, seleção de conceito, "
        "pré-engenharia (*Front-End Engineering Design* — FEED), execução (EPC/EPCM), operação/gerenciamento integrado "
        "e descomissionamento (P&A). Analisam-se a lógica dos portões de decisão (*Decision Gates* DG0–DG4), a evolução "
        "da incerteza de CAPEX/DRILLEX/OPEX e o papel central da engenharia de produção e garantia de escoamento em "
        "cada etapa (Stanko, 2022, Cap. 5 e Cap. 6; Jansen, 2020, Cap. 1 e §8.3)."
    ),
    keywords=[
        "cadeia de valor", "ciclo de vida do campo", "portões de decisão",
        "FEED", "CAPEX", "OPEX", "avaliação probabilística", "descomissionamento"
    ],
    sections=[
        (
            "A cadeia produtiva e as fronteiras do sistema de produção",
            "Localização do curso",
            "A indústria de petróleo e gás divide-se tradicionalmente em *upstream* (exploração, desenvolvimento e produção), "
            "*midstream* (escoamento tronco, liquefação/GNL, estocagem e transporte) e *downstream* (refino, petroquímica e "
            "distribuição). Esta disciplina atua no coração físico do *upstream*: o sistema integrado que vai da região próxima "
            "ao poço (*near-wellbore*) até a medição fiscal e transferência de custódia dos fluidos estabilizados (Jansen, 2020, §1.4)."
        ),
        (
            "Fases iniciais: exploração, avaliação e quantificação de incertezas",
            "Fases da cadeia",
            "Projetos de E&P mobilizam bilhões de dólares sob forte incerteza geológica e de mercado. Por isso, o desenvolvimento "
            "é estruturado em fases sequenciais separadas por portões formais de decisão (*Decision Gates* — DGs), nos quais a "
            "maturidade técnica, a distribuição probabilística de reservas e os indicadores econômicos são auditados antes de "
            "comprometer novos recursos (Stanko, 2022, Cap. 5)."
        ),
        (
            "Seleção de conceito, pré-engenharia (FEED) e execução",
            "Concepção do Projeto",
            "Entre os portões DG2 e DG3 definem-se a arquitetura de poços, o arranjo submarino ou terrestre, a unidade de "
            "produção, a estratégia de garantia de escoamento e a capacidade nominal de processamento primário. Embora o gasto "
            "acumulado até o fim do FEED represente tipicamente menos de 5–8% do investimento total, essas decisões travam mais "
            "de 75–80% do custo de ciclo de vida do ativo."
        ),
        (
            "Operação, otimização contínua e descomissionamento",
            "Operação",
            "Iniciada a produção (*First Oil / First Gas*), o foco desloca-se do projeto conceitual para a vigilância (*surveillance*), "
            "alocação de vazões, remoção de gargalos (*debottlenecking*), gerenciamento de água/gás/integridade e, ao atingir o "
            "limite econômico, o tamponamento permanente de poços (P&A) e descomissionamento ambientalmente seguro das instalações."
        ),
    ],
    notes=[
        (
            "Localização do curso",
            "callout-note",
            "Fundamentação teórica",
            "Fronteiras físicas do sistema de produção na cadeia de valor",
            "Segundo **Jansen (2020, §1.4)**, para modelar rigorosamente um ativo de produção é indispensável definir suas "
            "**condições de contorno**:\n\n"
            "- **Fronteira de entrada (*upstream boundary*)**: o contorno da área de drenagem ou a região *near-wellbore* no "
            "reservatório, caracterizada pela pressão estática média $\\bar{p}_R$, temperatura $T_R$, saturações e composição do fluido;\n"
            "- **Fronteira de saída (*downstream boundary*)**: o ponto de entrega comercial (*sales/export point*), como a flange "
            "de entrada de um gasoduto de transporte a pressão contratual fixa ou a mangueira de *offloading* de um FPSO para um "
            "navio aliviador (*shuttle tanker*), onde óleo, gás e água devem atender especificações estritas de qualidade "
            "(BSW, salinidade, pressão de vapor RVP, ponto de orvalho de água e hidrocarbonetos, teor de $\\text{H}_2\\text{S}/\\text{CO}_2$)."
        ),
        (
            "Exploração e avaliação",
            "callout-tip",
            "Nota de engenharia",
            "Estimativa probabilística de reservas (P90, P50, P10) via Monte Carlo",
            "Na fase de avaliação (**Stanko, 2022, §5.1.1**), o volume de óleo ou gás *in place* — ex.: "
            "$N = \\dfrac{V_{rocha}\\,(N/G)\\,\\phi\\,(1 - S_{wc})}{B_{oi}}$ — depende de variáveis incertas correlacionadas medidas em "
            "poucos poços exploratórios. Em vez de um número determinístico único, atribuem-se distribuições de probabilidade a "
            "cada parâmetro e executa-se simulação de Monte Carlo para construir a curva de probabilidade acumulada complementar:\n\n"
            "- **P90 (estimativa conservadora / *low case*, associada a reservas provadas 1P)**: há 90% de probabilidade de a reserva real superar esse valor — base para verificar a resiliência financeira mínima do projeto;\n"
            "- **P50 (caso base / *best estimate*, associada a 2P)**: mediana ou valor esperado usado no caso base de concepção;\n"
            "- **P10 (*high case*, associada a 3P)**: há apenas 10% de chance de ser superado — fundamental para avaliar se a facilidade de superfície precisará de espaço/capacidade de expansão futura (*tie-ins* e *slots* sobressalentes)."
        ),
        (
            "Ponto de tomada de decisão #1",
            "callout-important",
            "Nota de engenharia",
            "O paradoxo flexibilidade vs. conhecimento e o funil de incerteza de CAPEX",
            "A capacidade da engenharia de alterar o conceito de produção é máxima nos portões iniciais (DG1/DG2) e cai drasticamente "
            "após a aprovação do FEED (DG3 / FID — *Final Investment Decision*), enquanto o capital comprometido cresce exponencialmente "
            "(**Stanko, 2022, §5.1–5.2**). A faixa típica de incerteza das estimativas de custo evolui como:\n\n"
            "- **Estudos de viabilidade (DG1 → DG2)**: $\\pm 40\\%$ a $\\pm 50\\%$ (triagem de múltiplos conceitos);\n"
            "- **Planejamento conceitual (DG2 → DG3)**: $\\pm 20\\%$ a $\\pm 30\\%$ (seleção do Cenário de Caso Base — BCS);\n"
            "- **Pré-engenharia / FEED (DG3 / Sanção)**: $\\pm 10\\%$ a $\\pm 15\\%$ (base para contratação EPC/EPCM e submissão do Plano de Desenvolvimento à ANP)."
        ),
        (
            "Estudos de viabilidade",
            "callout-note",
            "Observação",
            "Decomposição paramétrica de custos (CAPEX, DRILLEX e OPEX) na triagem de conceitos",
            "Para comparar dezenas de alternativas de desenvolvimento (número de poços $N_w$, tipo de plataforma, capacidade de "
            "processamento) ainda na fase de viabilidade, **Stanko (2022, §5.2.3, Eqs. 5-10 a 5-12)** mostra que os custos podem ser "
            "parametrizados em função das variáveis físicas de produção:\n\n"
            "- **CAPEX submarino**: $\\mathrm{CAPEX}_{sub} \\approx C_{fixo} + C_{var}\\,N_w$ (refletindo árvores de natal molhadas, *manifolds*, *flowlines* e umbilicais);\n"
            "- **DRILLEX (perfuração e completação)**: $\\mathrm{DRILLEX} = N_w \\cdot P_{poço}$ (em águas ultraprofundas do pré-sal, frequentemente representa 35–50% do investimento total do projeto!);\n"
            "- **OPEX anual**: $\\mathrm{OPEX}_t \\approx O_1\\,q_{L,t} + O_2\\,q_{g,t} + O_3\\,N_{w,t} + O_{fixo}$ (energia de compressão/bombeio, produtos químicos de garantia de escoamento, logística marítima, manutenção e *workovers*)."
        ),
        (
            "Concepção do Projeto",
            "callout-warning",
            "Atenção / Armadilha",
            "Garantia de escoamento (*Flow Assurance*) define o conceito antes do FEED",
            "Um erro clássico é tratar garantia de escoamento como problema operacional futuro. Conforme **Stanko (2022, Cap. 7)** e "
            "**Guo et al. (2017, Cap. 20–22)**, fenômenos termodinâmicos e termo-hidráulicos ditam decisões irreversíveis de hardware "
            "já na concepção:\n\n"
            "- **Hidratos de gás**: em lâminas d'água profundas ($T_{leito} \\approx 4\\ ^\\circ\\text{C}$) e altas pressões, exigem isolamento térmico das *flowlines*, linhas dedicadas de injeção de MEG/metanol no umbilical e unidades de regeneração de MEG no *topside*;\n"
            "- **Parafinas (*wax*) e incrustações (*scale*)**: impõem arquitetura submarina em *loop* (*dual flowlines*) para permitir passagem periódica de *pigs* de limpeza (*round-trip pigging*) a partir da plataforma;\n"
            "- **Corrosão por $\\text{CO}_2 / \\text{H}_2\\text{S}$**: determina a seleção metalúrgica (ligas resistentes à corrosão — CRA, *clad pipes*) de colunas de produção, *risers* e separadores, impactando fortemente o CAPEX."
        ),
        (
            "Projetos de pré-engenharia (cont.)",
            "callout-tip",
            "Observação",
            "O perfil de produção como insumo mestre do dimensionamento de facilidades",
            "Os pacotes técnicos do FEED — fluxogramas PFD e P&ID ([Aula 05](../05-flow-diagram-system/index.html)) e folhas de dados "
            "de separadores, bombas e compressores ([Aula 07](../07-prod-syst-calc/index.html)) — são dimensionados para os **picos "
            "assíncronos** do perfil de produção ([Aula 02](../02-prod-profile/index.html)): o pico de óleo ocorre no início do *plateau*, "
            "mas os picos de **água produzida** e de **RGO/compressão de gás** ocorrem anos depois, na maturidade do campo. Subestimar "
            "a capacidade de tratamento de água produzida é uma das causas mais frequentes de perda precoce de *plateau* em FPSOs."
        ),
        (
            "Operação",
            "callout-note",
            "Observação",
            "Vigilância operacional (*Surveillance*) e atualização do modelo integrado",
            "A produção real raramente replica a previsão do PDO devido a heterogeneidades geológicas não amostradas e variações de "
            "eficiência operacional (*uptime*). Os dados medidos na operação (pressão, temperatura, testes de poço e evolução de BSW/RGO) "
            "alimentam continuamente a calibração (*history matching*) do modelo integrado reservatório–poço–rede ([Aula 03](../03-prod-profile-calcs/index.html) "
            "e [Aula 04](../04-nodal-analysis/index.html)), orientando campanhas de estimulação, ajuste de *gas-lift*, *infill drilling* "
            "e projetos de recuperação avançada (IOR/EOR)."
        ),
        (
            "Descomissionamento e abandono",
            "callout-important",
            "Nota de engenharia",
            "Integridade permanente no P&A (*Plugging & Abandonment*) e provisão ABEX",
            "O descomissionamento (**Stanko, 2022, §5.5**) não é apenas remoção estrutural: o maior risco ambiental e financeiro reside "
            "no **abandono permanente de poços (P&A)**, que exige restabelecer o selo geológico (*cap rock*) com barreiras permanentes "
            "verificadas de cimento de rocha a rocha (*rock-to-rock*, abrangendo seção interna, revestimento e anular cimentado) para "
            "impedir migração de fluidos por séculos. No Brasil, a Resolução ANP nº 817/2020 regulamenta o Programa de Descomissionamento "
            "de Instalações (PDI), e o custo de abandono (**ABEX**) deve ser provisionado contabilmente ao longo da vida produtiva do campo."
        ),
    ],
    synthesis=r"""
A tabela abaixo consolida os portões de decisão (*Decision Gates*) do desenvolvimento de campos de petróleo e gás (**Stanko, 2022, Cap. 5**) e mostra como cada etapa se conecta diretamente aos módulos técnicos estudados nas aulas seguintes de EPET-067:

| Fase do Ciclo de Vida | Portão de Saída (*Gate*) | Incerteza Típica de Custo | Entregáveis de Engenharia de Produção e Facilidades | Conexão Direta na Disciplina |
|:---|:---:|:---:|:---|:---|
| **Exploração & Avaliação** | **DG1** (Declaração de Comercialidade) | — (foco em volume P90/P50/P10) | Testes de formação (DST/RFT), amostragem PVT de fundo/separador, estimativa preliminar de IP | [Aula 03](../03-prod-profile-calcs/index.html) · [Aula 06](../06-phase-diagram-flash-calcs/index.html) |
| **Estudos de Viabilidade** | **DG2** (*Concept Planning*) | $\pm 40\text{--}50\%$ | Triagem de conceitos onshore/offshore, modelos simplificados MBAL + potencial de produção, VPL preliminar | [Aula 01](../01-prod-syst-layout/index.html) · [Aula 02](../02-prod-profile/index.html) · [Projeto 1](../../assignments/projeto-01.html) |
| **Seleção de Conceito** | **DG3** (Aprovação do Caso Base — BCS) | $\pm 20\text{--}30\%$ | Número e tipo de poços, arquitetura submarina (*template* vs. satélite), BFD, estratégia de garantia de escoamento e elevação artificial | [Aula 01](../01-prod-syst-layout/index.html) · [Aula 04](../04-nodal-analysis/index.html) · [Aula 05](../05-flow-diagram-system/index.html) |
| **Pré-Engenharia (FEED)** | **DG4 / FID** (Sanção & Submissão PDO/ANP) | $\pm 10\text{--}15\%$ | PFD e P&ID preliminares, balanços de massa/energia (DWSIM/HYSYS), dimensionamento de separadores e linhas | [Aula 05](../05-flow-diagram-system/index.html) · [Aula 07](../07-prod-syst-calc/index.html) · [Aula 08](../08-dwsim/index.html) · [Projeto 2](../../assignments/projeto-02.html) |
| **Execução (EPC / EPCM)** | *First Oil / First Gas* | Orçamento contratado | Engenharia de detalhamento, P&ID *as-built*, perfuração/completação, pré-comissionamento, *hydrotest* e *start-up* | [Aula 01](../01-prod-syst-layout/index.html) · [Aula 05](../05-flow-diagram-system/index.html) |
| **Operação & Abandono** | Fim de concessão / PDI | OPEX + ABEX reais | Análise nodal contínua, alocação de vazão, *debottlenecking*, *pigging*, *workover*, IOR/EOR e P&A | [Aula 04](../04-nodal-analysis/index.html) · [Aula 09](../09-exercise-phase-diagram-flash/index.html) |
""",
    review=[
        "Descreva as fases do ciclo de vida de um campo de petróleo e gás e explique a função técnica e econômica de cada portão de decisão (*Decision Gate*).",
        "Como evolui a relação entre a capacidade de influenciar o projeto, a incerteza das estimativas de CAPEX e o capital comprometido entre a descoberta e a operação?",
        "Diferencie as estimativas probabilísticas P90, P50 e P10 de reservas recuperáveis e explique como cada uma impacta o dimensionamento e a flexibilidade das facilidades de produção.",
        "Por que estudos de garantia de escoamento (hidratos, parafinas, incrustações e corrosão) precisam ser resolvidos antes do encerramento do FEED, e não apenas durante a operação?",
        "Quais são os picos assíncronos de vazão (óleo, gás, água e líquido total) ao longo da vida de um campo e como eles governam o projeto da planta de processamento primário?",
        "Quais as principais atividades de engenharia e requisitos de integridade envolvidos no descomissionamento e abandono permanente de poços (P&A)?",
    ],
    extra_refs=[
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (Cap. 1 — Introdução e fronteiras do sistema de produção; §8.3 — Planejamento de desenvolvimento e gerenciamento de campo).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Cap. 5 — *The Field Development Process*, pp. 123–142; Cap. 6 — *Offshore Structures*; Cap. 7 — *Flow Assurance Management*).",
    ],
)

# ==============================================================================
# 01 — Layout e Componentes do Sistema de Produção
# ==============================================================================
D["01-prod-syst-layout"] = dict(
    abstract=(
        "Estas notas descrevem a arquitetura física e funcional dos sistemas de produção de petróleo e gás natural "
        "(*onshore* e *offshore*), cobrindo toda a cadeia desde a região próxima ao poço (*near-wellbore*), completação "
        "e barreiras de segurança de subsuperfície (DHSV/SCSSV, *packer*, árvore de natal seca vs. molhada), até "
        "arranjos submarinos (*templates*, poços satélites, *jumpers*, *manifolds*, PLEM/PLET, umbilicais, *flowlines* "
        "e *risers*), sistemas de medição/teste de poços e facilidades de superfície. Discutem-se os critérios técnicos "
        "e econômicos que distinguem desenvolvimentos terrestres e marítimos, bem como campos de óleo e de gás "
        "(Guo, Liu & Tan, 2017, Cap. 1 e Cap. 9; Stanko, 2022, Cap. 1 e Cap. 6; Jansen, 2020, §1.4)."
    ),
    keywords=[
        "sistema de produção", "arquitetura submarina", "árvore de natal",
        "barreiras de segurança", "manifold", "template", "PLEM", "PLET", "teste de poços"
    ],
    sections=[
        (
            "O sistema de produção integrado, funções e elementos",
            "O que é o sistema de produção",
            "O sistema de produção compreende todos os equipamentos interligados que transportam, controlam, separam, "
            "tratam, medem e exportam os fluidos desde a formação produtora até o ponto de transferência de custódia "
            "(Jansen, 2020, §1.4). Sob a ótica da engenharia de sistemas, nenhum componente opera isoladamente: "
            "reservatório, coluna de produção, linhas e planta de processo estão acoplados hidraulicamente, termicamente "
            "e termodinamicamente."
        ),
        (
            "Arquitetura submarina, completação e arranjos de poços",
            "Sistema de produção petrolífera",
            "Em desenvolvimentos marítimos (*offshore*), especialmente em águas profundas e ultraprofundas como na margem "
            "brasileira e no Mar do Norte, as cabeças de poço e os equipamentos de coleta operam no leito marinho (*wet trees*) "
            "e conectam-se a unidades estacionárias de produção (FPSOs, semissubmersíveis, Spars ou TLPs) por meio de "
            "*flowlines*, *risers* e umbilicais eletro-hidráulicos (Stanko, 2022, Cap. 6)."
        ),
        (
            "Estruturas de coleta, *manifolds*, PLEM/PLET e teste de poços",
            "Módulo manifold",
            "*Manifolds*, PLEMs e PLETs racionalizam a malha submarina ao consolidar a produção (ou distribuir a injeção) "
            "de múltiplos poços em troncos coletores, reduzindo o número de *risers* na plataforma, viabilizando *pigging* "
            "e permitindo o teste periódico ou medição multifásica individual de cada poço para alocação de produção."
        ),
        (
            "Sistemas terrestres (*onshore*) e comparação estratégica de desenvolvimentos",
            "Sistema de produção em terra",
            "Embora campos terrestres contenham exatamente os mesmos elementos funcionais (poço, cabeça, *choke*, linha de "
            "coleta, *manifold*, separador de teste e estação coletora), o acesso direto à cabeça do poço altera radicalmente "
            "o custo de perfuração e intervenção, o espaçamento de poços, a filosofia de elevação artificial e o perfil econômico "
            "do empreendimento."
        ),
    ],
    notes=[
        (
            "Funções do sistema de produção",
            "callout-important",
            "Nota de engenharia",
            "Acoplamento hidráulico global e migração de gargalos",
            "Reservatório, completação, coluna (*tubing*), *choke*, *flowline*, *manifold*, *riser*, separador e sistema de "
            "compressão/exportação formam um único circuito em série/paralelo: a pressão mantida no separador primário ($p_{sep}$) "
            "propaga-se a montante como contrapressão até a face da formação ($p_{wf}$), condicionando o *drawdown* ($p_R - p_{wf}$) "
            "e a vazão produzida. Por isso, **o ótimo de um componente isolado raramente coincide com o ótimo do sistema integrado**: "
            "ampliar o diâmetro de uma *flowline* só eleva a produção se a perda de carga superficial for o fator limitante e pode "
            "deslocar o gargalo (*bottleneck migration*) para a capacidade de gás/água do separador ou para a velocidade erosional "
            "no *choke* ([Aula 04](../04-nodal-analysis/index.html))."
        ),
        (
            "Elementos do sistema de produção",
            "callout-note",
            "Fundamentação teórica",
            "Equipamentos de subsuperfície e filosofia das duas barreiras de segurança",
            "Entre a formação produtora e a árvore de natal na cabeça do poço existem elementos críticos de integridade que todo "
            "engenheiro de produção deve considerar nos cálculos hidráulicos (**Guo, Liu & Tan, 2017, §1.2–1.5 e Cap. 9; Stanko, 2022, §6.1.2**):\n\n"
            "1. **Coluna de produção (*tubing*) e *production packer***: o fluido deve escoar pelo *tubing* dimensionado para a vazão "
            "do poço (e substituível em *workover*), enquanto o *packer* veda o espaço anular entre *tubing* e revestimento de produção "
            "(*casing*), protegendo o revestimento contra altas pressões e fluidos corrosivos ($\\text{CO}_2, \\text{H}_2\\text{S}$).\n"
            "2. **Válvula de segurança de subsuperfície (DHSV / SCSSV — *Surface-Controlled Subsurface Safety Valve*)**: instalada na "
            "coluna cerca de $30\\text{--}100\\text{ m}$ abaixo do leito marinho (ou da superfície), mantida aberta por pressão hidráulica "
            "via linha de controle. Em caso de perda de pressão hidráulica, incêndio ou dano catastrófico à cabeça do poço, uma mola "
            "fecha a válvula automaticamente (*fail-safe closed*).\n"
            "3. **Princípio das duas barreiras independentes (NORSOK D-010 / ANP SGIP)**: durante toda a operação de poços surgentes, "
            "devem existir ao menos **duas barreiras testadas e independentes** entre o reservatório e o meio ambiente — tipicamente:\n"
            "   - *Barreira primária*: fluido no anular + *packer* + coluna abaixo da DHSV + própria DHSV;\n"
            "   - *Barreira secundária*: revestimento de produção cimentado + cabeça de poço + válvula mestra (*master valve*) da árvore de natal."
        ),
        (
            "Componentes do sistema de produção e injeção submarino",
            "callout-tip",
            "Nota de engenharia",
            "Árvore de natal seca (*dry tree*) vs. árvore de natal molhada (*wet tree*) e o papel do umbilical",
            "Conforme **Stanko (2022, §6.1.2, Tabela 6-1)**, a localização da árvore de natal é um dos divisores de águas na concepção "
            "de campos *offshore*:\n\n"
            "- **Árvore de natal seca (*dry x-mas tree*)**: instalada no convés de plataformas fixas (jaquetas), TLPs ou Spars; permite "
            "acesso vertical direto aos poços com sonda ou *wireline/coiled tubing* da própria plataforma (baixo OPEX de intervenção), "
            "mas limita o alcance horizontal aos poços perfurados a partir da unidade e torna a plataforma sensível ao peso de múltiplos *risers* rígidos;\n"
            "- **Árvore de natal molhada (ANM / *wet x-mas tree*)**: instalada no leito marinho (padrão dominante em FPSOs de águas "
            "profundas e ultraprofundas no Brasil, $>1000\\text{--}2200\\text{ m}$); confere enorme flexibilidade espacial para drenar "
            "grandes áreas reservatório, porém qualquer intervenção mecânica pesada no poço exige contratar uma sonda/embarcação "
            "dedicada de alto custo diário.\n\n"
            "Em sistemas submarinos, o **umbilical eletro-hidráulico** funciona como o \"cordão umbilical\" entre a UEP e as ANMs/*manifolds*, "
            "abrigando tubos de fluido hidráulico de alta pressão (acionamento de válvulas), cabos elétricos/fibra óptica (leitura de "
            "sensores permanentes de fundo PDG e de cabeça) e linhas de injeção contínua de produtos químicos (MEG/metanol anti-hidrato, "
            "inibidores de incrustação, parafina e corrosão)."
        ),
        (
            "Template wells",
            "callout-tip",
            "Observação",
            "*Template* integrado versus poços satélites com *manifold* em *cluster*",
            "Poços agrupados em *template* compartilham uma fundação estrutural única e um *manifold* integrado (muito comuns no Mar do "
            "Norte, como em Vega, Åsgard e Ormen Lange — **Stanko, 2022, Cap. 6**), dispensando mobilizações repetidas da sonda de "
            "perfuração e encurtando *jumpers* e umbilicais. Em contrapartida, limitam o número de *slots* pré-fabricados (4, 6 ou 8) "
            "e exigem poços direcionais de grande afastamento para atingir zonas distantes do reservatório. No pré-sal brasileiro, "
            "predominam poços **satélites** individuais (ou em *clusters* com *manifold* submarino), interligados diretamente ao FPSO "
            "ou ao *manifold* por linhas flexíveis ou rígidas, privilegiando a antecipação do primeiro óleo (*early production*) e "
            "flexibilidade de locação geológica."
        ),
        (
            "Jumpers",
            "callout-note",
            "Nota de engenharia",
            "Requisitos de *pigging* (*round-trip pigging*) no layout de *manifolds* e *flowlines*",
            "Ao interligar um *template* ou *manifold* submarino distante à plataforma, raramente se instala uma única linha de produção "
            "isolada quando há risco de deposição de parafina ou formação de hidratos (**Guo et al., 2017, Cap. 22; Stanko, 2022, §7.6**). "
            "Projetam-se **linhas duplas (*dual flowlines*)** conectadas no *manifold* por uma válvula de laço de *pig* (*pigging loop*): "
            "isso permite lançar o *pig* a partir do lançador no convés do FPSO por uma linha e recebê-lo de volta pela linha gêmea "
            "(*round-trip pigging*), removendo depósitos parafínicos e líquidos acumulados sem intervenção submarina. Os raios mínimos "
            "de curvatura ($\\ge 3D\\text{ a }5D$) dos *jumpers* e do PLEM devem ser compatíveis com a passagem do *pig*."
        ),
        (
            "Manifold e teste de poços (medições)",
            "callout-important",
            "Nota de engenharia",
            "Teste de poços, medidores multifásicos (MPFM) e alocação de produção",
            "Medir periodicamente as vazões individuais de óleo, gás e água de cada poço ($q_o, q_g, q_w$) é requisito regulatório "
            "(Resolução Conjunta ANP/Inmetro nº 1/2013) e condição indispensável para calibrar as curvas IPR/TPR ([Aula 03](../03-prod-profile-calcs/index.html)) "
            "e detectar irrupção de água/gás. Existem três abordagens complementares:\n\n"
            "1. **Separador de teste dedicado**: uma linha de teste exclusiva conduz um poço por vez do *manifold* até o separador de "
            "teste na superfície, onde as fases separadas são medidas com boa exatidão ($\\pm 1\\text{--}3\\%$), mas exige uma linha/"
            "*riser* extra e tempo de estabilização de várias horas por poço;\n"
            "2. **Medidor multifásico submarino ou de superfície (MPFM)**: mede óleo, gás e água em linha sem separação física "
            "(combinando Venturi, capacitância/micro-ondas e densitometria gama), eliminando a linha de teste, porém com maior "
            "incerteza ($\\pm 5\\text{--}10\\%$, degradando em frações volumétricas de gás $\\text{GVF} > 90\\text{--}95\\%$);\n"
            "3. **Medição Virtual de Vazão (*Virtual Flow Metering* — VFM)**: estima a vazão em tempo real a partir dos sensores de "
            "pressão e temperatura permanentes (PDG no fundo, sensores a montante/jusante do *choke* na ANM) usando modelos físicos "
            "calibrados de IPR, TPR e *choke* ([Aula 04](../04-nodal-analysis/index.html)).\n\n"
            "Na **alocação de produção**, a soma das vazões estimadas dos $N_w$ poços nunca coincide exatamente com a **medição fiscal** "
            "na saída da planta (incerteza $\\lesssim 0{,}25\\text{--}0{,}5\\%$ para óleo e $\\lesssim 1\\%$ para gás), aplicando-se um "
            "fator de reconciliação/rateio proporcional."
        ),
        (
            "Produção onshore vs offshore",
            "callout-tip",
            "Observação",
            "Por que campos marítimos exigem poucos poços de altíssima produtividade?",
            "Em um campo terrestre maduro (como na Bacia Sergipe-Alagoas, ex. Tabuleiro do Martins na [Lista 03](../../assignments/lista-03.html)), "
            "um poço raso com unidade de bombeio mecânico pode ser econômico produzindo $5\\text{--}30\\text{ m}^3/\\text{d}$, pois o "
            "DRILLEX e o OPEX de intervenção com sonda de produção terrestre (*workover rig*) são baixos. Já em águas ultraprofundas "
            "(pré-sal), onde um único poço completado e interligado pode superar $\\text{US\\$ }80\\text{--}150\\text{ milhões}$, a "
            "viabilidade econômica exige poços capazes de produzir $2\\,000\\text{--}7\\,000\\text{ Sm}^3/\\text{d}$ ($12\\,000\\text{--}45\\,000\\text{ bbl/d}$) "
            "de óleo por poço, o que impõe completações de grande diâmetro ($5\\tfrac{1}{2}\"\\text{ a }7\"$), monitoramento inteligente "
            "e injeção de água/gás planejada desde o início da produção (**Stanko, 2022, Cap. 5–6**)."
        ),
        (
            "Desenvolvimento de campos de petróleo vs gás",
            "callout-note",
            "Observação",
            "Restrições de escoamento e monetização: óleo vs. gás associado e não associado",
            "O petróleo estabilizado tem alta densidade energética líquida e mercado global *spot*, podendo ser estocado nos tanques "
            "do casco de um FPSO ($1{,}0\\text{--}2{,}0\\text{ milhões de barris}$, **Stanko, 2022, Tabela 6-1**) e escoado por navios "
            "aliviadores (*offloading*) mesmo a centenas de quilômetros da costa. O gás natural, por ter massa específica muito menor, "
            "não pode ser estocado economicamente em grandes volumes na plataforma sem liquefação (FLNG): depende de gasodutos até "
            "a costa com contratos de longo prazo (*take-or-pay*, *plateau* de 15–25 anos) ou de compressores de alta pressão para "
            "reinjeção no reservatório (controle de *flaring* exigido pela ANP, recuperação secundária/WAG e gestão de $\\text{CO}_2$)."
        ),
    ],
    synthesis=r"""
A tabela abaixo sintetiza a função hidráulica/operacional, as variáveis monitoradas e os modos típicos de falha/restrição de cada elo da cadeia física estudada nesta aula (**Guo, Liu & Tan, 2017, Cap. 1 e 9–11; Stanko, 2022, Cap. 6–7; Jansen, 2020, §1.4**):

| Elo do Sistema | Componentes Principais | Função no Sistema Integrado | Variáveis-Chave de Engenharia | Principais Gargalos / Riscos Operacionais |
|:---|:---|:---|:---|:---|
| **1. Reservatório & *Near-Wellbore*** | Zona canhoneada, *gravel pack*/tela, fraturas | Entrega de fluidos do meio poroso ao fundo do poço | $\bar{p}_R, p_{wf}, T_R, k, h, S$ (IPR — [Aula 03](../03-prod-profile-calcs/index.html)) | Depleção, dano à formação (*skin*), cone de água/gás, produção de areia, *condensate banking* |
| **2. Coluna de Produção & Poço** | *Tubing*, *packer*, DHSV/SCSSV, mandris de *gas-lift* / BCS | Condução vertical/inclinada com contenção segura em duas barreiras | $d_{tub}, L, \theta, H_L$, $\Delta p_{grav}, \Delta p_{fric}$ (TPR — [Aula 03](../03-prod-profile-calcs/index.html)) | Perda hidrostática elevada, *liquid loading* em gás, incrustação (*scale*), corrosão |
| **3. Cabeça de Poço & Controle** | Árvore de natal (seca/molhada), válvula *choke* (*bean*/*needle*) | Isolamento seguro, regulagem de vazão e desacoplamento de pressão | $p_{wh}, p_{dc}, T_{wh}, d_{choke}$ ([Aula 04](../04-nodal-analysis/index.html)) | Erosão por areia/alta velocidade, resfriamento Joule–Thomson e bloqueio por hidratos |
| **4. Coleta & Transporte Multifásico** | *Jumpers*, *templates*, *manifolds*, PLEM/PLET, *flowlines*, *risers*, umbilicais | Agrupamento de poços, transporte até a UEP, injeção química e *pigging* | $p_{man}, \Delta p_{FL}, U$ (troca térmica), $v_{eros}$ (FPR — [Aula 03](../03-prod-profile-calcs/index.html)) | Golfadas severas (*severe slugging* no *riser*), deposição de parafina/hidratos, contrapressão entre poços |
| **5. Processamento Primário & Exportação** | Separadores trifásicos, tratadores de óleo/água, compressores, medição fiscal | Separação de fases, enquadramento comercial e compressão/bombeio | $p_{sep}, T_{sep}, t_{res}, K_i, W_{comp}$ ([Aulas 05–09](../05-flow-diagram-system/index.html)) | Limite de tratamento de água/gás, espumas e emulsões estáveis, *surge* em compressores |
""",
    review=[
        "Liste as seis funções primordiais de um sistema de produção de petróleo e gás e indique as fronteiras inicial e final do sistema.",
        "Explique o princípio das duas barreiras independentes de segurança em um poço produtor e descreva a função do *packer* de produção e da válvula DHSV (SCSSV).",
        "Compare árvores de natal secas (*dry trees*) e árvores de natal molhadas (*wet trees*) quanto à escolha da plataforma, custo de intervenção (*workover*) e flexibilidade de locação de poços.",
        "Diferencie poços agrupados em *template* de poços satélites interligados a *manifold*, apontando as vantagens e limitações de cada arranjo e a função dos *jumpers*, PLEM e PLET.",
        "Compare os três métodos de determinação da vazão individual de poços (separador de teste, medidor multifásico MPFM e medição virtual VFM) e explique por que é necessária a reconciliação/alocação frente à medição fiscal.",
        "Por que campos de gás natural exigem *plateaus* contratuais longos (10–30 anos) e infraestrutura dedicada antes do início da produção, ao passo que campos de óleo *offshore* privilegiam *plateaus* mais altos e curtos (3–12 anos) com FPSOs?",
    ],
    extra_refs=[
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (§1.4 — *Oil and Gas Production Systems*, pp. 19–23).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Cap. 1 — *Field Performance*; Cap. 6 — *Offshore Structures for Oil and Gas Production*, arquitetura de cabeça de poço e estratégia de segurança, pp. 143–157).",
    ],
)

# ==============================================================================
# 02 — Perfil de Produção
# ==============================================================================
D["02-prod-profile"] = dict(
    abstract=(
        "Estas notas estudam o planejamento e o comportamento físico-econômico do perfil de produção (*production scheduling*) "
        "de poços e campos de óleo e gás: fases de *ramp-up*, *plateau* (Modo A — vazão controlada via *choke*) e declínio "
        "(Modo B — operação no potencial do sistema com *choke* aberto), otimização da altura e duração do *plateau* via Valor "
        "Presente Líquido (VPL), impacto dos fluidos associados (água, gás livre e condensado) e fenômenos sensíveis à vazão "
        "(*coning*), além do diagnóstico físico dos gargalos de subsuperfície e superfície que determinam o fim do *plateau* "
        "(Stanko, 2022, Cap. 1 e §5.2.3; Guo, Liu & Tan, 2017, Cap. 7, 8 e 12; Jansen, 2020, §8.3)."
    ),
    keywords=[
        "perfil de produção", "plateau", "declínio de produção", "Arps",
        "VPL", "cone de água e gás", "capacidade de processamento", "gargalos"
    ],
    sections=[
        (
            "Cronograma e modos de operação do perfil de produção",
            "Sistema de produção (um poço)",
            "O perfil de produção $q(t)$ é a espinha dorsal técnico-econômica de um ativo de E&P: ele traduz a interação "
            "dinâmica entre a depleção do reservatório, a hidráulica dos poços e os limites das instalações de superfície ao "
            "longo de décadas de operação, determinando tanto o dimensionamento dos equipamentos (CAPEX) quanto o fluxo de "
            "caixa descontado (VPL) do projeto (Stanko, 2022, §1.5 e §5.2.3)."
        ),
        (
            "*Plateau*: dimensionamento técnico-econômico, altura, duração e fluidos associados",
            "Como definir",
            "Definir a taxa de *plateau* $q_{pl}$ exige equilibrar objetivos conflitantes: taxas elevadas antecipam receitas "
            "no cálculo do VPL, mas encarecem poços e plantas, encurtam o período de utilização plena da UEP e podem deflagrar "
            "irrupção precoce de água ou gás no reservatório."
        ),
        (
            "Mecanismos físicos do fim do *plateau*, perdas de energia e gargalos",
            "Por que ocorre o fim",
            "O *plateau* encerra-se no exato instante em que o potencial máximo entregável pelo sistema integrado cai abaixo "
            "da vazão alvo $q_{pl}$ — quer por exaustão da folga de pressão disponível no *choke* frente à depleção do "
            "reservatório, quer pela saturação física de alguma unidade de processamento na superfície (água, gás ou líquido total)."
        ),
    ],
    notes=[
        (
            "Perfil de produção: Intro",
            "callout-note",
            "Fundamentação teórica",
            "As quatro etapas do perfil de vida de um campo e o limite econômico",
            "Conforme **Stanko (2022, §1.5)** e **Jansen (2020, §8.3)**, o histórico completo de produção de um campo convencional "
            "exibe quatro estágios distintos:\n\n"
            "1. **Construção / *Ramp-up* (*build-up*)**: entrada escalonada de novos poços conforme o cronograma da sonda de "
            "perfuração e interligação submarina (*tie-in*), até atingir a capacidade nominal da planta;\n"
            "2. **Patamar constante (*Plateau* — Modo A)**: a capacidade potencial de entrega dos poços excede a meta $q_{pl}$; o "
            "excesso de energia é dissipado de forma controlada nos *chokes* (ou gerenciado pela abertura gradual de novos poços);\n"
            "3. **Declínio (*Decline* — Modo B)**: os *chokes* atingem 100% de abertura (ou os sistemas de elevação artificial/compressão "
            "atingem potência máxima) e a vazão passa a seguir a queda natural do potencial de produção $q_{pp}(t)$;\n"
            "4. **Abandono no limite econômico ($q_{econ}$)**: a produção é encerrada não quando o reservatório seca fisicamente, mas "
            "quando a receita líquida iguala o custo operacional ($q_{econ}\\cdot P_{HC}\\cdot(1 - \\text{royalties}) \\approx \\mathrm{OPEX}_{fixo+var}$), "
            "como exemplificado pelo critério de corte de $7{,}5\\times 10^5\\text{ Sm}^3/\\text{d}$ no [Projeto Computacional 1](../../assignments/projeto-01.html)."
        ),
        (
            'Modo "B" de operação da produção: Modo de declínio',
            "callout-tip",
            "Fundamentação teórica",
            "Família de curvas de declínio de Arps na fase pós-*plateau*",
            "Quando o campo entra no Modo B (operação em capacidade plena sob pressão de separação/fundo aproximadamente constante), "
            "a evolução temporal da vazão é classicamente descrita pelas **equações empíricas/semi-analíticas de Arps (1945)**, "
            "detalhadas em **Guo, Liu & Tan (2017, Cap. 8, Eqs. 8.1–8.25)**:\n\n"
            "$$q(t) = \\frac{q_i}{\\left[1 + b\\,D_i\\,(t - t_i)\\right]^{1/b}}$$\n\n"
            "em que $q_i$ é a vazão no início do declínio ($t_i = t_{pl}$), $D_i = -\\left.\\frac{1}{q}\\frac{dq}{dt}\\right|_{t_i}$ "
            "é a taxa nominal inicial de declínio [$\\text{ano}^{-1}$ ou $\\text{d}^{-1}$] e $b$ é o expoente hiperbólico ($0 \\le b \\le 1$):\n\n"
            "- **Declínio exponencial ($b = 0$)**: $q(t) = q_i e^{-D_i(t - t_i)}$, característico de reservatórios subsaturados ou de "
            "gás seco cujo potencial decresce linearmente com a acumulada ([Aula 03](../03-prod-profile-calcs/index.html));\n"
            "- **Declínio hiperbólico ($0 < b < 1$)**: típico de gás em solução (*solution-gas drive*), reservatórios estratificados sem fluxo cruzado e poços com suporte parcial;\n"
            "- **Declínio harmônico ($b = 1$)**: $q(t) = q_i / [1 + D_i(t - t_i)]$, associado a segregação gravitacional ou forte influxo de água.\n\n"
            "*Atenção*: ajustar curvas de Arps durante a fase de *plateau* (onde a vazão é artificialmente restrita pelo *choke*) é um "
            "erro conceitual grave — a análise de declínio (DCA) só é fisicamente válida quando o poço opera no seu limite de capacidade."
        ),
        (
            "Relação entre comprimento",
            "callout-tip",
            "Nota de engenharia",
            "Balanço de volumes do *plateau* e existência de um ótimo econômico de VPL",
            "Em primeira aproximação, o volume recuperado durante o *plateau* é $N_{p,pl} = q_{pl}\\cdot t_{pl}\\cdot \\text{uptime}$. "
            "Se uma fração $f_{pl}$ das reservas recuperáveis totais $N_{rec}$ é produzida antes do início do declínio (tipicamente "
            "$f_{pl} \\approx 0{,}35\\text{--}0{,}55$ em óleo e $0{,}55\\text{--}0{,}75$ em gás seco), então $t_{pl} = \\dfrac{f_{pl}\\,N_{rec}}{q_{pl}\\cdot\\text{uptime}}$. "
            "Dobrar $q_{pl}$ corta a duração do *plateau* pela metade.\n\n"
            "No estudo analítico de **Stanko (2022, §5.2.3 e Apêndice I)** para um campo *offshore*, demonstra-se por que o VPL apresenta "
            "um **máximo interior** em função da capacidade instalada $q_{pl}$ (e do número de poços $N_w$): para taxas muito baixas, "
            "o fator de desconto $(1+d)^{-t}$ corroi o valor presente dos barris produzidos décadas no futuro; para taxas excessivamente "
            "altas, o salto de CAPEX da planta e de DRILLEX de poços adicionais — que ficarão ociosos logo após um *plateau* curtíssimo — "
            "destrói o VPL do projeto."
        ),
        (
            "Estimativa da altura e duração",
            "callout-note",
            "Observação",
            "Escolha da taxa de *plateau*: contratos de gás vs. otimização em óleo",
            "Em campos de gás não associado, $q_{pl}$ e a cláusula de flexibilidade sazonal (*swing factor*) são amarrados a contratos "
            "de venda de longo prazo (15–30 anos, $2\\text{--}5\\%$ de $G_{rec}/\\text{ano}$) com penalidades severas caso o campo falhe "
            "em entregar a vazão contratada (como estudado no [Projeto Computacional 1](../../assignments/projeto-01.html)). Em campos "
            "de óleo ($8\\text{--}12\\%$ de $N_{rec}/\\text{ano}$), a meta resulta de otimização de VPL sob restrição técnica da "
            "**Taxa Máxima Eficiente (MER — *Maximum Efficient Rate*)** do reservatório."
        ),
        (
            "Altura do plateau e os fluidos associados",
            "callout-warning",
            "Fundamentação teórica",
            "Cone de água e gás (*water/gas coning*) e evolução de RGO e BSW",
            "Em reservatórios com aquífero de fundo (*bottom water*) ou capa de gás (*gas cap*), o *drawdown* $\\Delta p = p_R - p_{wf}$ "
            "aplicado nos canhoneados deforma localmente os contatos água-óleo (WOC) e gás-óleo (GOC) (**Stanko, 2022, §2.1.6; Guo et al., "
            "2017, §12.3–12.4**). Existe uma **vazão crítica de cone** ($q_{crit} \\propto \\Delta\\rho\\, g\\, k_h h^2 / (\\mu_o B_o)$), "
            "resultante do equilíbrio entre forças gravitacionais restauradoras ($\\Delta\\rho\\, g$) e forças viscosas de arraste. "
            "Acima de $q_{crit}$, ocorre irrupção (*breakthrough*) rápida de água ou gás livre no poço:\n\n"
            "- **Aumento do corte de água (*Water Cut* / BSW)**: eleva a densidade da mistura na coluna ($\\rho_m \\uparrow$), aumentando "
            "drasticamente a perda de carga gravitacional no *tubing* e podendo \"matar\" o poço por falta de energia de elevação;\n"
            "- **Aumento abrupto da RGO**: a princípio reduz o peso hidrostático da coluna, mas logo eleva a perda por atrito em alta "
            "velocidade, esgota a energia compressiva do reservatório e satura o sistema de compressão de gás na superfície."
        ),
        (
            "Efeitos da taxa do plateau",
            "callout-warning",
            "Atenção / Armadilha",
            "Danos mecânicos por *drawdown* excessivo: produção de areia e compactação",
            "Além da irrupção precoce de fluidos indesejados, operar poços com vazões e *drawdowns* acima do limite geomecânico da "
            "rocha reservatório (**Guo et al., 2017, Cap. 12 e Cap. 16**) provoca desagregação de formações pouco consolidadas "
            "(**produção de areia**, causando erosão severa em telas, *tubing* e *chokes*, conforme [Aula 04](../04-nodal-analysis/index.html)), "
            "migração de finos com entupimento de poros (*skin* crescente) e fechamento de fraturas naturais ou canais de alta permeabilidade."
        ),
        (
            "Capacidade de processamento",
            "callout-important",
            "Nota de engenharia",
            "Gargalos de superfície e por que $p_{sep}$ é mantida constante",
            "Toda planta de processamento primário possui **quatro tetos operacionais simultâneos**: capacidade máxima de óleo "
            "($q_{\\bar{o},\\max}$), de líquido total ($q_{L,\\max} = q_{\\bar{o}} + q_{\\bar{w}}$), de tratamento/descarte/reinjeção de "
            "água produzida ($q_{\\bar{w},\\max}$) e de separação/compressão de gás ($q_{\\bar{g},\\max}$). Em campos maduros de óleo com "
            "$\\text{BSW} = 80\\%$, para produzir $1\\,000\\text{ Sm}^3/\\text{d}$ de óleo é preciso processar $4\\,000\\text{ Sm}^3/\\text{d}$ "
            "de água ($5\\,000\\text{ Sm}^3/\\text{d}$ de líquido total): quando $q_{\\bar{w}}$ atinge $q_{\\bar{w},\\max}$, o operador é "
            "forçado a fechar poços de alto BSW ou estrangular *chokes*, encerrando o *plateau* de óleo mesmo com pressão abundante no reservatório!\n\n"
            "Adicionalmente, reduzir $p_{sep}$ para tentar estender o *plateau* hidráulico exige extrema cautela (**Guo et al., 2017, Cap. 10–11**): "
            "uma pressão menor no separador reduz $\\rho_g$, aumentando a velocidade superficial do gás dentro do vaso (risco de arraste de "
            "gotículas de óleo — *liquid carryover*) e reduzindo a pressão de sucção do compressor de 1º estágio, o que eleva a razão de "
            "compressão $r_p = p_{desc}/p_{suc}$ e a potência requerida!"
        ),
        (
            "Perdas de energia ao longo",
            "callout-tip",
            "Observação",
            "Balanço de pressões entre reservatório e separador (ponte para as Aulas 03 e 04)",
            "A diferença total de pressão motriz $p_R(t) - p_{sep}$ precisa vencer, em série: (1) o meio poroso e a completação "
            "($\\Delta p_{draw}$ — IPR), (2) a elevação hidrostática e o atrito no *tubing* ($\\Delta p_{tubo}$ — TPR), (3) a perda "
            "controlada na válvula *choke* ($\\Delta p_{choke}$) e (4) a linha de fluxo/*riser* até o separador ($\\Delta p_{pipeline}$ — FPR). "
            "Durante o *plateau*, conforme $p_R(t)$ cai, abre-se o *choke* reduzindo $\\Delta p_{choke}$ para manter $q = q_{pl}$ constante. "
            "O fim hidráulico do *plateau* ocorre exatamente quando $\\Delta p_{choke} \\to 0$ (*choke* 100% aberto), tema formalizado "
            "quantitativamente nas [Aulas 03](../03-prod-profile-calcs/index.html) e [04](../04-nodal-analysis/index.html)."
        ),
    ],
    synthesis=r"""
Para diagnosticar em campo por que um ativo perdeu (ou está prestes a perder) o *plateau*, o engenheiro de produção deve distinguir claramente entre **limitação hidráulica de entrega** e **limitação de capacidade das facilidades de superfície** (**Stanko, 2022, Cap. 1 e Cap. 7; Guo et al., 2017, Cap. 10–12**):

| Categoria da Causa | Sintoma Operacional Observado | Variável Crítica Atingida | Medidas Típicas de Mitigação / Extensão de *Plateau* |
|:---|:---|:---|:---|
| **Depleção natural de energia do reservatório** | *Chokes* a 100% de abertura, $p_{wh}$ mínima, capacidade ociosa na planta | $\Delta p_{choke} \to 0$ ($p_R$ insuficiente para vencer TPR + FPR em $q_{pl}$) | Perfuração adicional (*infill drilling*), injeção de água/gás (manutenção de pressão), elevação artificial (BCS/ESP, *gas-lift*) ou compressão de baixa pressão (*boosting*) |
| **Degradação do poço / garantia de escoamento** | Queda acelerada de $p_{wh}$ ou vazão em poços específicos sem queda equivalente de $\bar{p}_R$ | Aumento de *skin* ($S \uparrow$) ou redução de diâmetro efetivo ($d_{ef} \downarrow$) | Acidificação/fraturamento (remoção de dano), *pigging* de remoção de parafina, dissolução/inibição de incrustações (*scale*), descarregamento de líquido (*deliquification*) |
| **Limite de tratamento de água / líquido na superfície** | Poços ainda estrangulados no *choke* ($\Delta p_{choke} > 0$), mas vasos e hidrociclones no limite | $q_{\bar{w}} = q_{\bar{w},\max}$ ou $q_L = q_{L,\max}$ (alto BSW, emulsões estáveis) | Isolamento mecânico de zonas de água (*water shut-off* / válvulas inteligentes ICV), injeção de desemulsificante, *debottlenecking* do trem de tratamento/reinjeção de água |
| **Limite de manuseio / compressão de gás** | Restrição de produção de óleo imposta por teto de gás ou limite de queima (*flaring*) | $q_{\bar{g}} = q_{\bar{g},\max}$ ou potência/vazão máxima dos compressores | Fechamento seletivo de poços/zonas de alta RGO (*gas coning*), revamping de impelidores de compressão ou ampliação de reinjeção/exportação |
""",
    review=[
        "Diferencie fisicamente e operacionalmente o Modo A (*plateau*) e o Modo B (declínio), explicando qual equipamento regula a transição entre ambos.",
        "Por que o Valor Presente Líquido (VPL) de um campo apresenta um valor ótimo intermediário para a taxa de *plateau* $q_{pl}$, em vez de crescer indefinidamente com o aumento da taxa inicial?",
        "Escreva a equação geral de declínio de Arps e relacione os casos $b=0$, $0<b<1$ e $b=1$ aos mecanismos físicos do reservatório. Por que ela não deve ser ajustada a dados do período de *plateau*?",
        "Explique o mecanismo físico de formação de cone de água (*water coning*) e descreva seus efeitos simultâneos sobre a coluna de produção (TPR) e sobre o separador de superfície.",
        "Por que a pressão do separador primário ($p_{sep}$) é normalmente mantida constante durante a vida do campo, e quais problemas surgem nos separadores e compressores se $p_{sep}$ for reduzida abruptamente?",
        "Como distinguir, a partir de dados operacionais de abertura de *choke*, $p_{wh}$ e níveis/vazões na planta, se o fim do *plateau* foi causado pelo reservatório/poços ou por gargalo nas facilidades?",
    ],
    extra_refs=[
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (§8.3 — *Field Development Planning and Field Management*, pp. 251–255).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Cap. 1 — *Field Performance*, §1.4–1.7; Cap. 5, §5.2.3 — *Field production profile and economic value*; Apêndice I — VPL analítico).",
    ],
)

# ==============================================================================
# 03 — Perfil de Produção: Cálculos
# ==============================================================================
D["03-prod-profile-calcs"] = dict(
    abstract=(
        "Estas notas desenvolvem a formulação matemática e algorítmica para previsão quantitativa do perfil de produção "
        "acoplando modelos de reservatório de ordem reduzida (balanço de materiais — MBAL), relações de influxo (IPR para "
        "óleo subsaturado, saturado/composto e gás seco em regimes transiente, estacionário e pseudopermanente), "
        "desempenho hidráulico da coluna (TPR monofásica, emulsões óleo-água e escoamento multifásico com *slip* e *holdup*) "
        "e linhas de fluxo (FPR). Deduz-se a curva de potencial de produção $q_{fpp}(G_p)$ e sua solução analítica para "
        "duração do *plateau* e declínio exponencial pós-*plateau*, ilustrada por exercício computacional passo a passo "
        "(Stanko, 2022, Cap. 1, Cap. 2, Apêndices A e D; Jansen, 2020, Cap. 3, 4 e 6; Guo, Liu & Tan, 2017, Cap. 3, 4, 7 e 12)."
    ),
    keywords=[
        "modelo integrado", "IAM", "MBAL", "IPR", "TPR", "FPR",
        "escoamento multifásico", "holdup", "potencial de produção", "duração do plateau"
    ],
    sections=[
        (
            "Modelagem integrada do ativo (IAM / IPM) e representação do sistema",
            "Sistema de produção",
            "Prever o desempenho de um campo exige acoplar a dinâmica lenta de depleção de massa/energia do reservatório "
            "(escala de meses a anos) com o equilíbrio termo-hidráulico rápido dos poços, linhas de coleta e facilidades "
            "de superfície (escala de segundos a horas, tratada como sucessão de estados quase-estacionários a cada passo "
            "de tempo; Stanko, 2022, §1.3)."
        ),
        (
            "Relações de desempenho por componente: IPR, TPR e FPR",
            "Energias no sistema",
            "Cada elemento entre a formação e o separador impõe uma relação constitutiva pressão–vazão derivada dos balanços "
            "de massa e quantidade de movimento: a **IPR** no meio poroso, a **TPR** (ou VLP) na coluna vertical/inclinada "
            "do poço e a **FPR** na linha de fluxo horizontal ou com relevo submarino."
        ),
        (
            "Reservatório de gás seco: acoplamento MBAL + IPR e duração do *plateau*",
            "Representação mecânica",
            "Para um reservatório volumétrico de gás seco, o modelo tanque zero-dimensional ($p/Z$ linear com $G_p/G$) "
            "acoplado à equação de *backpressure* da IPR constitui um sistema algébrico-diferencial não linear que permite "
            "calcular rigorosamente a evolução de $p_R(t)$, o potencial do campo $q_{fpp}(t)$ e o instante exato de término "
            "do *plateau*."
        ),
        (
            "Exercício computacional resolvido: campo de gás seco",
            "Exercício computacional",
            "Aplicação numérica passo a passo do esquema explícito de marcha no tempo para verificar a duração do *plateau* "
            "de um campo de gás seco com três poços idênticos sob restrição de pressão mínima de fundo ($p_{wf,\\min}$)."
        ),
        (
            "Curva de potencial de produção $q_{fpp}(Q_p)$ e solução analítica pós-*plateau*",
            "Integração trapezoidal",
            "Expressar o potencial máximo de entrega diretamente em função da produção acumulada ($G_p$ ou $N_p$) revela "
            "invariantes adimensionais poderosos (Stanko, 2022, §1.6–1.8) e permite obter expressões analíticas fechadas "
            "tanto para $t_{plateau}$ quanto para a lei exponencial de declínio pós-*plateau*."
        ),
    ],
    notes=[
        (
            "Conceito do IAM",
            "callout-note",
            "Fundamentação teórica",
            "Hierarquia de modelos e o que o modelo tanque (MBAL 0D) captura vs. negligencia",
            "Na hierarquia da modelagem integrada de produção (IPM/IAM, **Stanko, 2022, §1.1–1.3**), deve-se sempre escolher "
            "o modelo mais simples capaz de responder à decisão de engenharia:\n\n"
            "- **O que o modelo tanque (MBAL 0D) captura**: conservação rigorosa de massa global, compressibilidade efetiva de "
            "rocha e fluidos, expansão de gás/capa de gás e pressão média termodinâmica $\\bar{p}_R(N_p, G_p)$ — excelente para "
            "estudos de viabilidade (DG1/DG2), campos de gás de boa conectividade e calibração rápida;\n"
            "- **O que o MBAL 0D negligencia**: gradientes espaciais de pressão e saturação entre poços, heterogeneidades/barreiras "
            "de falha (compartimentalização), cones locais de água/gás e tempos de trânsito transientes. Quando efeitos espaciais "
            "dominam, substitui-se o MBAL por um simulador 3D acoplado à rede de superfície via tabelas de elevação (*VFP / Lift Tables*, **Jansen, 2020, §4.5**)."
        ),
        (
            "IMPORTANCIA",
            "callout-important",
            "Nota de engenharia",
            "Formulação unificada da IPR: linear, Vogel, composta e gás seco",
            "A forma da curva IPR depende da relação entre as pressões $p_R$, $p_{wf}$ e a pressão de saturação $p_b$ (**Stanko, 2022, §2.1; "
            "Jansen, 2020, Cap. 6; Guo et al., 2017, §3.5**):\n\n"
            "1. **Óleo subsaturado ($p_R > p_{wf} \\ge p_b$)**: escoamento monofásico com índice de produtividade constante, $q_o = J(p_R - p_{wf})$;\n"
            "2. **Óleo saturado ($p_R \\le p_b$)**: a liberação de gás livre no poro reduz a permeabilidade relativa ao óleo $k_{ro}(S_o)$ e "
            "curva a IPR segundo **Vogel (1968)**: $\\dfrac{q_o}{q_{o,\\max}} = 1 - 0{,}2\\left(\\dfrac{p_{wf}}{p_R}\\right) - 0{,}8\\left(\\dfrac{p_{wf}}{p_R}\\right)^2$, "
            "ou segundo **Fetkovich (1973)**: $q_o = C_o(p_R^2 - p_{wf}^2)^n$;\n"
            "3. **IPR composta (*Composite IPR*, quando $p_R > p_b$, mas $p_{wf} < p_b$)**: linear acima de $p_b$ ($q_b = J(p_R - p_b)$) e "
            "parabólica abaixo de $p_b$; exigindo continuidade de vazão e de derivada ($-dq_o/dp_{wf} = J$ em $p_{wf}=p_b$), obtém-se:\n"
            "   $$q_o(p_{wf}) = J(p_R - p_b) + \\frac{J\\,p_b}{1{,}8}\\left[1 - 0{,}2\\left(\\frac{p_{wf}}{p_b}\\right) - 0{,}8\\left(\\frac{p_{wf}}{p_b}\\right)^2\\right] \\quad (p_{wf} < p_b)$$\n"
            "   cujo potencial máximo em $p_{wf}=0$ vale $q_{o,\\max} = J\\!\\left(p_R - p_b + \\dfrac{p_b}{1{,}8}\\right)$;\n"
            "4. **Gás seco**: formulação teórica via pseudopressão real de Al-Hussainy $m(p) = 2\\int_{p_0}^p \\frac{p}{\\mu_g Z}\\,dp$ "
            "(exata para qualquer faixa de pressão) ou aproximação empírica de *backpressure* de Rawlins–Schellhardt $q_{\\bar{g}} = C_R(p_R^2 - p_{wf}^2)^n$ "
            "(derivada da hipótese $\\mu_g Z \\approx \\text{const.}$ em pressões baixas a moderadas, $p \\lesssim 140\\text{--}200\\text{ bar}$)."
        ),
        (
            "IPR e teste do poços",
            "callout-warning",
            "Observação",
            "Tempo até o regime pseudopermanente ($t_{pss}$) e decomposição do fator de *skin*",
            "Para que os pontos medidos em um teste de produção estabilizado representem a IPR de longo prazo ($J_{pss}$), o pulso de "
            "pressão precisa ter alcançado todas as fronteiras da área de drenagem $A = \\pi r_e^2$ (**Stanko, 2022, Tabela 2-1; Jansen, 2020, §6.3 e §6.6**). "
            "Para poço centrado em drenagem circular, o tempo até o regime pseudopermanente é:\n\n"
            "$$t_{pss} \\approx \\frac{\\phi\\,\\mu\\,c_t\\,r_e^2}{4\\,k}\\quad (\\text{unidades SI coerentes})$$\n\n"
            "Em reservatórios de alta permeabilidade ($k \\sim 500\\text{ mD}$), $t_{pss}$ é de poucas horas; porém, em formações fechadas "
            "(*tight gas*, $k < 0{,}1\\text{ mD}$), $t_{pss}$ pode superar **meses ou anos** — nesses casos usam-se testes isócronos ou "
            "isócronos modificados ([Lista de Revisão B, Q9](../../assignments/revisao-b.html)). Ademais, o *skin* total medido engloba "
            "$S_{total} = S_d + S_p + S_\\theta + D\\,q$, somando dano mecânico à formação ($S_d$, removível por acidificação), convergência "
            "nos canhoneados/penetração parcial ($S_p$), desvio do poço ($S_\\theta$, frequentemente negativo em poços inclinados!) e "
            "turbulência inercial não-Darcy ($D\\,q$)."
        ),
        (
            "Tubing Performance Relationship - óleo+água",
            "callout-warning",
            "Atenção / Armadilha",
            "Inversão de fases e pico de viscosidade em emulsões água-óleo",
            "Ao escoarem juntos por bombas, *chokes* e tubulações sob alto cisalhamento, óleo e água formam **emulsões** cuja viscosidade "
            "efetiva $\\mu_{em}$ **não** é a média ponderada entre $\\mu_o$ e $\\mu_w$ (**Stanko, 2022, §7.7**)! Enquanto a água é a fase "
            "dispersa em óleo contínuo (emulsão W/O), gotículas deformáveis interagem hidrodinamicamente elevando $\\mu_{em}$ (modelos de "
            "Brinkman, Richardson e Woelflin) até atingir um **pico severo — 3 a 10 vezes a viscosidade do óleo puro!** — próximo ao "
            "**ponto de inversão de fase** ($f_w \\approx 40\\%\\text{ a }65\\%$). Acima da inversão, a água torna-se a fase contínua (emulsão O/W) "
            "e a viscosidade despenca abruptamente. Emulsões concentradas exibem ainda reologia não newtoniana pseudoplástica "
            "($\\tau = K'\\dot{\\gamma}^n$, exigindo fator de atrito de Dodge–Metzner, como aplicado no Problema 7 da [Lista 01](../../assignments/lista-01.html))."
        ),
        (
            "Tubing Performance Relationship* - gás seco",
            "callout-note",
            "Fundamentação teórica",
            "Interpretação física do parâmetro hidrostático $S$ e carregamento de líquido (Turner)",
            "Na equação analítica da TPR de gás seco deduzida por integração com $T_{av}$ e $Z_{av}$ médios (**Stanko, 2022, Apêndice A; "
            "Jansen, 2020, §3.4**), o termo $e^S$ (com $S = \\dfrac{2 M_w g L \\cos\\alpha}{Z_{av} R T_{av}}$) quantifica o peso da coluna "
            "estática de gás compressível: em vazão nula ($q_{sc}=0$), a pressão estática de fundo vale $p_{ws} = p_{wh} e^{S/2}$ (fórmula "
            "barométrica). Para poços profundos ou gases densos, dividir o poço em múltiplos segmentos (ou usar integração de Cullender–Smith "
            "com $\\ge 50\\text{--}100$ passos, como na [Lista de Revisão B](../../assignments/revisao-b.html)) elimina o erro da hipótese de $Z_{av}$ único.\n\n"
            "**Alerta de operação em poços de gás (*Liquid Loading*)**: todo poço de gás úmido ou com água de condensação precisa manter "
            "velocidade ascendente superior à **velocidade crítica de arraste de gotas de Turner et al. (1969)** (**Guo et al., 2017, §12.5, Eq. 12.23**; "
            "**Stanko, 2022, Cap. 9**):\n"
            "$$v_{g,\\text{crit}} = k_T \\left[\\frac{\\sigma\\,(\\rho_L - \\rho_g)}{\\rho_g^2}\\right]^{1/4}$$\n"
            "(com $k_T \\approx 5{,}46$ em unidades SI coerentes para água, ou $1{,}593$ com ajuste de 20% em unidades de campo). Abaixo de "
            "$v_{g,\\text{crit}}$ (avaliada tipicamente na cabeça ou no fundo conforme a pressão), o líquido acumula-se no fundo do poço, "
            "elevando drasticamente a contrapressão hidrostática e podendo extinguir o fluxo surgente."
        ),
        (
            "Curvas gradiente - multifásico (solução)",
            "callout-important",
            "Nota de engenharia",
            "Escorregamento (*slip*), *holdup* de líquido ($H_L$), formato em 'J' da TPR e validade de correlações",
            "No escoamento ascendente gás–líquido, a fase gasosa menos densa sobe mais rápido que o líquido ($v_g > v_L$, fenômeno de "
            "**escorregamento** ou *slip*, $S_{slip} = v_g/v_L > 1$). Consequentemente, a fração transversal do tubo efetivamente ocupada "
            "por líquido — o ***liquid holdup*** $H_L$ — é **maior** que a fração volumétrica de alimentação sem escorregamento "
            "$\\lambda_L = q_L / (q_L + q_g)$ (**Jansen, 2020, §4.2–4.4; Stanko, 2022, Apêndice D**). Isso explica o clássico **formato em 'J'** "
            "da curva TPR ($p_{wf}$ versus $q$ para $p_{wh}$ fixa):\n\n"
            "- **Ramo esquerdo (baixas vazões — dominado pela gravidade)**: diminuir $q$ reduz $v_g$, agrava o escorregamento, eleva $H_L$ "
            "e torna a mistura mais pesada ($\\rho_m = H_L\\rho_L + (1-H_L)\\rho_g \\uparrow$), fazendo $p_{wf}$ **subir** quando $q$ cai;\n"
            "- **Ramo direito (altas vazões — dominado pelo atrito)**: o arraste turbulento reduz o *slip* ($H_L \\to \\lambda_L$), e a perda "
            "por fricção ($\\propto v_m^2 / d$) passa a dominar, fazendo $p_{wf}$ crescer com $q$.\n\n"
            "**Domínio de validade das correlações multifásicas** (**Guo et al., 2017, §4.4; Jansen, 2020, Apêndice E**):\n\n"
            "- *Hagedorn & Brown (1965)*: poços verticais ($1\"\\text{ a }4\"$), óleos de baixa a média/alta viscosidade; não usa mapa de regimes original (requer correção de Griffith em regime de bolhas e checagem de $H_L \\ge \\lambda_L$);\n"
            "- *Duns & Ros (1963)*: excelente para poços verticais com alta RGL e transição para fluxo anular/névoa (*mist flow*);\n"
            "- *Beggs & Brill (1973)*: desenvolvida em tubos acrílicos de $1\"$ e $1{,}5\"$ em **todas as inclinações** ($-90^\\circ\\text{ a }+90^\\circ$); indispensável para *flowlines* com relevo e poços direcionais/horizontais, mas tende a superestimar perdas em poços verticais profundos;\n"
            "- *Modelos mecanicistas / Drift-Flux (Ansari, 1994; Shi et al., 2005)*: baseados em balanços físicos por regime de fluxo (bolhas, golfadas/*slug*, agitante/*churn*, anular), mais confiáveis fora da faixa empírica."
        ),
        (
            "Sistema reservatório-poço fortemente acoplado",
            "callout-tip",
            "Observação",
            "Esquema explícito versus implícito na marcha temporal do perfil de produção",
            "No esquema **explícito** usado no exercício de classe (**Stanko, 2022, §1.3, Fig. 1-4**), calcula-se a vazão $q^i$ no início do "
            "intervalo usando $p_R^i$ e mantém-se $q^i$ constante durante $\\Delta t = t^{i+1} - t^i$ para atualizar $G_p^{i+1} = G_p^i + q^i\\,\\Delta t\\,\\text{uptime}$. "
            "Como $p_R$ na verdade declina continuamente dentro de $\\Delta t$, o método de Euler explícito superestima ligeiramente $G_p$ "
            "se $\\Delta t$ for grande (podendo até gerar oscilações numéricas na transição fim-de-*plateau* $\\to$ declínio). Adotar "
            "$\\Delta t \\le 0{,}25\\text{--}0{,}5\\text{ ano}$ (ou um passo preditor-corretor trapezoidal) garante excelente precisão com "
            "custo computacional desprezível."
        ),
        (
            "Determinando a duração do plateau (Reservatório de gás seco)",
            "callout-note",
            "Nota de engenharia",
            "Balanço de materiais de gás seco e condição exata do fim de *plateau*",
            "Para um reservatório volumétrico de gás seco (sem influxo de aquífero e com compressibilidade de poros desprezível frente à do gás), "
            "$\\dfrac{p_R}{Z_R} = \\dfrac{p_i}{Z_i}\\left(1 - \\dfrac{G_p}{G}\\right)$. O *plateau* $q_{plateau}$ sustenta-se enquanto "
            "$q_{fpp}(p_R) \\ge q_{plateau}$. Na pressão crítica de abandono do *plateau* $p_R^\\star$, a igualdade $N_w C_R\\left[(p_R^\\star)^2 - p_{wf,\\min}^2\\right]^n = q_{plateau}$ "
            "fornece diretamente:\n\n"
            "$$p_R^\\star = \\sqrt{p_{wf,\\min}^2 + \\left(\\frac{q_{plateau}}{N_w\\,C_R}\\right)^{1/n}} \\quad \\Longrightarrow \\quad "
            "G_p^\\star = G\\left(1 - \\frac{p_R^\\star / Z_R(p_R^\\star)}{p_i / Z_i}\\right)$$\n\n"
            "E a duração exata do *plateau* (sem erro de discretização temporal!) é $t_{plateau} = \\dfrac{G_p^\\star}{q_{plateau}\\cdot\\text{uptime}}$ (em anos). "
            "Compare sempre essa solução algébrica direta com a marcha temporal do seu código no [Projeto Computacional 1](../../assignments/projeto-01.html)!"
        ),
        (
            "Potencial de produção: pós-plateau",
            "callout-tip",
            "Fundamentação teórica",
            "Potencial adimensional $q_{pp}/q_{pp,0} \\times R_f$ e quando a linearidade falha",
            "**Stanko (2022, §1.6–1.8, Figs. 1-14 a 1-17)** demonstra uma propriedade notável: para poços independentes (*standalone*, sem "
            "tronco comum de superfície), a curva adimensional de potencial $\\tilde{q}_{pp} = q_{fpp}/q_{fpp,0}$ em função do fator de "
            "recuperação $R_f = G_p/G$ **colapsa em uma única curva mestre** independentemente do número de poços $N_w$ ou do volume $G$! "
            "Contudo, a relação deixa de ser linear ($q_{fpp} = q_{fpp,0} - m G_p$) quando:\n\n"
            "- Os poços compartilham uma *flowline*/gasoduto tronco comum (adicionar poços eleva o atrito na linha compartilhada, de modo que $q_{fpp}(2N_w) < 2\\,q_{fpp}(N_w)$, como ocorrerá no [Projeto Computacional 1](../../assignments/projeto-01.html)!);\n"
            "- Há cruzamento da pressão de bolha em reservatórios de óleo ($k_{ro}$ cai abruptamente) ou entrada de compressor/*gas-lift* (que produz um salto vertical $\\Delta q_{fpp}$ na curva de potencial, estendendo o *plateau*)."
        ),
    ],
    synthesis=r"""
A tabela abaixo organiza as formulações de acoplamento reservatório–poço–linha utilizadas nos cálculos de previsão de perfil desta aula e da [Aula 04](../04-nodal-analysis/index.html) (**Stanko, 2022, Cap. 1–2 e Apêndice A; Jansen, 2020, Cap. 3 e 6**):

| Subsistema | Modelo / Regime Físico | Equação Governante Usual | Hipóteses e Limites de Validade |
|:---|:---|:---|:---|
| **Reservatório (MBAL)** | Tanque 0D — Gás seco volumétrico | $\dfrac{p_R}{Z_R} = \dfrac{p_i}{Z_i}\left(1 - \dfrac{G_p}{G}\right)$ | Sem influxo de água ($W_e=0$), $c_f \ll c_g$, equilíbrio espacial rápido de pressão |
| **Reservatório (MBAL)** | Tanque 0D — Óleo subsaturado ($p_R > p_b$) | $p_R = p_i - \dfrac{B_o}{B_{oi}\,c_{eo}}\dfrac{N_p}{N}$ | Compressibilidade efetiva $c_{eo}$ constante, sem capa de gás ou aquífero ativo |
| **Influxo (IPR)** | Óleo monofásico (PSS / SS) | $q_{\bar{o}} = J\,(p_R - p_{wf})$ | $p_{wf} \ge p_b$, Darcy laminar, $\mu_o B_o$ avaliado na pressão média |
| **Influxo (IPR)** | Óleo saturado / Composto (Vogel) | $q_{\bar{o}} = q_b + \dfrac{J p_b}{1{,}8}\left[1 - 0{,}2\dfrac{p_{wf}}{p_b} - 0{,}8\left(\dfrac{p_{wf}}{p_b}\right)^2\right]$ | Gás em solução ($p_{wf} < p_b$), sem efeitos não-Darcy severos; atualizar $J$ com a depleção |
| **Influxo (IPR)** | Gás seco (*Backpressure*) | $q_{\bar{g}} = C_R\,(p_R^2 - p_{wf}^2)^n$ | Regime PSS, $0{,}5 \le n \le 1{,}0$, $\mu_g Z$ aproximadamente constante (para alta pressão, preferir $m(p)$) |
| **Coluna (TPR)** | Gás seco monofásico inclinado | $q_{\bar{g}} = C_T\left(\dfrac{p_{wf}^2}{e^S} - p_{wh}^2\right)^{0{,}5}$ | Sem condensação/água livre ($v_g > v_{g,\text{Turner}}$), $Z_{av}, T_{av}, f_M$ médios no trecho |
| **Linha de Fluxo (FPR)** | Gás seco horizontal ($S \to 0$) | $q_{\bar{g}} = C_{FL}\left(p_{dc}^2 - p_{sep}^2\right)^{0{,}5}$ | Duto horizontal sem acúmulo de líquido nas baixadas, escoamento turbulento rugoso |
""",
    review=[
        "Explique como o balanço de materiais (MBAL) e a relação de influxo (IPR) se acoplam a cada passo de tempo para gerar o perfil de produção, e qual o efeito da escolha de $\\Delta t$ no esquema explícito.",
        "Deduza ou explique a equação da IPR composta (linear + Vogel) para um poço em reservatório subsaturado ($p_R > p_b$) operando com pressão de fundo abaixo do ponto de bolha ($p_{wf} < p_b$).",
        "Por que a viscosidade efetiva de uma mistura óleo–água apresenta um pico acentuado próximo à inversão de fases, e como isso afeta a curva TPR do poço?",
        "Explique fisicamente a origem do formato em 'J' da curva TPR multifásica, diferenciando o papel do *liquid holdup* ($H_L$) em baixas vazões e do atrito em altas vazões.",
        "O que é o carregamento de líquido (*liquid loading*) em poços de gás e como o critério de velocidade crítica de Turner permite diagnosticá-lo?",
        "Mostre analiticamente que, se o potencial de produção de um campo decresce linearmente com a produção acumulada ($q_{fpp} = q_{fpp,0} - m G_p$), então o declínio pós-*plateau* é estritamente exponencial.",
        "Em que situações reais a curva adimensional de potencial de produção deixa de ser independente do número de poços $N_w$?",
    ],
    extra_refs=[
        "Guo, B.; Liu, X.; Tan, X. *Petroleum Production Engineering*. 2nd ed., Elsevier, 2017 (Cap. 3 — *Reservoir Deliverability*; Cap. 4 — *Wellbore Flow Performance*; Cap. 7 — *Forecast of Well Production*; §12.5 — *Liquid Loading of Gas Wells*).",
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (Cap. 3 — Escoamento monofásico; Cap. 4 — Escoamento multifásico, *slip*, *holdup* e curvas de *intake*; Cap. 6 — Fundamentos de IPR).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Cap. 1 — *Field Performance*, potencial de produção adimensional, pp. 17–37; Cap. 2, §2.1 — IPR; Cap. 9 — *Gas well liquid loading*; Apêndice A — Equação de vazão no *tubing* de gás).",
    ],
)

# ==============================================================================
# 04 — Análise Nodal do Sistema de Produção
# ==============================================================================
D["04-nodal-analysis"] = dict(
    abstract=(
        "Estas notas desenvolvem a análise nodal completa do sistema de produção de óleo e gás (introduzida por Gilbert, "
        "1954, e sistematizada por Brown, Golan & Whitson, Jansen e Stanko): decomposição entre pressão disponível "
        "(*inflow/upstream*) e pressão requerida (*outflow/downstream*) em qualquer nó de solução, critério dinâmico de "
        "estabilidade do ponto de operação, modelagem física e empírica de válvulas *choke* (escoamento crítico/sônico vs. "
        "subcrítico, efeito Joule–Thomson, hidratos e erosão), fechamento de graus de liberdade do sistema completo, "
        "estratégias de extensão de *plateau* com análise de migração de gargalo e resolução do equilíbrio hidráulico em "
        "redes de produção com múltiplos poços acoplados (Jansen, 2020, Cap. 1, 5 e 8; Stanko, 2022, Cap. 2, 3 e Apêndice B; "
        "Guo, Liu & Tan, 2017, Cap. 5 e 6)."
    ),
    keywords=[
        "análise nodal", "ponto de operação", "estabilidade hidráulica",
        "válvula choke", "escoamento crítico", "Gilbert", "migração de gargalo", "redes de produção"
    ],
    sections=[
        (
            "Princípios da análise nodal: energia disponível e requerida",
            "Análise nodal",
            "A análise nodal divide o sistema integrado de produção em um **nó de solução** arbitrário, separando os "
            "elementos a montante (que determinam a pressão disponível a partir de $p_R$) dos elementos a jusante (que "
            "determinam a pressão requerida a partir de $p_{sep}$). Por continuidade física de massa e pressão no nó, o "
            "ponto real de operação corresponde à interseção estável entre as duas curvas (Jansen, 2020, §1.6)."
        ),
        (
            "Evolução temporal da análise nodal e controle do *plateau*",
            "Análise nodal ao longo do tempo",
            "Com o avanço da produção acumulada, o abatimento de $p_R$ (e eventuais mudanças em BSW, RGO e *skin*) desloca "
            "a curva de energia disponível para baixo, exigindo reajuste progressivo de elementos controláveis (*choke*, "
            "frequência de BCS/ESP, vazão de *gas-lift* ou pressão de sucção de compressores) para sustentar o *plateau*."
        ),
        (
            "Válvulas *choke*: física, regimes crítico/subcrítico, mapas e integridade",
            "Template, manifold",
            "O *choke* é o principal atuador de controle de superfície ou submarino do sistema de produção: ele regula a "
            "vazão do poço durante o *plateau*, protege a formação contra *drawdown* excessivo (areia e cones) e, quando "
            "operado em regime crítico (sônico), isola hidraulicamente o poço de flutuações de pressão na malha coletora "
            "(Jansen, 2020, Cap. 5; Guo et al., 2017, Cap. 5; Stanko, 2022, §2.3.2 e Apêndice B)."
        ),
        (
            "Fechamento matemático e exercício computacional do sistema completo",
            "Análise nodal em todo",
            "O acoplamento simultâneo de MBAL + IPR + TPR + *Choke* + FPR fecha os graus de liberdade do campo a cada "
            "passo de tempo, permitindo responder se um número fixo de poços consegue sustentar o *plateau* contratual."
        ),
        (
            "Extensão de *plateau*, migração de gargalos e redes de produção",
            "Como prolongar",
            "Em campos reais, múltiplos poços convergem para *manifolds* e troncos comuns, formando redes hidráulicas "
            "fortemente acopladas onde intervenções em um poço ou equipamento alteram a contrapressão e a alocação ótima "
            "de todos os demais (Stanko, 2022, §2.4 e Cap. 3)."
        ),
    ],
    notes=[
        (
            "Energia disponível",
            "callout-important",
            "Fundamentação teórica",
            "Critério rigoroso de estabilidade dinâmica do ponto de operação nodal",
            "Quando o nó de solução é posicionado no fundo do poço ($p_{wf}$), a curva de entrada é a IPR, $p_{disp}(q) = f_{IPR}(q)$ "
            "(estritamente decrescente: $dp_{disp}/dq < 0$), e a curva de saída é a TPR, $p_{req}(q) = f_{TPR}(q)$ (em formato de 'J' "
            "no escoamento multifásico). Conforme demonstrado em **Jansen (2020, §8.2, pp. 239–243)**, se houver **duas interseções** "
            "($q_A < q_B$), apenas aquela que satisfaz:\n\n"
            "$$\\frac{dp_{req}}{dq} > \\frac{dp_{disp}}{dq}$$\n\n"
            "é **dinamicamente estável** (a interseção direita $q_B$, onde a curva requerida corta a disponível de baixo para cima). "
            "Verificação física por perturbação: no ponto esquerdo $q_A$ (ramo gravitacional fortemente negativo da TPR), uma pequena "
            "queda acidental de vazão ($\\delta q < 0$) faz a pressão requerida pela coluna crescer *mais* do que a pressão entregue "
            "pelo reservatório ($p_{req} > p_{disp}$), desacelerando ainda mais o fluido até o poço amortecer (*die-out* / oscilações "
            "de *heading*); uma perturbação positiva ($\\delta q > 0$) acelera o fluxo até ele estabilizar em $q_B$. Se a depleção "
            "fizer a IPR tangenciar o mínimo da TPR e perder a interseção, o poço para de fluir abruptamente em uma vazão mínima não nula!"
        ),
        (
            "Análise nodal ao longo do tempo: Plateau",
            "callout-tip",
            "Nota de engenharia",
            "Escolha estratégica do nó de solução e nó funcional de projeto",
            "Embora o ponto de operação estacionário $(q^*, p^*)$ do sistema fechado independa do nó escolhido, **Jansen (2020, §1.6.2)** "
            "e **Stanko (2022, §2.3.1, Fig. 2-20)** destacam duas regras práticas fundamentais:\n\n"
            "1. **Isole o componente em estudo no próprio nó**: posicione o nó no *fundo do poço* ($p_{wf}$) para dimensionar canhoneio, "
            "estimulação (*skin*) ou diâmetro de *tubing*; na *cabeça do poço* ($p_{wh}$) para avaliar *choke* e contrapressão de *flowline*; "
            "ou remova o equipamento ajustável (*choke*, BCS/ESP ou compressor) definindo um **nó funcional diferencial** — a diferença "
            "vertical $\\Delta p(q) = p_{disp}(q) - p_{req}(q)$ fornece diretamente o $\\Delta p_{choke}$ a dissipar (se $>0$) ou o "
            "$\\Delta p_{boost}$ que uma bomba/compressor precisa adicionar (se $<0$) para atingir $q_{target}$!\n"
            "2. **Restrição unidirecional em *choke* crítico**: quando há um *choke* operando em regime sônico, a pressão a jusante "
            "**não determina** a pressão a montante! Portanto, não é possível marchar o cálculo de jusante para montante através de um "
            "*choke* crítico (**Jansen, 2020, §1.6.2 e Cap. 5**)."
        ),
        (
            "Choke: modelo matemático",
            "callout-important",
            "Fundamentação teórica",
            "Razão crítica $y_c$, *vena contracta* e tabela das correlações multifásicas de *choke*",
            "Na passagem pela garganta do *choke*, a inércia das linhas de corrente contrai o jato até uma seção mínima denominada "
            "***vena contracta*** ($A_{vc} < A_2$), corrigida pelo coeficiente de descarga $C_d \\approx 0{,}82\\text{--}0{,}865$ "
            "(**Stanko, 2022, Apêndice B; Jansen, 2020, §5.2–5.4**).\n\n"
            "- **Gás monofásico (transição subcrítico $\\to$ crítico)**: maximizando $y^{2/k} - y^{(k+1)/k}$ em relação a $y = p_2/p_1$, "
            "obtém-se a **razão de pressão crítica isentrópica** na qual a velocidade na garganta atinge a velocidade do som (Mach 1):\n"
            "  $$y_c = \\left(\\frac{p_2}{p_1}\\right)_{\\text{crit}} = \\left(\\frac{2}{k + 1}\\right)^{\\frac{k}{k - 1}}$$\n"
            "  Para gás natural típico ($k = c_p/c_v \\approx 1{,}28\\text{--}1{,}31$), resulta $y_c \\approx 0{,}544\\text{--}0{,}549$. "
            "Para qualquer $y \\le y_c$ (regime crítico/sônico), a vazão torna-se **independente de $p_2$** e deve ser calculada "
            "substituindo $y = y_c$ (e **não** o $y$ real!) na equação de gás da seção!\n"
            "- **Escoamento multifásico crítico (família de Gilbert)**: a velocidade do som em misturas gás–líquido cai drasticamente "
            "(podendo ser de apenas $20\\text{--}60\\text{ m/s}$, muito menor que no gás puro ou no líquido puro!). Na forma clássica em "
            "unidades de campo (**Guo, Liu & Tan, 2017, §5.5.1, Eq. 5.12 e Tabela 5.3; Jansen, 2020, §5.5**), "
            "$p_1 = \\dfrac{C\\,q_L\\,R^m}{S^n}$, com $p_1$ em psia (ou psig), $q_L$ em STB/d, $R = \\text{RGL}$ em scf/STB e "
            "$S$ em **64-avos de polegada** ($1/64\\text{ in}$):\n\n"
            "| Autor da Correlação | $C$ | $m$ | $n$ | Base Experimental / Observações de Validade |\n"
            "|:---|:---:|:---:|:---:|:---|\n"
            "| **Gilbert (1954)** | $10{,}0$ | $0{,}546$ | $1{,}89$ | 268 testes no campo Ten Section (Califórnia), óleos $25\\text{--}40\\ ^\\circ\\text{API}$, *beans* $6/64\\text{--}18/64\\text{ in}$; válida para $p_2/p_1 \\lesssim 0{,}58$ |\n"
            "| **Baxendell (1957)** | $9{,}56$ | $0{,}546$ | $1{,}93$ | Calibração revisada dos dados de Gilbert para poços da Venezuela (Maracaibo) |\n"
            "| **Ros (1960)** | $17{,}4$ | $0{,}500$ | $2{,}00$ | Derivada de análise teórica + testes de campo; base das cartas de Poettmann & Beck (1963) |\n"
            "| **Achong (1961)** | $3{,}82$ | $0{,}650$ | $1{,}88$ | Ajustada para óleos médios/pesados do Lago Maracaibo |\n\n"
            "Quando o *choke* precisa operar tanto em regime crítico quanto subcrítico (como no final do *plateau* quando $\\Delta p_{choke} \\to 0$), "
            "as correlações puramente críticas de Gilbert/Ros perdem validade ($p_2/p_1 > 0{,}6$) e devem ser substituídas por modelos "
            "mecanicistas contínuos como **Perkins (1993)** ou **Sachdeva et al. (1986)** (**Jansen, 2020, §5.6**)."
        ),
        (
            "Danos ao choke",
            "callout-warning",
            "Nota de engenharia",
            "Erosão (API RP 14E), efeito Joule–Thomson e bloqueio do *choke* por hidratos",
            "Dois fenômenos físicos críticos ameaçam a integridade e a continuidade operacional no *choke* (**Stanko, 2022, §2.3.2 e Cap. 7; "
            "Guo et al., 2017, §10.2.3 e Cap. 20**):\n\n"
            "1. **Erosão mecânica**: o jato de alta velocidade carregando grãos de areia ou gotículas impacta o *trim* de carboneto de "
            "tungstênio, alargando o diâmetro efetivo $d_2$. Em tubulações a jusante, a norma **API RP 14E** estima a velocidade limite "
            "erosional por $v_e = \\dfrac{c}{\\sqrt{\\rho_m}}$ (com $c \\approx 100\\text{--}150$ em unidades de campo [$\\text{lbm/ft}^3$, "
            "$\\text{ft/s}$] ou $c_{SI} \\approx 122\\text{--}183$ em SI [$\\text{kg/m}^3$, $\\text{m/s}$] para serviço contínuo sem areia, "
            "reduzindo-se drasticamente na presença de sólidos). Se para uma mesma abertura de *choke* e mesmo $p_{wh}$ a vazão medida "
            "começa a subir acima da curva nominal, suspeite imediatamente de **erosão do *bean*/*needle***!\n"
            "2. **Resfriamento Joule–Thomson e formação de hidratos**: a expansão adiabática (isentálpica, $h_1 \\approx h_2$) através de "
            "grandes $\\Delta p_{choke}$ resfria fortemente o gás natural ($\\mu_{JT} = (\\partial T/\\partial p)_h \\approx 0{,}4\\text{--}0{,}6\\ ^\\circ\\text{C/bar}$: "
            "uma queda de $80\\text{ bar}$ no *choke* pode derrubar a temperatura em $35\\text{--}45\\ ^\\circ\\text{C}$!). Na presença de "
            "água livre, o fluido entra facilmente na região termodinâmica de **hidratos cristalinos** (que a $100\\text{--}200\\text{ bar}$ "
            "se formam a $+15\\text{ a }+22\\ ^\\circ\\text{C}$, muito acima de $0\\ ^\\circ\\text{C}$!), congelando e bloqueando o *choke*. "
            "Mitigação: aquecedor indireto (*line heater*) a montante do *choke* em terra (**Guo et al., 2017, p. 267**) ou injeção "
            "contínua de MEG/metanol a montante da ANM no mar."
        ),
        (
            "Análise nodal - Exercício computacional (classe)",
            "callout-note",
            "Observação",
            "Diagnóstico do exercício de classe e conexão com o Projeto Computacional 1",
            "Repare na estrutura física deste exercício de classe (inspirado em **Stanko, 2022, p. 32**): diferente da [Aula 03](../03-prod-profile-calcs/index.html) "
            "(onde fixávamos arbitrariamente $p_{wf,\\min} = 120\\text{ bara}$ ignorando a coluna e a linha), agora a condição limite real é "
            "ditada pelo **separador de superfície ($p_{sep} = 50\\text{ bara}$)** somado às perdas quadráticas na linha ($C_{FL}$) e na coluna "
            "($C_T, e^S$). O *plateau* de $20\\times 10^6\\text{ Sm}^3/\\text{d}$ encerra-se exatamente no ano em que a pressão disponível "
            "na cabeça ($p_{wh}$) iguala a pressão requerida a jusante do *choke* ($p_{dc}$), ou seja, $\\Delta p_{choke} = p_{wh} - p_{dc} = 0$. "
            "Esta mesma lógica algorítmica — estendida para poços agrupados em *templates* e declínio até a taxa econômica mínima — é a "
            "base direta do [Projeto Computacional 1](../../assignments/projeto-01.html) e da [Lista de Revisão B](../../assignments/revisao-b.html)."
        ),
        (
            "Como prolongar",
            "callout-important",
            "Nota de engenharia",
            "Elevação artificial, *boosting* e migração de gargalo na análise nodal",
            "Cada intervenção para estender o *plateau* atua sobre um termo distinto do balanço nodal (**Jansen, 2020, §8.4; Stanko, 2022, §2.3.3–2.3.5**):\n\n"
            "- **Estimulação ácida / fraturamento ($S \\downarrow \\Rightarrow C_R \\uparrow$)**: achata a queda na IPR; é altamente eficaz "
            "quando $\\Delta p_{draw}$ domina a queda total, mas produz ganho pífio se a perda dominante estiver em um *tubing* estreito;\n"
            "- ***Gas-lift* contínuo**: injeta gás comprimido pelo anular na coluna para reduzir $\\rho_m$ e a perda gravitacional; contudo, "
            "acima de uma **vazão ótima de injeção de *gas-lift***, o aumento do atrito supera a redução hidrostática e a produção volta a cair!;\n"
            "- **Bombeio (BCS/ESP, bombeio multifásico submarino) e compressão de baixa pressão**: subtraem um $\\Delta p_{boost}(q)$ da curva "
            "requerida, deslocando a interseção para a direita — desde que o ponto de operação permaneça dentro do **envelope operacional** "
            "da máquina (entre *downthrust* e *upthrust* na BCS/ESP; entre a linha de ***surge*** à esquerda e ***stonewall/choke*** à direita "
            "no mapa do compressor centrífugo).\n\n"
            "**Regra de ouro (Migração de Gargalo)**: antes de sancionar qualquer CAPEX de intervenção, calcule a matriz de sensibilidade "
            "local $\\partial q^*/\\partial \\theta_k$ e verifique para qual elo a restrição migrará após a modificação (ex.: instalar "
            "compressão de boca de poço reduz $p_{wh}$, mas pode levar a velocidade no *tubing* acima da velocidade erosional ou induzir "
            "cone de água no reservatório!)."
        ),
        (
            "Sistema de rede de produção",
            "callout-tip",
            "Fundamentação teórica",
            "Equilíbrio hidráulico de Kirchhoff, interferência (*backpressure*) e otimização de redes",
            "Em redes coletoras reais (como Urucu, Gullfaks e os sistemas submarinos do pré-sal mostrados nas figuras, **Stanko, 2022, §2.4 e Cap. 3**), "
            "$N_w$ poços distintos descarregam em um *manifold* comum a uma pressão de junção $p_j$, que alimenta um tronco único até o separador:\n\n"
            "1. **Conservação nos nós (leis de Kirchhoff hidráulicas)**: na junção $j$, a pressão é única ($p_{out,1} = p_{out,2} = \\dots = p_j$) "
            "e a soma das vazões mássicas (ou volumétricas em condições-padrão para mesmo fluido) dos poços iguala a vazão no tronco: "
            "$\\sum_{i=1}^{N_w} q_{\\bar{g},i}(p_j) = q_{\\text{tronco}}(p_j, p_{sep})$.\n"
            "2. **Interferência mútua (*backpressure cross-talk*)**: abrir o *choke* de um poço de alta pressão eleva a vazão no tronco, "
            "aumentando $\\Delta p_{\\text{tronco}}$ e, portanto, elevando a pressão do *manifold* $p_j$. Esse aumento de contrapressão "
            "reduz a vazão dos poços vizinhos de menor pressão estática — podendo inclusive \"afogá-los\" ($p_j > p_{wh,\\max,k}$, exigindo "
            "válvulas de retenção *check valves* para impedir refluxo!).\n"
            "3. **Otimização de produção em rede**: quando os poços têm diferentes RGOs ou cortes de água e a UEP tem capacidade limitada "
            "de gás ou água, o problema ótimo de alocação consiste em escolher o vetor de aberturas de *choke* $\\mathbf{u} = (u_1,\\dots,u_{N_w})$ "
            "que maximiza $\\sum q_{\\bar{o},i}(\\mathbf{u})$ sujeito ao equilíbrio hidráulico da rede e às restrições $\\sum q_{\\bar{g},i} \\le q_{\\bar{g},\\max}$ "
            "e $\\sum q_{\\bar{w},i} \\le q_{\\bar{w},\\max}$ (**Stanko, 2022, §3.1**)."
        ),
    ],
    synthesis=r"""
A tabela a seguir resume como utilizar estrategicamente a escolha do nó de solução na Análise Nodal para diagnosticar gargalos e projetar intervenções no sistema integrado (**Jansen, 2020, §1.6 e Cap. 8; Guo, Liu & Tan, 2017, Cap. 6; Stanko, 2022, Cap. 2–3**):

| Nó de Solução Escolhido | Curva de Pressão Disponível ($p_{disp}$) | Curva de Pressão Requerida ($p_{req}$) | Decisões de Engenharia Diretamente Respondidas |
|:---|:---|:---|:---|
| **1. Fundo do poço ($p_{wf}$)** | $p_{wf} = f_{IPR}(q)$ (apenas reservatório + completação) | $p_{wf} = p_{sep} + \Delta p_{FL}(q) + \Delta p_{choke}(q) + \Delta p_{tub}(q)$ | Avaliação de dano/estimulação (*skin* $S$), impacto da depleção ($\bar{p}_R$), seleção de diâmetro de *tubing*, estabilidade do fluxo (IPR $\times$ VLP) |
| **2. Cabeça do poço a montante do *choke* ($p_{wh}$)** | $p_{wh} = f_{IPR}(q) - \Delta p_{tub}(q)$ (capacidade entregue pelo poço na superfície) | $p_{wh} = p_{sep} + \Delta p_{FL}(q) + \Delta p_{choke}(q)$ | Dimensionamento de abertura de *choke*, verificação de regime crítico ($p_{dc}/p_{wh} \le y_c$), determinação do fim do *plateau* ($\Delta p_{choke} \to 0$) |
| **3. Nó diferencial no elemento ativo (ex.: *choke* ou bomba/ESP)** | $p_{\text{mon}}(q)$ vindo de $p_R$ até a entrada do elemento | $p_{\text{jus}}(q)$ vindo de $p_{sep}$ até a saída do elemento | Leitura direta de $\Delta p_{choke}(q) = p_{\text{mon}} - p_{\text{jus}}$ (se $>0$) ou da altura manométrica requerida $\Delta p_{boost}(q) = p_{\text{jus}} - p_{\text{mon}}$ (se $<0$) |
| **4. *Manifold* / Junção de rede ($p_j$)** | Curva combinada $\sum_{i=1}^{N_w} q_i(p_j)$ dos poços tributários | Curva de escoamento do duto tronco $q_{\text{tronco}}(p_j, p_{sep})$ | Cálculo da contrapressão coletiva no *manifold*, diagnóstico de interferência entre poços fortes e fracos, dimensionamento de *tronco/riser* |
| **5. Separador primário ($p_{sep}$)** | Pressão de chegada da rede de coleta em função da vazão total | Pressão operacional requerida pelo trem de separação e compressão | Avaliação integrada do impacto de reduzir $p_{sep}$ sobre o ganho de vazão nos poços versus penalidade na separação e potência de compressão ([Aula 09](../09-exercise-phase-diagram-flash/index.html)) |
""",
    review=[
        "Defina matematicamente e fisicamente as curvas de pressão disponível e pressão requerida em um nó arbitrário e demonstre por que o ponto de interseção no ramo esquerdo descendente da TPR multifásica é instável.",
        "Explique por que o escoamento crítico (sônico) em um *choke* desacopla o poço de oscilações de pressão no *manifold*, e calcule a razão crítica $y_c$ para um gás natural com $k = 1{,}30$.",
        "Compare a equação teórica isentrópica para gás monofásico no *choke* com as correlações empíricas multifásicas da família de Gilbert (Gilbert, Ros, Baxendell, Achong), destacando suas faixas de validade.",
        "Quais os riscos operacionais associados ao efeito Joule–Thomson e à velocidade erosional em *chokes* de alta pressão, e como a engenharia de produção os previne em instalações terrestres e submarinas?",
        "Explique o fenômeno de migração de gargalo (*bottleneck migration*) usando dois exemplos práticos em que a modificação de um equipamento transfere a restrição para outro ponto do sistema.",
        "Em uma rede de produção onde três poços de diferentes pressões estáticas convergem para um mesmo *manifold*, descreva o procedimento iterativo para encontrar a pressão de equilíbrio da junção $p_j^*$ e explique como um poço forte pode restringir um poço fraco.",
    ],
    extra_refs=[
        "Guo, B.; Liu, X.; Tan, X. *Petroleum Production Engineering*. 2nd ed., Elsevier, 2017 (Cap. 5 — *Choke Performance*, pp. 133–150; Cap. 6 — *Well Deliverability*, pp. 151–199; Cap. 20 — *Gas Hydrate Control*).",
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (Cap. 1, §1.6 — Procedimento clássico de análise nodal; Cap. 5 — *Flow Through Restrictions*, pp. 109–143; Cap. 8 — *Well Performance* e estabilidade, pp. 238–274).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Cap. 2, §2.2–2.4 — Equilíbrio hidráulico em poços e redes; Cap. 3 — *Production Optimization*; Apêndice B — Dedução das equações de *choke*).",
    ],
)


# ==============================================================================
# 05 — Fluxogramas de Processo
# ==============================================================================
D["05-flow-diagram-system"] = dict(
    abstract=(
        "Estas notas estudam a documentação gráfica de engenharia de processos aplicada às facilidades de produção "
        "primária de óleo, gás natural e água produzida: Diagrama de Blocos (BFD), Fluxograma de Processo (PFD) e "
        "Diagrama de Tubulação e Instrumentação (P&ID / MFD), padronização de nomenclatura de equipamentos e malhas "
        "de instrumentação (norma ANSI/ISA-5.1), simbologia de válvulas manuais, auto-operadas e de controle, filosofia "
        "de falha segura (*fail-open* / *fail-closed*) e camadas de segurança de processo e *shutdown* (API RP 14C) "
        "(Stanko, 2022, Apêndice E e Cap. 6; Guo, Liu & Tan, 2017, §1.5, Cap. 10 e Cap. 11)."
    ),
    keywords=[
        "BFD", "PFD", "P&ID", "ISA 5.1", "processamento primário",
        "instrumentação e controle", "válvulas de controle", "falha segura", "API RP 14C"
    ],
    sections=[
        (
            "Hierarquia de fluxogramas de engenharia: do BFD ao P&ID",
            "Fluxogramas de processo",
            "Projetar, construir, comissionar e operar com segurança uma estação coletora terrestre ou o *topside* de "
            "um FPSO exige representações gráficas progressivamente detalhadas: o **BFD** comunica a arquitetura funcional "
            "macro; o **PFD** documenta a termodinâmica e os balanços de massa e energia; e o **P&ID** materializa a "
            "mecânica, as tubulações, as malhas de controle e os sistemas instrumentados de segurança."
        ),
        (
            "Nomenclatura padronizada e simbologia de equipamentos, válvulas e instrumentos (ISA 5.1)",
            "Nomenclatura de equipamentos",
            "Em empreendimentos multidisciplinares (processo, tubulação, instrumentação, automação, segurança e operação), "
            "o uso rigoroso de normas internacionais — como **ANSI/ISA-5.1** para instrumentação e **API RP 14C** para "
            "segurança de plataformas de produção — elimina ambiguidades que poderiam causar acidentes graves."
        ),
        (
            "Exemplos comentados e exercícios de leitura e elaboração de P&ID",
            "Exemplos",
            "Leitura estruturada de tags, identificação da localização física dos instrumentos (campo vs. sala de controle "
            "central vs. painel local) e auditoria de malhas de controle em vasos e tanques."
        ),
    ],
    notes=[
        (
            "Fluxograma de blocos",
            "callout-note",
            "Fundamentação teórica",
            "Os três trens do processamento primário em instalações de O&G (BFD padrão)",
            "Conforme esquematizado nos diagramas de processamento de **Stanko (2022, Apêndice E, Figs. E-1 e E-2)** e **Guo, Liu & Tan "
            "(2017, Cap. 10)**, o BFD de qualquer facilidade de produção primária organiza-se em **três rotas acopladas** a partir do "
            "separador trifásico de alta pressão (1º estágio):\n\n"
            "1. **Trem de óleo**: separação em estágios (HP $\\to$ MP $\\to$ LP/atmosférico, [Aula 07](../07-prod-syst-calc/index.html)) $\\to$ "
            "aquecimento e tratamento eletrostático (quebra de emulsão W/O e dessalinização com água de lavagem) $\\to$ estabilização de "
            "pressão de vapor (RVP e $\\text{BSW} < 0{,}5\\%$) $\\to$ medição fiscal e estocagem/exportação;\n"
            "2. **Trem de gás natural**: vasos depuradores (*scrubbers* / *knock-out drums*) $\\to$ compressão multiestágio com resfriadores "
            "interestágios (*intercoolers*) $\\to$ adoçamento (remoção de $\\text{CO}_2/\\text{H}_2\\text{S}$ por aminas ou membranas, como na "
            "[Lista 03](../../assignments/lista-03.html)) e desidratação com trietilenoglicol (TEG) ou peneiras moleculares (**Guo et al., 2017, §10.3**) "
            "$\\to$ gás combustível, *gas-lift*, reinjeção ou gasoduto de venda;\n"
            "3. **Trem de água produzida**: vaso desgaseificador (*degasser*) $\\to$ hidrociclones desoleadores $\\to$ flotação a gás dissolvido/"
            "induzido $\\to$ enquadramento de teor de óleos e graxas (TOG, ex. Resolução CONAMA 393/2007 para descarte no mar) ou filtração/"
            "desaeração para reinjeção no reservatório."
        ),
        (
            "Interpretação do PFD",
            "callout-tip",
            "Nota de engenharia",
            "Roteiro sistemático para auditar um PFD e sua tabela de correntes",
            "Um PFD (*Process Flow Diagram*) é a tradução gráfica direta de uma simulação estacionária de processo ([Aula 08 — DWSIM](../08-dwsim/index.html)). "
            "Ao revisar ou elaborar um PFD (como nas [Listas 02](../../assignments/lista-02.html) e [03](../../assignments/lista-03.html)):\n\n"
            "1. **Feche o balanço de massa por equipamento e global**: a soma das vazões mássicas ($\\mathrm{kg/h}$) de todas as correntes "
            "que entram em um separador, misturador ou planta deve igualar exatamente a soma das correntes que saem (vazões volumétricas "
            "$\\mathrm{m^3/h}$ **não** se conservam quando há mudança de pressão, temperatura ou fase!);\n"
            "2. **Verifique a consistência termodinâmica de $p$ e $T$**: o escoamento passivo sempre ocorre de maior para menor pressão "
            "(quedas típicas de $0{,}3\\text{--}0{,}7\\text{ bar}$ em trocadores de calor); elevações de pressão exigem bombas (líquido) ou "
            "compressores (gás, acompanhados de forte elevação de temperatura politrópica);\n"
            "3. **Identifique reciclos**: correntes de condensado recolhidas nos *scrubbers* interestágios da compressão retornam a estágios "
            "anteriores de separação, alterando a carga líquida dos vasos."
        ),
        (
            "Diagrama de Processo e Instrumentação",
            "callout-important",
            "Nota de engenharia",
            "As três malhas de controle essenciais de um separador trifásico no P&ID",
            "Em um separador trifásico de produção (como o separador HP analisado nas questões de P&ID das [Listas 02](../../assignments/lista-02.html) "
            "e [03](../../assignments/lista-03.html)), o equilíbrio estacionário depende de **três malhas de controle feedback independentes** "
            "codificadas segundo a **ISA 5.1** (**Guo et al., 2017, §10.2**):\n\n"
            "- **Malha de pressão (`PT` $\\to$ `PIC` $\\to$ `PV`)**: instalada na tubulação de saída de gás no topo do vaso; modula a abertura "
            "da válvula `PV` para manter $p_{sep}$ constante no *setpoint*;\n"
            "- **Malha de nível de óleo (`LT` $\\to$ `LIC` $\\to$ `LV` da câmara de óleo)**: instalada a jusante da chicana vertedoura (*weir*); "
            "modula a descarga de óleo para o estágio seguinte mantendo o selo líquido;\n"
            "- **Malha de nível de interface óleo–água (`LIT` $\\to$ `LIC` $\\to$ `LV` de água)**: mede a altura da interface água/óleo na "
            "câmara de decantação a montante do *weir* e modula a saída de água produzida no fundo, evitando que óleo escape pela linha de "
            "água ou que água transborde o *weir* junto com o óleo."
        ),
        (
            "Simbologia instrumental básica: Válvulas de Ctrl",
            "callout-warning",
            "Atenção / Armadilha",
            "Seleção da posição de falha segura (FO vs. FC) e risco de *gas blowby*",
            "Em pneumática industrial, o atuador a diafragma e mola define o estado mecânico da válvula na perda de suprimento de ar de "
            "instrumento ou energia elétrica: **Falha Fechada (`FC` / *Air-to-Open*)** ou **Falha Aberta (`FO` / *Air-to-Close*)**. "
            "A escolha **nunca** é arbitrária — decorre da análise de riscos (HAZOP):\n\n"
            "- **Válvula `LV` de descarga de líquido de um separador HP $\\to$ MP**: deve ser obrigatoriamente **Falha Fechada (`FC`)**! "
            "Se falhasse aberta, esvaziaria o selo líquido do vaso de alta pressão e dispararia o perigosíssimo fenômeno de ***gas blowby*** "
            "(passagem livre de gás a $70\\text{ bar}$ para um vaso de baixa pressão projetado para $10\\text{ bar}$, podendo rompê-lo se "
            "superar a capacidade da `PSV`!);\n"
            "- **Válvula `PV` de despressurização/*blowdown* (`BDV`) para o *flare* ou válvula de reciclo *anti-surge* de compressor**: "
            "deve ser **Falha Aberta (`FO`)**, aliviando energia ou protegendo o compressor contra destruição mecânica por *surge*;\n"
            "- **Válvulas de bloqueio de emergência (`SDV` / `ESDV`) na chegada de *risers* e cabeças de poço**: **Falha Fechada (`FC`)**, "
            "isolando inventários de hidrocarbonetos (**Guo et al., 2017, §1.5**)."
        ),
        (
            "Nomenclatura de Instrumentos",
            "callout-note",
            "Fundamentação teórica",
            "Camadas de proteção em instalações petrolíferas (API RP 14C): controle vs. SIS/ESD vs. PSV",
            "Ao ler um P&ID de petróleo e gás, nunca confunda instrumentos de **controle contínuo de processo (BPCS)** com dispositivos "
            "de **segurança e parada de emergência (SIS / ESD)** padronizados pela norma **API RP 14C** (**Guo, Liu & Tan, 2017, §1.5, pp. 35–41**):\n\n"
            "1. **Camada 1 — Controle regulatório normal**: transmissores e controladores `PIC`, `LIC`, `TIC`, `FIC` mantendo a planta no ponto ótimo;\n"
            "2. **Camada 2 — Alarmes ao operador**: `PAH`/`PAL`, `LAH`/`LAL` no sistema supervisório da sala de controle central (círculo com traço horizontal contínuo);\n"
            "3. **Camada 3 — Sistema Instrumentado de Segurança (ESD / PSD)**: sensores independentes de nível/pressão muito alto ou muito baixo "
            "(`PSHH`, `PSLL`, `LSHH`, `LSLL`) que atuam automaticamente fechando válvulas de bloqueio `SDV` na entrada do separador (evitando "
            "transbordamento de líquido para o compressor — *liquid carryover* — em `LSHH`, ou *gas blowby* em `LSLL`);\n"
            "4. **Camada 4 — Alívio mecânico físico**: válvula de segurança e alívio por mola (`PSV` / *Pressure Safety Valve*) calibrada na "
            "PMTA (Pressão Máxima de Trabalho Admissível) do vaso, descarregando para o coletor de *flare* como última barreira contra ruptura."
        ),
        (
            "Exercício (cont.)",
            "callout-tip",
            "Observação",
            "Dica metodológica para resolução de inventários de P&ID",
            "Para preencher quadros de identificação de equipamentos e malhas sem omitir itens (como no exercício desta aula e nas questões "
            "de P&ID das [Listas 02](../../assignments/lista-02.html) e [03](../../assignments/lista-03.html)), varra o desenho em quatro "
            "passagens ordenadas: (1) vasos, tanques e máquinas rotativas (tags de equipamento: `V-`, `T-`, `P-`, `C-`, `E-`); "
            "(2) linhas principais de processo e válvulas manuais/retenção/controle; (3) balões de campo (sem linha interna) ligados "
            "diretamente a tomadas nos vasos/tubos (`PT`, `LT`, `TT`, `FT`, `TI`, `PI`); e (4) balões de sala de controle (com linha "
            "sólida/tracejada ou hexágonos/quadrados de CLP/SDCD) seguindo as linhas tracejadas de sinal elétrico/pneumático até o elemento final."
        ),
    ],
    synthesis=r"""
A tabela comparativa abaixo resume o escopo, o conteúdo obrigatório, o público-alvo e o estágio do projeto (visto na [Aula 00b](../00b-value-chain/index.html)) em que cada fluxograma é elaborado e utilizado:

| Característica | BFD (*Block Flow Diagram*) | PFD (*Process Flow Diagram*) | P&ID (*Piping & Instrumentation Diagram*) |
|:---|:---|:---|:---|
| **Fase típica de geração** | Viabilidade e Conceito (DG1–DG2) | Seleção de Conceito e FEED (DG2–DG3) | FEED avançado, Detalhamento (EPC) e Operação |
| **Representação dos processos** | Blocos retangulares funcionais por subsistema | Símbolos padronizados dos equipamentos principais | Todos os equipamentos (inclusive reservas), internos, bocais e drenos |
| **Balanço de massa e energia ($p, T, \dot{m}, z_i$)** | Vazões globais resumidas de entrada/saída | **Completo** (tabela numerada de todas as correntes) | **Não apresenta** tabela de balanço de massa/energia |
| **Tubulações** | Setas funcionais entre blocos | Linhas de processo principais e reciclos | Todas as linhas com diâmetro nominal, *spec* metalúrgica, isolamento e sentido |
| **Válvulas e Instrumentação** | Omitidas | Apenas válvulas de controle primárias conceituais | **Completa**: todas as válvulas manuais, retenção, controle (`FO`/`FC`), tags ISA 5.1, intertravamentos ESD e `PSV`s |
| **Uso principal na carreira** | Comunicação executiva, escopo do ativo e estudos preliminares | Simulação termodinâmica ([Aula 08](../08-dwsim/index.html)) e dimensionamento ([Aula 07](../07-prod-syst-calc/index.html)) | HAZOP, compra/montagem, comissionamento, operação diária e permissão de trabalho |
""",
    review=[
        "Compare BFD, PFD e P&ID quanto às informações presentes e ausentes em cada um e associe-os às fases de desenvolvimento de um campo (DG1 a Operação).",
        "Descreva os três trens principais (óleo, gás e água produzida) que compõem o BFD típico de uma plataforma de processamento primário.",
        "Segundo a norma ANSI/ISA-5.1, decodifique completamente as tags `LIC-205`, `PSHH-101`, `FT-302` e `LV-205`, indicando também a diferença visual entre um instrumento montado no campo e uma função acessível ao operador na sala de controle central.",
        "Desenhe mentalmente ou descreva as três malhas básicas de controle (`PIC`, `LIC` do óleo e `LIC` da interface água-óleo) de um separador trifásico horizontal.",
        "Explique o que é o fenômeno de *gas blowby* entre vasos em série e justifique por que a válvula de controle de nível (`LV`) de saída de líquido de um separador de alta pressão deve ser especificada como falha fechada (`FC`).",
        "Qual a diferença funcional entre um controlador `PIC` e os dispositivos `PSHH` + `SDV` e `PSV` segundo a filosofia de camadas de proteção da API RP 14C?",
    ],
    extra_refs=[
        "API RP 14C. *Recommended Practice for Analysis, Design, Installation, and Testing of Safety Systems for Offshore Production Facilities*. American Petroleum Institute.",
        "Guo, B.; Liu, X.; Tan, X. *Petroleum Production Engineering*. 2nd ed., Elsevier, 2017 (§1.5 — *Safety Control System*, pp. 35–41; Cap. 10 — *Separation Systems*, pp. 262–293).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Apêndice E — *Oil & Gas Processing Diagrams*, pp. 226–227).",
    ],
)

# ==============================================================================
# 06 — Comportamento de Fases e Cálculo Flash
# ==============================================================================
D["06-phase-diagram-flash-calcs"] = dict(
    abstract=(
        "Estas notas desenvolvem os fundamentos termodinâmicos do comportamento de fases de misturas de hidrocarbonetos "
        "e a formulação completa do cálculo *flash* isotérmico ($p, T$) ao longo da trajetória reservatório–poço–separador. "
        "Abordam-se a classificação dos cinco tipos de fluidos de reservatório via envelopes $p$–$T$, a geração de tabelas "
        "*Black-Oil* a partir de testes PVT de separador, o fator de compressibilidade $Z$ (equação do virial, estados "
        "correspondentes e correção ácida de Wichert–Aziz), as equações de estado cúbicas de van der Waals, Soave–Redlich–Kwong "
        "(SRK) e Peng–Robinson (PR), o equilíbrio líquido–vapor via igualdade de fugacidades (abordagens $\\gamma$–$\\phi$, "
        "$\\phi$–$\\phi$ e cartas empíricas GPSA), a equação de Rachford–Rice e a implementação computacional passo a passo "
        "do algoritmo *flash* composicional em Julia e Python (Jansen, 2020, Cap. 2 e Apêndice B; Stanko, 2022, Cap. 4 e "
        "Apêndices F–G; Guo, Liu & Tan, 2017, Cap. 2 e §10.2.3)."
    ),
    keywords=[
        "diagrama de fases", "envelopes p-T", "fator de compressibilidade Z",
        "Peng-Robinson", "SRK", "fugacidade", "Rachford-Rice", "cálculo flash", "Julia", "Python"
    ],
    sections=[
        (
            "Motivação: envelopes de fases e trajetória termodinâmica na produção",
            "Motivação",
            "Entre o poro do reservatório (alta pressão e alta temperatura) e o tanque de estocagem (pressão atmosférica e "
            "temperatura ambiente), a corrente produzida percorre uma trajetória $p$–$T$ que cruza fronteiras de saturação, "
            "liberando gás dissolvido ou condensando líquidos. Toda propriedade hidrodinâmica usada nas Aulas 03 e 04 "
            "($\\rho, \\mu, H_L, B_o, R_s$) e toda vazão nos separadores das Aulas 07, 08 e 09 decorrem desse comportamento "
            "termodinâmico (Jansen, 2020, §2.4; Stanko, 2022, Cap. 4)."
        ),
        (
            "Gases reais, fator $Z$ e equações de estado cúbicas (vdW, SRK, PR)",
            "Propriedades das substâncias puras",
            "Nas pressões típicas de reservatórios e separadores primários ($20\\text{--}700\\text{ bar}$), forças atrativas "
            "de dispersão e repulsivas de volume excluído invalidam a lei dos gases ideais. Equações de estado volumétricas "
            "— em especial as cúbicas de dois parâmetros SRK e Peng–Robinson — representam simultaneamente as fases vapor "
            "e líquida com excelente compromisso entre simplicidade algébrica e fidelidade física."
        ),
        (
            "Equilíbrio termodinâmico de fases e fugacidade",
            "Regra de fases",
            "A segunda lei da termodinâmica impõe que o equilíbrio entre fases coexistentes ocorra sob igualdade de "
            "temperatura, pressão e potencial químico — traduzida operacionalmente na engenharia química e de petróleo "
            "pela igualdade de **fugacidades** ($f_i^L = f_i^V$) de cada componente da mistura."
        ),
        (
            "Equilíbrio líquido–vapor (ELV) de misturas multicomponentes",
            "Equilíbrio de fases Líquido-Vapor (ELV)",
            "Em misturas multicomponentes de hidrocarbonetos com contaminantes ($\\text{N}_2, \\text{CO}_2, \\text{H}_2\\text{S}$), "
            "as razões de equilíbrio $K_i = y_i/x_i$ dependem não apenas de $p$ e $T$, mas também da própria composição das "
            "fases através dos parâmetros de interação binária $k_{ij}$ e regras de mistura."
        ),
        (
            "Formulação matemática do cálculo *flash* isotérmico (Rachford–Rice)",
            "Cálculo flash",
            "Conhecidos $p$, $T$ e a composição molar global $z_i$ que alimenta um nó da tubulação ou um vaso separador, "
            "o cálculo *flash* determina a partição molar entre vapor ($V$) e líquido ($L = 1 - V$) e as composições de "
            "equilíbrio $y_i$ e $x_i$."
        ),
        (
            "Implementação computacional completa do *flash* $\\phi$–$\\phi$ em Julia e Python",
            "Codificando o algoritmo flash",
            "Construção modular e auditável dos seis blocos do algoritmo *flash* com a equação de estado de Peng–Robinson "
            "em Julia e em Python, servindo de referência analítica/numérica para validação cruzada com o simulador DWSIM "
            "na [Aula 08](../08-dwsim/index.html) e aplicação no [Projeto Computacional 2](../../assignments/projeto-02.html)."
        ),
    ],
    notes=[
        (
            "Caminho dos fluidos de produção",
            "callout-important",
            "Fundamentação teórica",
            "Classificação dos cinco fluidos de reservatório no diagrama $p$–$T$",
            "A posição relativa da temperatura do reservatório ($T_R$) frente ao **ponto crítico ($T_c, p_c$)** e à ***cricondentherm* "
            "($T_{ct}$**, máxima temperatura em que duas fases coexistem) define cinco classes de fluidos com estratégias de produção "
            "distintas (**Jansen, 2020, §2.4, Fig. 2.2; McCain, 1990**):\n\n"
            "1. ***Black Oil* (óleo convencional/pesado, $T_R \\ll T_c$)**: curvas de iso-qualidade espaçadas, RGO moderada ($< 250\\text{--}350\\text{ Sm}^3/\\text{Sm}^3$), $B_o < 2{,}0$; cruza a linha de bolha;\n"
            "2. **Óleo volátil ($T_R < T_c$, próximo de $T_c$)**: pequena queda abaixo de $p_b$ vaporiza 40–60% do volume no poro; exige modelagem composicional (tabelas *Black-Oil* simples erram a recuperação de condensado no separador);\n"
            "3. **Gás condensado retrógrado ($T_c < T_R < T_{ct}$)**: inicialmente gás monofásico acima do ponto de orvalho superior; durante a depleção isotérmica em $T_R$, cruza a curva de orvalho e **condensa líquido retrógrado dentro do meio poroso** (*condensate banking* ao redor do poço, reduzindo drasticamente a permeabilidade relativa ao gás!);\n"
            "4. **Gás úmido ($T_R > T_{ct}$, mas $T_{sep}$ entra no envelope bifásico)**: permanece 100% gasoso no reservatório durante toda a depleção, mas condensa hidrocarbonetos líquidos ricos na subida pelo *tubing*/separador (exigindo atenção a *liquid loading* de Turner na [Aula 03](../03-prod-profile-calcs/index.html) e separação de condensado);\n"
            "5. **Gás seco ($T_R > T_{ct}$ e trajetória superficial inteiramente fora do envelope hidrocarboneto)**: não forma condensado líquido nem no reservatório nem na superfície (apenas eventual água condensada)."
        ),
        (
            "Análise PVT separador",
            "callout-note",
            "Nota de engenharia",
            "Como o teste de separador conecta o modelo composicional às propriedades *Black-Oil* ($B_o, R_s$)",
            "**Stanko (2022, Cap. 4, §4.1–4.5)** ressalta um ponto frequentemente esquecido: os fatores $B_o(p)$ e $R_s(p)$ usados nas "
            "equações de IPR e TPR das [Aulas 03](../03-prod-profile-calcs/index.html) e [04](../04-nodal-analysis/index.html) **não são "
            "propriedades intrínsecas apenas do fluido no reservatório** — eles dependem das pressões e temperaturas do trem de separadores "
            "na superfície! No laboratório (ou em um simulador composicional), uma amostra de óleo vivo a $(p, T)$ é submetida a uma "
            "sequência de *flashes* nas exatas condições $(p_{sep,k}, T_{sep,k})$ da planta até o tanque ($p_{sc}, T_{sc}$): otimizar as "
            "pressões dos separadores ([Aula 07](../07-prod-syst-calc/index.html)) reduz a vaporização de intermediários, **diminuindo "
            "$B_o$ e $R_s$** e aumentando o volume de óleo estabilizado vendido para a mesma vazão molar vinda do poço!"
        ),
        (
            "Obtenção do fator de compressibilidade",
            "callout-tip",
            "Nota de engenharia",
            "Correlações numéricas de Standing–Katz e correção de Wichert–Aziz para $\\text{CO}_2/\\text{H}_2\\text{S}$",
            "Em cálculos rápidos sem análise composicional completa (quando se conhece apenas a densidade relativa do gás $\\gamma_g = M_g/28{,}97$, "
            "como na [Lista de Revisão A](../../assignments/revisao-a.html)), a carta clássica de Standing & Katz (1942) é reproduzida com "
            "erro $< 0{,}5\\%$ pelas equações de estado ajustadas de **Hall–Yarborough (1973)** ou **Dranchuk–Abou-Kassem (1975)** "
            "($0{,}2 \\le p_{pr} \\le 30$, $1{,}0 < T_{pr} \\le 3{,}0$; **Guo et al., 2017, §2.3.3; Jansen, 2020, Apêndice B-3**). "
            "Atenção: na presença de gases ácidos ($y_{\\text{CO}_2}$ e $y_{\\text{H}_2\\text{S}}$, muito expressivos no pré-sal brasileiro!), "
            "**é obrigatório aplicar a correção de Wichert–Aziz (1972)** sobre $T_{pc}$ e $p_{pc}$ antes de entrar na correlação de $Z$:\n\n"
            "$$\\varepsilon = 120\\left(A^{0{,}9} - A^{1{,}6}\\right) + 15\\left(B^{0{,}5} - B^4\\right) \\;[\\text{°R}], \\quad "
            "T'_{pc} = T_{pc} - \\varepsilon, \\quad p'_{pc} = \\frac{p_{pc}\\,T'_{pc}}{T_{pc} + B(1-B)\\varepsilon}$$\n\n"
            "com $A = y_{\\text{H}_2\\text{S}} + y_{\\text{CO}_2}$ e $B = y_{\\text{H}_2\\text{S}}$ (em unidades SI, $\\varepsilon_{\\text{K}} = \\varepsilon_{\\text{°R}}/1{,}8$)."
        ),
        (
            "Regra de fases de Gibbs",
            "callout-note",
            "Observação",
            "Graus de liberdade intensivos de Gibbs ($F = C - \\pi + 2$)",
            "Para uma mistura de $C$ componentes distribuída em $\\pi$ fases em equilíbrio termodinâmico sem reações químicas, o número "
            "de variáveis intensivas independentes é $F = C - \\pi + 2$. Para uma substância pura ($C=1$) em equilíbrio líquido–vapor "
            "($\\pi=2$), $F = 1$: fixada a temperatura $T$, a pressão de saturação $p^{vap}(T)$ fica univocamente determinada. Já em uma "
            "mistura multicomponente ($C \\ge 2$), fixar $p$ e $T$ do separador ainda deixa graus de liberdade composicionais que só "
            "se fecham quando acoplamos as relações de equilíbrio ($y_i = K_i x_i$) aos **balanços molares por componente** da alimentação $z_i$ "
            "(dando origem ao problema *flash* fechado!)."
        ),
        (
            "Peng-Robinson (PR)",
            "callout-important",
            "Nota de engenharia",
            "Comparação SRK vs. PR, translação de volume de Peneloux e fração pesada $\\text{C}_{7+}$",
            "Tanto **SRK (1972)** quanto **Peng–Robinson (1976)** preveem com excelente exatidão o equilíbrio de fases vapor–líquido de "
            "hidrocarbonetos apolares, sendo PR ligeiramente superior para densidades líquidas próximas à região crítica ($Z_c^{\\text{PR}} = 0{,}307$ "
            "contra $Z_c^{\\text{SRK}} = 0{,}333$, mais próximo do experimental $0{,}27\\text{--}0{,}29$ de hidrocarbonetos; **Jansen, 2020, §2.5**). "
            "Na prática industrial de engenharia de petróleo, dois refinamentos são decisivos:\n\n"
            "1. **Translação de volume (*Volume Shift* de Peneloux et al., 1982)**: corrige o volume molar calculado pela EOS subtraindo uma "
            "constante por componente, $\\hat{v}^{\\text{corr}} = \\hat{v}^{\\text{EOS}} - \\sum x_i c_i$, eliminando erros de $5\\text{--}12\\%$ "
            "na massa específica do óleo $\\rho_L$ **sem alterar as razões de equilíbrio $K_i$** (pois os deslocamentos cancelam-se na igualdade de fugacidades!);\n"
            "2. **Caracterização da fração pesada ($\\text{C}_{7+}$ ou $\\text{C}_{10+}$)**: em petróleos reais, a cauda pesada agrupa centenas "
            "de parafinas, naftênicos e aromáticos; tratá-la sem desdobrar em pseudocomponentes (*splitting/lumping*) e sem calibrar $T_c, p_c, \\omega$ "
            "e os coeficientes de interação binária $k_{ij}$ (especialmente pares $\\text{C}_1\\text{--}\\text{C}_{7+}$, $\\text{CO}_2\\text{--}\\text{HC}$ e "
            "$\\text{N}_2\\text{--}\\text{HC}$) pode deslocar o ponto de bolha previsto em dezenas de bar."
        ),
        (
            "Coeficiente de fugacidade e o equilíbrio",
            "callout-warning",
            "Fundamentação teórica",
            "Igualdade de fugacidades ($\\phi$–$\\phi$) e teste de estabilidade de fases (Michelsen)",
            "Na abordagem simétrica $\\phi$–$\\phi$ (padrão para sistemas de óleo e gás em média e alta pressão), a mesma EOS cúbica descreve "
            "ambas as fases:\n\n"
            "$$f_i^L = f_i^V \\iff x_i\\,\\phi_i^L(x, p, T)\\,p = y_i\\,\\phi_i^V(y, p, T)\\,p \\iff K_i = \\frac{y_i}{x_i} = \\frac{\\phi_i^L}{\\phi_i^V}$$\n\n"
            "**Armadilha numérica**: todo algoritmo *flash* admite sempre a **solução trivial** $x_i = y_i = z_i \\Rightarrow \\phi_i^L = \\phi_i^V \\Rightarrow K_i = 1$ "
            "($\\ln K_i = 0$)! Perto do ponto crítico ou da fronteira do envelope de fases, a substituição sucessiva simples pode colapsar "
            "para a solução trivial ou não identificar se a mistura é monofásica. Simuladores profissionais (como o DWSIM na [Aula 08](../08-dwsim/index.html)) "
            "precedem o *flash* pelo **teste de estabilidade do plano tangente de Gibbs (TPD — Michelsen, 1982)**, verificando se a divisão "
            "em duas fases efetivamente reduz a energia livre de Gibbs total do sistema."
        ),
        (
            "Cartas da GPSA",
            "callout-tip",
            "Observação",
            "Quando usar a correlação de Wilson ou as cartas GPSA vs. EOS completa?",
            "- **Equação de Wilson (1968)**: $K_i \\approx \\dfrac{p_{c,i}}{p}\\exp\\!\\left[5{,}373(1+\\omega_i)\\left(1 - \\dfrac{T_{c,i}}{T}\\right)\\right]$ "
            "independe da composição e funciona muito bem a **baixas pressões** ($p \\lesssim 5\\text{--}10\\text{ bar}$) e como **estimativa "
            "inicial $K_i^{(0)}$** da 1ª iteração do algoritmo *flash* $\\phi$–$\\phi$, mas falha severamente em altas pressões porque jamais "
            "faz $K_i \\to 1$ na pressão crítica da mistura;\n"
            "- **Cartas GPSA** ([Aula 07](../07-prod-syst-calc/index.html)): incorporam o efeito médio da composição por meio do parâmetro "
            "empírico de **pressão de convergência $p_{conv}$** (onde todas as curvas $K_i(p)$ convergem para $K_i = 1$), permitindo cálculos "
            "manuais rápidos de separadores para misturas parafínicas doces;\n"
            "- **EOS Cúbica ($\\phi$–$\\phi$, PR/SRK)**: obrigatória para altas pressões, óleos voláteis/condensados, presença de $\\text{CO}_2/\\text{H}_2\\text{S}/\\text{N}_2$ "
            "e simulação acoplada de balanço de energia."
        ),
        (
            "Equacionamento 3/3",
            "callout-important",
            "Nota de engenharia",
            "Propriedades matemáticas da função de Rachford–Rice e testes prévios de fase única",
            "Escrevendo a função objetivo de **Rachford–Rice (1952)** em termos da fração molar vaporizada $V = 1 - L \\in [0, 1]$:\n\n"
            "$$g(V) = \\sum_{i=1}^{C} (y_i - x_i) = \\sum_{i=1}^{C} \\frac{z_i\\,(K_i - 1)}{1 + V\\,(K_i - 1)} = 0$$\n\n"
            "Sua derivada em relação a $V$ é estritamente negativa em todo intervalo livre de polos:\n\n"
            "$$g'(V) = -\\sum_{i=1}^{C} \\frac{z_i\\,(K_i - 1)^2}{\\left[1 + V\\,(K_i - 1)\\right]^2} < 0$$\n\n"
            "Como $g(V)$ é **estritamente decrescente**, existe **uma única raiz** $V \\in (0, 1)$ se, e somente se, $g(0) > 0$ e $g(1) < 0$! "
            "Isso fornece o teste obrigatório antes de chamar `brentq(g, 0.0, 1.0)`:\n\n"
            "1. Se $g(0) = \\sum z_i K_i - 1 \\le 0$: mistura é **100% líquido sub-resfriado** ($V = 0, L = 1, x_i = z_i$);\n"
            "2. Se $g(1) = 1 - \\sum z_i / K_i \\ge 0$: mistura é **100% vapor superaquecido** ($V = 1, L = 0, y_i = z_i$);\n"
            "3. Caso $g(0) > 0$ e $g(1) < 0$: mistura é **bifásica** e `brentq` em $[0, 1]$ converge garantidamente sem jamais cruzar as "
            "assíntotas verticais $V_{\\text{polo},i} = -1/(K_i - 1)$!"
        ),
        (
            "Exemplo ELV (flash): resolução",
            "callout-tip",
            "Observação",
            "Checklist de auditoria física após a convergência do *flash*",
            "Sempre audite a saída de um cálculo *flash* (seja em código próprio ou no DWSIM) verificando cinco invariantes:\n\n"
            "1. **Normalização**: $\\left|\\sum x_i - 1\\right| < 10^{-8}$ e $\\left|\\sum y_i - 1\\right| < 10^{-8}$;\n"
            "2. **Conservação molar por espécie**: $L x_i + V y_i = z_i$ para todo $i = 1,\\dots,C$;\n"
            "3. **Ordenação de volatilidade**: em hidrocarbonetos homólogos, $K_{\\text{C}_1} > K_{\\text{C}_2} > K_{\\text{C}_3} > \\dots > K_{\\text{C}_{16}}$;\n"
            "4. **Consistência de raízes compressíveis**: $Z_m^V > Z_m^L > B_m > 0$ e $\\rho_L > \\rho_V$;\n"
            "5. **Igualdade de fugacidades**: $\\max_i \\left|f_i^L / f_i^V - 1\\right| < \\text{tol}$ (tipicamente $10^{-7}\\text{ a }10^{-10}$)."
        ),
        (
            "Colocando todos os passos de uma só vez (Python)",
            "callout-note",
            "Nota de engenharia",
            "Aceleração da substituição sucessiva e transição para projetos multiestágio",
            "O laço externo implementado no Passo 6 atualiza $K_i^{(k+1)} = K_i^{(k)}\\left(f_i^L / f_i^V\\right) = \\phi_i^L / \\phi_i^V$ "
            "(**substituição sucessiva direta**), que é extremamente estável longe do ponto crítico (convergindo em 5–15 iterações nas "
            "condições típicas de separadores de superfície das [Aulas 07](../07-prod-syst-calc/index.html) e [09](../09-exercise-phase-diagram-flash/index.html) "
            "e do [Projeto Computacional 2](../../assignments/projeto-02.html)). Próximo ao ponto crítico (onde $K_i \\to 1$ e o raio "
            "espectral da iteração tende a 1), a convergência torna-se lenta, empregando-se em simuladores industriais aceleração de "
            "autovalor dominante (GDEM de Crowe & Nishio / Michelsen) ou método de Newton de segunda ordem."
        ),
    ],
    synthesis=r"""
O quadro abaixo sintetiza o fluxo lógico completo do algoritmo *flash* isotérmico $\phi$–$\phi$ com EOS de Peng–Robinson implementado nesta aula, evidenciando as equações, entradas/saídas e proteções numéricas de cada etapa:

| Etapa do Algoritmo | Entrada(s) | Equação / Operação Central | Proteção Numérica / Critério Físico |
|:---|:---|:---|:---|
| **1. Propriedades puras e $\alpha_i(T)$** | $p, T, z_i, T_{c,i}, p_{c,i}, \omega_i, k_{ij}$ | $a_i = 0{,}45724\frac{R^2 T_{c,i}^2}{p_{c,i}}\alpha_i(T)$, $b_i = 0{,}07780\frac{R T_{c,i}}{p_{c,i}}$ | Usar $\kappa_i$ modificado para pesados ($\omega_i > 0{,}49$) quando aplicável; $T, p$ absolutos |
| **2. Inicialização $K_i^{(0)}$** | $p, T, p_{c,i}, T_{c,i}, \omega_i$ | Wilson: $K_i^{(0)} = \frac{p_{c,i}}{p}\exp\!\left[5{,}373(1+\omega_i)\left(1 - \frac{T_{c,i}}{T}\right)\right]$ | Evita solução trivial $K_i = 1$ na partida |
| **3. Partição de fases (Rachford–Rice)** | $z_i, K_i^{(k)}$ | $\sum_{i=1}^C \dfrac{z_i(K_i - 1)}{1 + V(K_i - 1)} = 0 \implies V, L=1-V$ | Checar $g(0)>0$ e $g(1)<0$; resolver com `brentq` confinado em $[0, 1]$ |
| **4. Composições das fases** | $z_i, K_i^{(k)}, L, V$ | $x_i = \dfrac{z_i}{L + V K_i}$, $\quad y_i = K_i\,x_i$ | Renormalizar se necessário e verificar $x_i \ge 0, y_i \ge 0$ |
| **5. Regras de mistura & raízes $Z^L, Z^V$** | $x_i, y_i, A_{ij}, B_i$ | $A_m = \sum_i\sum_j u_i u_j A_{ij}$, $B_m = \sum_i u_i B_i$; cúbica em $Z$ | Filtrar raízes reais com $Z > B_m$: tomar $\min(Z)$ para líquido e $\max(Z)$ para vapor |
| **6. Fugacidades & convergência** | $Z^L, Z^V, x_i, y_i, A_m, B_m$ | $f_i^\alpha = u_i\,\phi_i^\alpha\,p$; atualizar $K_i^{(k+1)} = K_i^{(k)}\dfrac{f_i^L}{f_i^V}$ | Parar quando $\sum (f_i^L/f_i^V - 1)^2 < \text{tol}$ (ex.: $10^{-12}$) e testar não-trivialidade |
""",
    review=[
        "Classifique os cinco tipos principais de fluidos de reservatório a partir da posição de $T_R$ no diagrama $p$–$T$ e explique por que um gás condensado sofre condensação retrógrada no meio poroso, enquanto um gás úmido só condensa na coluna/superfície.",
        "Explique como as propriedades *Black-Oil* ($B_o$ e $R_s$) dependem das condições operacionais do trem de separadores na superfície.",
        "Compare as equações de estado do virial, de van der Waals, SRK e Peng–Robinson quanto ao fundamento físico de seus termos e ao seu domínio de aplicação em engenharia de petróleo.",
        "Demonstre que a função de Rachford–Rice $g(V)$ é estritamente monótona decrescente para $V \\in [0, 1]$ e escreva as duas desigualdades em $g(0)$ e $g(1)$ que garantem a existência de equilíbrio bifásico.",
        "Diferencie as abordagens $\\gamma$–$\\phi$, $\\phi$–$\\phi$, equação de Wilson e cartas GPSA para o cálculo de equilíbrio líquido–vapor, indicando quando cada uma deve (ou não) ser utilizada.",
        "Qual o papel físico dos parâmetros de interação binária $k_{ij}$ e da translação de volume (*volume shift*) de Peneloux em uma equação de estado cúbica?",
        "Liste cinco verificações físicas e numéricas obrigatórias para validar o resultado de uma rotina computacional de cálculo *flash*.",
    ],
    extra_refs=[
        "Guo, B.; Liu, X.; Tan, X. *Petroleum Production Engineering*. 2nd ed., Elsevier, 2017 (Cap. 2 — *Properties of Petroleum Fluids*; §10.2.3 — *Flash calculation*).",
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (Cap. 2 — *Properties of Reservoir Fluids*, diagramas de fases e equações de estado, pp. 36–58; Apêndice B — Correlações PVT).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Cap. 4 — *Fluid Behavior Treatment in Oil and Gas Production Systems*, pp. 105–122; Apêndices F e G).",
    ],
)

# ==============================================================================
# 07 — Projeto de Facilidades de Produção
# ==============================================================================
D["07-prod-syst-calc"] = dict(
    abstract=(
        "Estas notas abordam o projeto termodinâmico e o pré-dimensionamento mecânico de sistemas de separação "
        "multiestágio em facilidades de produção primária: mecanismo físico de aumento da recuperação de óleo estabilizado "
        "pela despressurização em estágios, seleção do número ótimo de estágios e estimativa inicial de pressões pela "
        "regra de razão constante de Campbell, critérios de dimensionamento de vasos separadores pela capacidade de gás "
        "(equação de Souders–Brown) e pela capacidade de líquido (tempo de residência), execução manual/computacional "
        "de *flash* com cartas de pressão de convergência GPSA e estruturação profissional de memoriais de cálculo "
        "(Guo, Liu & Tan, 2017, Cap. 10; Stanko, 2022, §4.3 e Apêndice E)."
    ),
    keywords=[
        "separação multiestágio", "razão de pressões", "Souders-Brown",
        "tempo de residência", "dimensionamento de separadores", "cartas GPSA",
        "pressão de convergência", "memória de cálculo"
    ],
    sections=[
        (
            "Fundamentos e dimensionamento da separação multiestágio",
            "Sistema de produção",
            "Na chegada à facilidade de superfície, a corrente multifásica produzida a alta pressão precisa ser despressurizada "
            "até a condição atmosférica do tanque de estocagem (ou condição de exportação) maximizando o volume e o °API do "
            "líquido estabilizado e minimizando perdas de componentes intermediários valiosos ($\\text{C}_3\\text{--}\\text{C}_6$) "
            "para o gás (Guo, Liu & Tan, 2017, §10.2.3)."
        ),
        (
            "Determinação das pressões e temperaturas operacionais dos estágios",
            "Cálculo da p e T",
            "Fixada a pressão de chegada da linha de fluxo no separador de 1º estágio (HP) e a pressão do tanque de estoque, "
            "a regra clássica de razão geométrica constante fornece a estimativa inicial das pressões intermediárias, que é "
            "posteriormente refinada por otimização composicional ([Aula 09](../09-exercise-phase-diagram-flash/index.html) e "
            "[Projeto Computacional 2](../../assignments/projeto-02.html))."
        ),
        (
            "Cálculo *flash* via cartas GPSA, propriedades das fases e memória de cálculo",
            "Cálculo flash usando cartas GPSA",
            "As cartas de constantes de equilíbrio $K_i$ da GPSA (*Gas Processors Suppliers Association*) permitem estimar "
            "rapidamente a partição líquido–vapor, massas específicas e RGO de cada vaso, servindo tanto para engenharia "
            "conceitual rápida quanto para checagem de ordem de grandeza (*sanity check*) de simuladores comerciais."
        ),
    ],
    notes=[
        (
            "Estágios de separação: Identificação",
            "callout-important",
            "Fundamentação teórica",
            "Por que múltiplos estágios recuperam mais líquido estável que um *flash* único?",
            "A explicação termodinâmica reside no **efeito de gás portador (*stripping/carrier-gas effect*)** (**Guo et al., 2017, §10.2.3.1; "
            "Stanko, 2022, §4.3**):\n\n"
            "- Em um ***flash* único** direto da pressão de cabeça até $1\\text{ atm}$ (tanque), todo o metano ($\\text{C}_1$) e etano ($\\text{C}_2$) "
            "dissolvidos vaporizam-se de uma só vez, gerando uma fração molar vaporizada $V$ muito grande a baixa pressão (onde $K_i \\propto 1/p$ "
            "dos componentes intermediários propano, butanos, pentanos e hexanos também é elevado). Como $y_i V = z_i K_i V / [1 + V(K_i-1)]$, "
            "essa enorme massa de gás leve \"arrasta\" consigo em equilíbrio uma grande quantidade de $\\text{C}_3\\text{--}\\text{C}_6$ para o vapor!\n"
            "- Na **separação multiestágio**, a maior parte do $\\text{C}_1$ e $\\text{C}_2$ é removida logo no **1º separador a alta pressão** "
            "(onde $K_{\\text{C}_3\\text{--}\\text{C}_6}$ ainda é pequeno), saindo pelo topo. O líquido que segue para os estágios de média e "
            "baixa pressão já está quase livre de metano, de modo que nos *flashes* subsequentes $V_2, V_3$ são pequenos e os hidrocarbonetos "
            "intermediários permanecem na fase óleo — resultando em **maior volume de óleo de tanque (menor $B_o$)**, **maior °API** e **menor RGO total**!"
        ),
        (
            "Estágios de separação: predição",
            "callout-tip",
            "Nota de engenharia",
            "Regra de Campbell da razão constante de pressão ($R_p$) vs. otimização real",
            "Tenha atenção à convenção de contagem na literatura (**Campbell, 1976; Guo, Liu & Tan, 2017, Eq. 10.1, p. 268**): o **tanque de "
            "estocagem (*stock tank*) conta sempre como o último estágio de equilíbrio**! Assim, uma separação em $n_{est} = 3$ estágios "
            "possui $N_{sep} = n_{est} - 1 = 2$ vasos separadores pressurizados (HP e LP) mais o tanque, e a razão constante entre pressões "
            "absolutas sucessivas é:\n\n"
            "$$R_p = \\left(\\frac{p_1}{p_{st}}\\right)^{\\frac{1}{N_{sep}}} = \\left(\\frac{p_1}{p_{st}}\\right)^{\\frac{1}{n_{est}-1}} "
            "\\quad \\Longrightarrow \\quad p_k = \\frac{p_{k-1}}{R_p}$$\n\n"
            "Essa fórmula geométrica minimiza aproximadamente o trabalho politrópico de recompressão dos gases liberados e fornece um "
            "excelente ponto de partida, porém a pressão intermediária que **maximiza rigorosamente a recuperação volumétrica de óleo** "
            "costuma diferir em $10\\text{--}30\\%$ de $p_1/R_p$ devido à não-linearidade de $K_i(p, T, x, y)$, devendo ser refinada por "
            "varredura paramétrica ([Aula 09](../09-exercise-phase-diagram-flash/index.html))."
        ),
        (
            "Número de estágios de separação",
            "callout-note",
            "Observação",
            "Critérios práticos para escolha de 2, 3 ou 4 estágios e impacto na recompressão",
            "Segundo **Guo, Liu & Tan (2017, §10.2.3.1)**, óleos pesados/médios de baixa pressão de chegada ($p_1 < 15\\text{--}25\\text{ bar}$) "
            "e baixa RGO operam tipicamente com **2 estágios** (1 separador + tanque). Campos de alta pressão ($40\\text{--}90\\text{ bar}$), "
            "óleos leves/voláteis e FPSOs do pré-sal adotam quase universalmente **3 estágios** (separador HP + separador MP/LP ou tratador "
            "eletrostático pressurizado + vaso atmosférico/tanque de carga): além de recuperar $5\\text{--}15\\%$ a mais de líquido estável, "
            "separar 70–85% do gás já no 1º estágio a alta pressão ($40\\text{--}70\\text{ bar}$) **economiza enorme potência de compressão**, "
            "pois apenas as pequenas frações de gás dos estágios MP e LP precisam de compressores *booster* de baixa pressão (VRU — *Vapor Recovery Unit*)."
        ),
        (
            "Estágios de separação: dimensionamento",
            "callout-important",
            "Fundamentação teórica",
            "Dimensionamento mecânico de separadores (API 12J): Souders–Brown (gás) e retenção (líquido)",
            "Definidas as vazões de gás e líquido de cada estágio pelo cálculo *flash*, o engenheiro seleciona o diâmetro interno $D$ e o "
            "comprimento costura-a-costura $L_{ss}$ (ou altura $H$) do vaso atendendo simultaneamente a **dois critérios limitantes** "
            "(**Guo, Liu & Tan, 2017, §10.2.4, Eqs. 10.26–10.29, Tabelas 10.1–10.2**):\n\n"
            "1. **Capacidade de gás (critério de arraste de gotas de Souders–Brown)**: a velocidade superficial do gás na área livre $A_g$ "
            "do vaso não pode exceder a velocidade terminal de decantação das gotículas de líquido:\n"
            "   $$v_{g,\\max} = K_{SB}\\,\\sqrt{\\frac{\\rho_L - \\rho_g}{\\rho_g}}$$\n"
            "   Em unidades de campo (**Guo et al., Tabela 10.1**), o fator empírico $K_{SB}$ vale $0{,}06\\text{--}0{,}35\\text{ ft/s}$ "
            "($0{,}02\\text{--}0{,}11\\text{ m/s}$) para separadores **verticais** e $0{,}40\\text{--}0{,}50\\text{ ft/s}$ ($0{,}12\\text{--}0{,}15\\text{ m/s}$) "
            "para **horizontais** ($0{,}35\\text{ ft/s}$ em extratores de névoa *wire-mesh*), resultando em unidades de campo:\n"
            "   $$q_{g,sc}\\;[\\text{MMscf/d}] = 2{,}4\\,D^2\\,K_{SB}\\,\\frac{p}{Z\\,(T + 460)}\\,\\sqrt{\\frac{\\rho_L - \\rho_g}{\\rho_g}} \\quad (D\\text{ em ft},\\; p\\text{ em psia},\\; T\\text{ em °F})$$\n"
            "2. **Capacidade de líquido (critério de tempo de retenção $t_{ret}$)**: o volume útil de acumulação líquida $V_L$ deve garantir "
            "tempo suficiente para desgaseificação das bolhas e coalescência água–óleo:\n"
            "   $$q_L\\;[\\text{bbl/d}] = \\frac{1440\\,V_L\\;[\\text{bbl}]}{t_{ret}\\;[\\text{min}]} \\qquad \\left(\\text{ou em SI: } V_L\\;[\\text{m}^3] = \\frac{q_L\\;[\\text{m}^3/\\text{d}]\\cdot t_{ret}\\;[\\text{min}]}{1440}\\right)$$\n"
            "   Tempos típicos (**Guo et al., Tabela 10.2**): $1\\text{--}3\\text{ min}$ para separação bifásica gás–óleo leve ($>35\\ ^\\circ\\text{API}$), "
            "$3\\text{--}5\\text{ min}$ para óleo médio ($20\\text{--}35\\ ^\\circ\\text{API}$) e **$5\\text{--}15+\\text{ min}$** para separação "
            "**trifásica gás–óleo–água** ou óleos pesados/espumantes.\n\n"
            "**Qual critério governa?** Em separadores HP de poços de alta RGO/gás condensado, a **capacidade de gás** quase sempre governa "
            "o diâmetro; em separadores LP ou trifásicos com alto BSW, a **capacidade de líquido** e um volume extra de amortecimento de "
            "golfadas (*slug/surge factor* de $20\\text{--}50\\%$) governam o tamanho do vaso (**Guo et al., 2017, p. 274**). Vasos **horizontais** "
            "são preferidos para altas RGOs, espumas e separação trifásica em FPSOs (com chicanas quebra-ondas), enquanto **verticais** "
            "são preferidos quando há restrição severa de área de convés, produção de areia ou como *scrubbers* de sucção de compressores."
        ),
        (
            "Cartas GPSA",
            "callout-warning",
            "Nota de engenharia",
            "Significado físico da pressão de convergência ($p_{conv}$) nas cartas GPSA",
            "Ao ler uma carta GPSA (como nos exercícios da [Lista 02](../../assignments/lista-02.html) e da [Lista 04](../../assignments/lista-04.html)), "
            "observe que existe um conjunto diferente de cartas para cada **pressão de convergência** ($p_{conv} = 800, 1000, 1500, 2000, "
            "3000, 5000\\text{ psia}$). Fisicamente, $p_{conv}$ é a pressão na qual, mantendo-se a temperatura $T$ constante, o sistema "
            "atingiria um ponto crítico equivalente onde as fases líquida e vapor tornam-se indistinguíveis ($K_i \\to 1$ para todos os "
            "componentes). Enquanto a pressão do separador for muito inferior a $p_{conv}$ ($p \\lesssim 0{,}3\\,p_{conv}$, como a $20\\text{--}30\\text{ bar}$ "
            "frente a $p_{conv} \\approx 200\\text{--}345\\text{ bar}$), os valores de $K_i$ são pouco sensíveis à escolha exata da carta; "
            "já em separadores de muito alta pressão ($> 70\\text{--}100\\text{ bar}$) ou com teores elevados de $\\text{CO}_2$, deve-se "
            "calcular $p_{conv}$ pelo método de Hadden–Grayson (GPSA Sec. 25) ou migrar diretamente para *flash* EOS Peng–Robinson ([Aula 06](../06-phase-diagram-flash-calcs/index.html))."
        ),
        (
            "Memória de cálculo",
            "callout-note",
            "Nota de engenharia",
            "Cuidado com componentes leves dissolvidos ao estimar $\\rho_L$ e conversão para RGO padrão",
            "Na memória de cálculo manual da densidade da fase líquida $\\rho_L$, observe duas sutilezas importantes:\n\n"
            "1. Componentes como metano ($T_c = -82{,}6\\ ^\\circ\\text{C}$) e etano ($T_c = 32{,}2\\ ^\\circ\\text{C}$) estão **acima de suas "
            "temperaturas críticas** nas condições típicas do separador ($40\\text{--}75\\ ^\\circ\\text{C}$), não existindo como líquidos "
            "puros! Na regra de mistura $1/\\rho_L = \\sum w_i / \\rho_{L,i}$ (ou no método de Standing–Katz / GPSA), empregam-se **massas "
            "específicas líquidas aparentes efetivas** tabeladas ($\\rho_{L,\\text{C}_1,\\text{ap}} \\approx 300\\text{ kg/m}^3$, "
            "$\\rho_{L,\\text{C}_2,\\text{ap}} \\approx 356\\text{--}374\\text{ kg/m}^3$), ou calcula-se $\\rho_L = M_L p / (Z_L R T)$ com "
            "Peng–Robinson + translação de Peneloux ([Aula 06](../06-phase-diagram-flash-calcs/index.html) e [Aula 09](../09-exercise-phase-diagram-flash/index.html));\n"
            "2. Diferencie claramente a **RGO nas condições in-situ do separador** ($V_{g,sep}/V_{L,sep}$, usada para dimensionar o vaso!) "
            "da **RGO padrão de produção** ($q_{\\bar{g}}/q_{\\bar{o}}$ em $\\text{Sm}^3/\\text{Sm}^3$ ou $\\text{scf/STB}$, reportada na "
            "alocação de campo e usada nas curvas IPR/TPR)."
        ),
    ],
    synthesis=r"""
A tabela abaixo resume as quatro seções internas de qualquer vaso separador de produção e os critérios práticos de engenharia para seleção e dimensionamento preliminar (**Guo, Liu & Tan, 2017, Cap. 10; API Spec 12J**):

| Seção Interna / Aspecto de Projeto | Equipamento Interno Típico | Princípio Físico Dominante | Parâmetro de Projeto / Regra de Ouro |
|:---|:---|:---|:---|
| **1. Seção primária de entrada** | Defletor (*inlet diverter*), prato defletor ou ciclone de entrada | Variação brusca de quantidade de movimento / força centrífuga | Separa instantaneamente a fração grossa de líquido e reduz turbulência; proteger contra erosão |
| **2. Seção de sedimentação gravitacional (gás)** | Espaço livre superior + retificadores de fluxo | Balanço peso vs. arrasto aerodinâmico sobre gotas ($\gtrsim 100\text{--}140\;\mu\text{m}$) | Equação de Souders–Brown: $v_g \le K_{SB}\sqrt{(\rho_L - \rho_g)/\rho_g}$ |
| **3. Seção de coalescência / extração de névoa** | Tela metálica (*woven-wire mesh*) ou chicanas (*vane pack*) na saída de gás | Impactação inercial e coalescência de gotículas finas ($10\text{--}100\;\mu\text{m}$) | Remove até $99{,}9\%$ da névoa arrastada; *vane pack* preferido se houver parafina ou sólidos |
| **4. Seção de acumulação e decantação líquida** | Quebra-ondas (*wave breakers*), vertedoura (*weir*) e quebra-vórtice (*vortex breaker*) | Segregação gravitacional bolhas/óleo/água (Lei de Stokes) e selo hidráulico | Tempo de residência $t_{ret}$ ($1\text{--}3\text{ min}$ bifásico; $5\text{--}15\text{ min}$ trifásico); esbeltez típica $L_{ss}/D \approx 3\text{ a }4$ em horizontais |
""",
    review=[
        "Explique do ponto de vista termodinâmico (efeito do gás portador sobre os componentes intermediários $\\text{C}_3\\text{--}\\text{C}_6$) por que a separação em três estágios produz maior volume de óleo de tanque e maior °API do que a separação em estágio único.",
        "Por que o tanque de estocagem atmosférico sempre é contabilizado como o último estágio de separação, e como se aplica a regra de Campbell ($R_p$) para estimar as pressões de um sistema de 3 estágios?",
        "Escreva e explique fisicamente as duas equações que governam o dimensionamento mecânico de um separador: capacidade de gás (Souders–Brown) e capacidade de líquido (tempo de retenção). Qual delas costuma ser o fator limitante em alta pressão e alta RGO?",
        "Compare separadores horizontais e verticais quanto à área de interface gás–líquido, facilidade de remoção de areia, amortecimento de golfadas, uso em FPSOs e espaço ocupado (*footprint*).",
        "O que representa a pressão de convergência ($p_{conv}$) nas cartas GPSA e em que condições operacionais ou composicionais as cartas GPSA não devem substituir uma equação de estado cúbica?",
        "Quais elementos são indispensáveis em uma memória de cálculo auditável de engenharia de facilidades?",
    ],
    extra_refs=[
        "API Spec 12J. *Specification for Oil and Gas Separators*. American Petroleum Institute.",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (§4.3 — Variação de propriedades com a composição e separação; Apêndice E — Fluxogramas de processamento).",
    ],
)

# ==============================================================================
# 09 — DWSIM: Comportamento de Fases e ELV
# ==============================================================================
D["08-dwsim"] = dict(
    abstract=(
        "Estas notas orientam a utilização rigorosa do simulador de processos aberto DWSIM para modelagem termodinâmica "
        "e cálculo de equilíbrio líquido–vapor (ELV) em instalações de produção: configuração de componentes, sistemas "
        "de unidades e pacotes termodinâmicos (Peng–Robinson, SRK, CPA, NRTL), seleção do algoritmo interno de *flash* "
        "(VLE bifásico vs. VLLE trifásico com água livre), construção de envelopes de fases e curvas de pressão de vapor "
        "($n\\text{-C}_4$), estimativa de massa específica de gases comprimidos ($\\text{C}_1$) e validação cruzada "
        "quantitativa frente aos códigos analíticos/numéricos desenvolvidos na Aula 06 (Jansen, 2020, Cap. 2; Stanko, "
        "2022, Cap. 3–4; Guo, Liu & Tan, 2017, Cap. 10)."
    ),
    keywords=[
        "DWSIM", "simulação de processos", "pacote termodinâmico",
        "Peng-Robinson", "envelope de fases", "algoritmos de flash", "auditoria de modelos"
    ],
    sections=[
        (
            "Arquitetura de simuladores de processo e seleção termodinâmica no DWSIM",
            "Simulador de processos",
            "Simuladores sequenciais-modulares de processos (como DWSIM, Aspen HYSYS, Aspen Plus e Aveva PRO/II) acoplam "
            "bancos de dados de propriedades puras, pacotes termodinâmicos de fugacidade/entalpia e modelos de operações "
            "unitárias em um fluxograma (*flowsheet*). O engenheiro não é mero operador de interface: sua principal "
            "responsabilidade é escolher hipóteses termodinâmicas consistentes e auditar fisicamente a solução convergida."
        ),
        (
            "Verificação de propriedades de substâncias puras ($n\\text{-C}_4$ e $\\text{C}_1$)",
            "Propriedades das substâncias puras",
            "Antes de simular um trem completo de processamento primário com dezenas de componentes, valida-se a configuração "
            "do pacote termodinâmico reproduzindo propriedades bem conhecidas de fluidos puros — curva de pressão de vapor, "
            "transição subcrítica/supercrítica e massa específica a alta pressão e baixa temperatura."
        ),
        (
            "Cálculo *flash* multicomponente no DWSIM e validação cruzada com a Aula 06",
            "Equilíbrio de fases Líquido-Vapor",
            "Reprodução no DWSIM do mesmo sistema quaternário ($\\text{C}_1, \\text{C}_5, \\text{C}_{10}, \\text{C}_{16}$ a "
            "$2000\\text{ psia}$ e $100\\ ^\\circ\\text{C}$) codificado manualmente em Julia e Python na [Aula 06](../06-phase-diagram-flash-calcs/index.html), "
            "identificando exatamente a origem física e numérica de eventuais discrepâncias."
        ),
    ],
    notes=[
        (
            "Simulador de processos",
            "callout-note",
            "Fundamentação teórica",
            "Graus de liberdade de uma corrente material em simuladores de processo",
            "Pela regra das fases estendida a sistemas extensivos (com vazão total), uma corrente material de $C$ componentes no "
            "DWSIM fica completamente determinada quando se especificam **$C + 2$ variáveis independentes**: tipicamente as $C - 1$ "
            "frações molares independentes (com $\\sum z_i = 1$), a vazão total (molar, mássica ou volumétrica padrão) e **um par "
            "termodinâmico de estado (`Flash Spec`)**:\n\n"
            "- **`TP` (Temperatura e Pressão)**: especificação padrão de alimentação de separadores e linhas;\n"
            "- **`PH` (Pressão e Entalpia)**: representa expansões isentálpicas ($h_{out} = h_{in}$) em válvulas *choke* e válvulas Joule–Thomson ([Aula 04](../04-nodal-analysis/index.html));\n"
            "- **`PS` (Pressão e Entropia)**: base do cálculo isentrópico ideal em compressores e turboexpansores;\n"
            "- **`PVF` ou `TVF` (Pressão/Temperatura e Fração Vaporizada $V$)**: especificar $V = 0$ calcula exatamente a **pressão/temperatura de bolha** (ou pressão de vapor $p^{vap}$ para substância pura!), enquanto $V = 1$ calcula o **ponto de orvalho**!"
        ),
        (
            "DWSIM",
            "callout-important",
            "Nota de engenharia",
            "Guia de seleção do pacote termodinâmico e do algoritmo de *flash* para O&G",
            "Escolher o pacote termodinâmico errado invalida toda a simulação, por mais refinada que seja a convergência numérica "
            "(**Guo et al., 2017, Cap. 10; Jansen, 2020, Cap. 2**):\n\n"
            "| Sistema / Etapa da Planta de O&G | Pacote Termodinâmico Recomendado no DWSIM | Algoritmo de *Flash* / Cuidado Crítico |\n"
            "|:---|:---|:---|\n"
            "| **Separação óleo–gás (hidrocarbonetos + $\\text{N}_2, \\text{CO}_2, \\text{H}_2\\text{S}$ sem água livre)** | **Peng–Robinson (PR)** ou **SRK** (com *Peneloux Volume Translation* ativado para densidades líquidas) | *Nested Loops (VLE)*; verificar matriz $k_{ij}$ |\n"
            "| **Separadores trifásicos óleo–gás–água livre** | **PR / SRK** (com regras assimétricas/água imiscível) ou **CPA** | **Obrigatório ativar *Nested Loops (3-Phase VLLE)***! Com VLE bifásico simples, a água mistura-se falsamente ao óleo! |\n"
            "| **Desidratação de gás ou injeção anti-hidrato (água + MEG / TEG + gás)** | **CPA (*Cubic-Plus-Association*)** ou modelos $\\gamma$–$\\phi$ (**NRTL / UNIQUAC + PR**) | Captura ligações de hidrogênio polares água–glicol |\n"
            "| **Baixíssima pressão ideal (tanque atmosférico simples de HC pesados)** | PR / SRK (ou Raoult apenas como aproximação didática) | Raoult erra severamente leves supercríticos ($\\text{C}_1, \\text{C}_2$) |"
        ),
        (
            "Pressão de vapor do n-C4",
            "callout-tip",
            "Nota de engenharia",
            "Truque exato no DWSIM para obter $p^{vap}(T)$ sem tentativa e erro",
            "No exemplo ilustrado nos slides, inseriu-se `Temperature = 300 K` e `Pressure = 2.57 bar` (`Flash Spec = TP`). "
            "Atenção a uma propriedade fundamental da regra de fases de Gibbs para componente puro ($F = 1 - 2 + 2 = 1$): se você "
            "especificar `TP` a $300\\text{ K}$ e $2{,}56\\text{ bar}$ ($< p^{vap}$), o DWSIM acusará **100% vapor**; a $2{,}58\\text{ bar}$ "
            "($> p^{vap}$), acusará **100% líquido**! Para que o próprio DWSIM calcule diretamente a pressão de vapor exata a $300\\text{ K}$, "
            "altere `Flash Spec` da corrente de `Temperature and Pressure (TP)` para **`Temperature and Vapor Fraction (TVF)`** com "
            "`T = 300 K` e `Vapor Mole Fraction = 0` (ponto de bolha) ou `0.5`: o simulador resolverá automaticamente $f^L(p) = f^V(p)$ "
            "e reportará a $p^{vap}$ exata do pacote escolhido!"
        ),
        (
            "Massa específica do C1",
            "callout-note",
            "Observação",
            "Interpretação física dos dois estados do metano ($300\\text{ K}/100\\text{ bar}$ vs. $160\\text{ K}/20\\text{ bar}$)",
            "Compare os dois pontos pedidos para o metano ($T_c = 190{,}56\\text{ K}$, $p_c = 45{,}99\\text{ bar}$):\n\n"
            "- **(a) $300\\text{ K}$ e $100\\text{ bar}$**: $T_r = 1{,}57 > 1$ e $p_r = 2{,}17 > 1$ — fluido **supercrítico comprimido** "
            "(condição típica de gasoduto de exportação ou linha de *gas-lift*), onde $Z \\approx 0{,}85 < 1$ aumenta a massa específica "
            "$\\rho = p M / (Z R T)$ cerca de $18\\%$ acima da previsão de gás ideal;\n"
            "- **(b) $160\\text{ K}$ e $20\\text{ bar}$**: $T_r = 0{,}84 < 1$ (abaixo da temperatura crítica! Nessa temperatura, "
            "$p^{vap}(160\\text{ K}) \\approx 15{,}9\\text{ bar} < 20\\text{ bar}$). Portanto, a $20\\text{ bar}$ o metano encontra-se "
            "como **líquido sub-resfriado (GNL pressurizado)**, com massa específica $\\rho_L \\sim 350\\text{ kg/m}^3$ — um teste "
            "rigoroso para verificar se o algoritmo selecionou corretamente a menor raiz $Z_L$ da cúbica!"
        ),
        (
            "Exemplo ELV (flash): resolução",
            "callout-warning",
            "Atenção / Armadilha",
            "Por que seu código da Aula 06 e o DWSIM podem divergir em 0,5% a 5%?",
            "Quando você compara os resultados do seu script em Python/Julia ([Aula 06](../06-phase-diagram-flash-calcs/index.html)) com "
            "o DWSIM neste exemplo quaternário e no [Projeto Computacional 2](../../assignments/projeto-02.html), pequenas diferenças são "
            "esperadas e devem ser **explicadas tecnicamente** no relatório, verificando quatro itens:\n\n"
            "1. **Parâmetros de interação binária ($k_{ij}$)**: o banco de dados ChemSep/DWSIM carrega automaticamente valores não nulos "
            "de $k_{ij}$ entre metano e hidrocarbonetos pesados ($\\text{C}_{10}, \\text{C}_{16}$); abra `Settings > Thermodynamics > Configure` "
            "no pacote PR para inspecionar e igualar a matriz $k_{ij}$ à Tabela 2 do enunciado;\n"
            "2. **Propriedades críticas do banco interno**: pequenas variações na 3ª casa decimal de $T_{c,i}, p_{c,i}, \\omega_i$ e na "
            "função $\\alpha(T, \\omega)$ (PR76 original vs. modificação PR78 para $\\omega > 0{,}49$, como é o caso do $\\text{C}_{10}$ e $\\text{C}_{16}$!);\n"
            "3. **Translação de volume de Peneloux**: se ativada nas configurações avançadas do pacote PR no DWSIM, altera a massa "
            "específica $\\rho_L$ e as vazões volumétricas de líquido sem alterar $V$, $x_i$ e $y_i$;\n"
            "4. **Tolerância de parada**: aperte a tolerância do *flash* do DWSIM ($10^{-6} \\to 10^{-8}$) em testes de precisão."
        ),
    ],
    synthesis=r"""
Antes de aceitar qualquer fluxograma convergido no DWSIM (especialmente na [Aula 09](../09-exercise-phase-diagram-flash/index.html) e no [Projeto Computacional 2](../../assignments/projeto-02.html)), aplique este protocolo de auditoria de engenharia em seis passos:

| Passo de Auditoria | O que Verificar no DWSIM | Falha Comum Evitada |
|:---|:---|:---|
| **1. Unidades & Pressão Absoluta** | Confirmar no *System of Units* se pressões estão em `bar` / `psia` **absolutos** (e não `barg` / `psig`) | Erro de $1{,}013\text{ bar}$ ($14{,}7\text{ psi}$) fatal no último estágio atmosférico! |
| **2. Soma da Composição** | Garantir $\sum z_i = 1{,}000000$ antes de clicar em *Accept Changes* | Normalização automática indesejada após erro de digitação em um componente |
| **3. Matriz de $k_{ij}$ & PR78** | Abrir *Property Package > Configure* e documentar os $k_{ij}$ e a opção *Peneloux Volume Shift* | Comparar modelos com parâmetros físicos distintos sem perceber |
| **4. Fases Ativas no *Flash*** | Checar se há fase aquosa livre (usar VLLE 3-fases se houver $\text{H}_2\text{O}$) ou colapso monofásico ($V=0$ ou $V=1$) | Vaso separador operando fora da região bifásica sem separar nada |
| **5. Balanço de Massa Global** | Conferir $\dot{m}_{\text{entrada}} = \sum \dot{m}_{\text{gases}} + \dot{m}_{\text{óleo tanque}}$ | Reciclos não convergidos ou correntes desconectadas |
| **6. *Sanity Check* Independente** | Confrontar pelo menos um estágio com o código da [Aula 06](../06-phase-diagram-flash-calcs/index.html) ou cartas GPSA da [Aula 07](../07-prod-syst-calc/index.html) | Confundir convergência numérica de caixa-preta com validade física |
""",
    review=[
        "Quais são os graus de liberdade de uma corrente material de $C$ componentes em um simulador de processos e como escolher a especificação (`TP`, `PH`, `PS`, `TVF`) para representar um separador, um *choke* e um ponto de bolha?",
        "Como você configuraria o pacote termodinâmico e o algoritmo de *flash* no DWSIM para simular: (a) uma mistura seca de hidrocarbonetos + $\\text{CO}_2$; (b) um separador trifásico com água livre; e (c) uma torre de desidratação com glicol (TEG/MEG)?",
        "Por que a mistura de metano puro a $160\\text{ K}$ e $20\\text{ bar}$ exige cuidado especial na seleção da raiz da equação de estado em comparação ao ponto a $300\\text{ K}$ e $100\\text{ bar}$?",
        "Liste quatro razões técnicas pelas quais o resultado de um cálculo *flash* com Peng–Robinson no DWSIM pode apresentar pequenas diferenças numéricas em relação ao código escrito na Aula 06.",
        "Por que um erro de $1\\text{ bar}$ entre pressão manométrica (`barg`) e absoluta (`bara`) tem impacto pequeno a $70\\text{ bar}$, mas destrói completamente o cálculo do tanque de estocagem no último estágio?",
        "Elabore um checklist de seis verificações para auditar um modelo de separação multiestágio no DWSIM antes de incluí-lo em um memorial de cálculo.",
    ],
    extra_refs=[
        "Medeiros, D. W. *DWSIM — Open Source Process Simulator: Technical Manual & Documentation*. Disponível em https://dwsim.org/.",
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (Cap. 2 — Equações de estado e cálculo de propriedades de fluidos).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (§3.2 — Incertezas de modelos; Cap. 4 — Modelagem composicional vs. *Black-Oil*).",
    ],
)

# ==============================================================================
# 10 — Exercício: Diagrama de Fases e Flash
# ==============================================================================
D["09-exercise-phase-diagram-flash"] = dict(
    abstract=(
        "Estas notas consolidam, por meio de um estudo de caso integrador (base direta do Projeto Computacional 2 e da "
        "Lista 04), o projeto e a otimização termodinâmica de um trem de separação multiestágio alimentado pela corrente "
        "de chegada do *manifold* (1 kmol/s). Compara-se o cálculo simplificado via equação de Wilson modificada frente "
        "à simulação rigorosa com Peng–Robinson no DWSIM para uma mistura real de 14 componentes ($\\text{N}_2, \\text{CO}_2$ "
        "e $\\text{C}_1\\text{--}\\text{C}_{10}$), detalhando o equacionamento exato das métricas de superfície ($q_{\\bar{o}}$, "
        "$q_{\\bar{g}}$, RGO total e $B_o$), a otimização das pressões intermediárias e o acoplamento sistêmico entre a "
        "pressão do 1º separador, a contrapressão nos poços (Análise Nodal) e o consumo de potência de compressão "
        "(Guo, Liu & Tan, 2017, Cap. 10 e 11; Stanko, 2022, Cap. 2, 4 e Apêndice G; Jansen, 2020, Cap. 2 e 8)."
    ),
    keywords=[
        "trem de separação", "otimização de estágios", "recuperação de líquido",
        "RGO", "fator volume de formação", "Wilson vs. Peng-Robinson",
        "DWSIM", "acoplamento poço-superfície"
    ],
    sections=[
        (
            "Caracterização da corrente do *manifold* e fatores operacionais da separação",
            "Produção de hidrocarbonetos",
            "Na chegada à unidade de produção, o fluido multifásico proveniente do *manifold* reflete a mistura combinada "
            "dos poços produtores. Suas características composicionais, termodinâmicas e hidrodinâmicas (regime de golfadas, "
            "espumas, emulsões, parafinas e contaminantes ácidos) condicionam todo o desempenho do trem de separação "
            "(Guo, Liu & Tan, 2017, Cap. 10)."
        ),
        (
            "Modelagem em cascata: código simplificado (Wilson) versus DWSIM (Peng–Robinson)",
            "Simulação de Produção (Programa fornecido)",
            "Primeiro avalia-se uma mistura ternária sintética ($\\text{C}_1, \\text{C}_3, \\text{C}_{10}$) em 3 estágios "
            "com $K_i$ de Wilson + Rachford–Rice + densidades por Peng–Robinson, permitindo acompanhar analiticamente a "
            "cascata molar de cada estágio antes de passar à composição multicomponente completa."
        ),
        (
            "Estudo paramétrico da mistura de 14 componentes, otimização e integração sistêmica",
            "Composição da linha do manifold (DWSIM)",
            "Aplicação ao fluido de 14 componentes ($1\\text{ kmol/s}$ a $75\\ ^\\circ\\text{C}$ e $65\\text{ bar}$, "
            "investigando o "
            "número de estágios (1 a 4), a otimização de $(p_3, T_3)$ para mínima RGO e a sensibilidade à pressão de "
            "operação do 1º estágio ($80, 50$ e $30\\text{ bar}$)."
        ),
    ],
    notes=[
        (
            "Características da corrente de fluxo",
            "callout-note",
            "Nota de engenharia",
            "Diagnóstico composicional rápido das duas misturas do exercício",
            "Observe a natureza física das duas composições estudadas nesta aula (**Jansen, 2020, §2.4; McCain, 1990**):\n\n"
            "- **Mistura ternária didática ($50\\%\\;\\text{C}_1$, $20\\%\\;\\text{C}_3$, $30\\%\\;\\text{C}_{10}$)**: o propano ($\\text{C}_3$) "
            "atua como **componente-chave intermediário (*swing component*)** — ele é leve o suficiente para escapar para o gás se a "
            "despressurização for brusca, mas pesado o suficiente para ser retido no óleo de tanque ($\\text{C}_{10}$) se o escalonamento "
            "de pressões for bem projetado!\n"
            "- **Mistura de 14 componentes ($42{,}9\\%\\;\\text{C}_1$, $\\sim 13{,}3\\%\\;\\text{C}_2\\text{--}\\text{C}_6$, $43{,}3\\%\\;\\text{C}_7\\text{--}\\text{C}_{10}$, "
            "mais $\\text{N}_2$ e $\\text{CO}_2$)**: representa um **óleo leve rico em intermediários** ($\\text{C}_7\\text{+}$ acima de $43\\%$ "
            "molar garante forte fase líquida, enquanto a fração $\\text{C}_3\\text{--}\\text{C}_6$ responde diretamente à otimização dos "
            "estágios de separação)."
        ),
        (
            "Fatores que afetam a separação",
            "callout-warning",
            "Atenção / Armadilha",
            "Fenômenos não ideais de garantia de escoamento dentro dos separadores",
            "O cálculo *flash* assume **equilíbrio termodinâmico instantâneo e separação mecânica perfeita** ($100\\%$ de eficiência "
            "física entre gás e líquido). Em campo (**Stanko, 2022, Cap. 7; Guo et al., 2017, §10.2**), quatro perturbações violam essa "
            "hipótese ideal e exigem margens de projeto:\n\n"
            "1. **Golfadas (*slugging* hidrodinâmico ou severo de *riser*)**: ondas intermitentes de líquido inundam o vaso, reduzindo a "
            "área livre de gás e provocando arraste de líquido (*carryover*) para os compressores;\n"
            "2. **Espumas (*foaming*)**: bolhas estabilizadas por asfaltenos/resinas reduzem drasticamente a capacidade efetiva de gás e "
            "enganam sensores de nível por flutuador (exigindo injeção de antiespumante siliconado e maior tempo de retenção);\n"
            "3. **Emulsões estáveis água-em-óleo**: exigem aquecimento, desemulsificante químico a montante do *choke*/*manifold* e campo "
            "eletrostático a jusante;\n"
            "4. **Deposição de parafinas, incrustações (*scale*) e areia**: entopem extratores de névoa tipo *wire-mesh*, chicanas e "
            "válvulas de descarga `LV`."
        ),
        (
            "Simulação de Produção no DWSIM",
            "callout-important",
            "Fundamentação teórica",
            "Por que a equação de Wilson diverge de Peng–Robinson em altas pressões?",
            "No programa simplificado, as constantes de equilíbrio são estimadas pela correlação de Wilson "
            "$K_i = (p_{c,i}/p)\\exp[5{,}373(1+\\omega_i)(1 - T_{c,i}/T)]$, que assume comportamento ideal independentemente do meio "
            "solvente. A $50\\text{--}80\\text{ bar}$ (1º estágio), a fase vapor densa dissolve mais pesados do que um gás ideal ($\\phi_i^V < 1$ "
            "para pesados) e a fase líquida rica em metano afasta-se fortemente da lei de Raoult: Wilson **não captura a convergência "
            "$K_i \\to 1$** em alta pressão, errando significativamente a partição do metano e do propano no separador HP! No tanque "
            "atmosférico ($1{,}01325\\text{ bar}$), onde $\\phi_i^V \\approx 1$, ambos os modelos aproximam-se muito mais. Explicar essa "
            "diferença física é ponto central da avaliação desta aula e do [Projeto Computacional 2](../../assignments/projeto-02.html)."
        ),
        (
            "Requerido",
            "callout-important",
            "Nota de engenharia",
            "Formulário completo da cascata molar para $q_{\\bar{o}}$, $q_{\\bar{g}}$, RGO e $B_o$",
            "Seja $\\dot{n}_0 = 1\\text{ kmol/s} = 86\\,400\\text{ kmol/d}$ ($8{,}64\\times 10^7\\text{ mol/d}$) a vazão molar de alimentação "
            "do 1º estágio. Em um trem de $N_{est}$ estágios em cascata sem reciclo de condensado, **apenas a corrente líquida $\\dot{n}_{L,k}$ "
            "do estágio $k$ alimenta o estágio $k+1$** ($z_{i,k+1} = x_{i,k}$):\n\n"
            "$$\\dot{n}_{L,k} = \\dot{n}_{L,k-1}\\,(1 - V_k), \\qquad \\dot{n}_{V,k} = \\dot{n}_{L,k-1}\\,V_k \\qquad (k = 1,\\dots,N_{est};\\; \\dot{n}_{L,0} = \\dot{n}_0)$$\n\n"
            "Ao final do último estágio (tanque em condições-padrão $p_{sc} = 1{,}01325\\text{ bar}, T_{sc} = 15{,}66\\ ^\\circ\\text{C} = 288{,}81\\text{ K}$):\n\n"
            "1. **Fração molar global recuperada como óleo estabilizado**: $\\eta_{L,\\text{molar}} = \\dfrac{\\dot{n}_{L,N_{est}}}{\\dot{n}_0} = \\prod_{k=1}^{N_{est}} (1 - V_k)$;\n"
            "2. **Vazão volumétrica de óleo de superfície ($q_{\\bar{o}}$)**: com a massa molar média do óleo de tanque $M_{o,st} = \\sum_i x_{i,N_{est}} M_i$ "
            "[$\\text{kg/kmol}$] e sua massa específica $\\rho_{o,st}$ [$\\text{kg/m}^3$] calculada por Peng–Robinson em $(p_{sc}, T_{sc})$:\n"
            "   $$q_{\\bar{o}}\\;[\\text{Sm}^3/\\text{d}] = \\frac{86\\,400 \\cdot \\dot{n}_{L,N_{est}}\\;[\\text{kmol/s}] \\cdot M_{o,st}\\;[\\text{kg/kmol}]}{\\rho_{o,st}\\;[\\text{kg/m}^3]} = \\frac{86\\,400\\,\\dot{n}_{L,N_{est}}\\,Z_{L,st}\\,R\\,T_{sc}}{p_{sc}}$$\n"
            "3. **Vazão volumétrica total de gás produzido ($q_{\\bar{g}}$)**: somando os mols de gás liberados em **todos** os estágios, "
            "$\\dot{n}_{V,\\text{tot}} = \\sum_{k=1}^{N_{est}} \\dot{n}_{V,k} = \\dot{n}_0 - \\dot{n}_{L,N_{est}}$, e convertendo para volume "
            "nas condições-padrão ($Z_{g,sc} \\approx 1$ ou calculado por PR para a mistura gasosa combinada $y_{i,\\text{tot}} = \\sum_k \\dot{n}_{V,k} y_{i,k} / \\dot{n}_{V,\\text{tot}}$):\n"
            "   $$q_{\\bar{g}}\\;[\\text{Sm}^3/\\text{d}] = \\frac{86\\,400 \\cdot \\dot{n}_{V,\\text{tot}}\\;[\\text{kmol/s}] \\cdot Z_{g,sc}\\,R\\,T_{sc}}{p_{sc}}$$\n"
            "4. **Razão Gás–Óleo de produção (RGO total)**:\n"
            "   $$\\mathrm{RGO}\\;[\\text{Sm}^3/\\text{Sm}^3] = \\frac{q_{\\bar{g}}}{q_{\\bar{o}}}$$\n"
            "5. **Fator volume de formação do óleo ($B_o$)** (referido à corrente líquida na entrada ou condição de reservatório $V_{L,\\text{in}}$): "
            "$B_o = \\dot{V}_{L,\\text{in}} / q_{\\bar{o}}$ (**Stanko, 2022, §4.1 e Apêndice G**)."
        ),
        (
            "Resumo",
            "callout-warning",
            "Nota de engenharia",
            "Visão sistêmica integrada: por que não podemos escolher $p_1$ olhando só para a recuperação de líquido?",
            "Na análise de sensibilidade final do exercício ($p_1 = 80, 50\\text{ e }30\\text{ bar}$), você observará como a pressão do "
            "separador de 1º estágio afeta a recuperação termodinâmica de líquido. Porém, como engenheiro de produção integrado, "
            "**jamais otimize $p_1$ isoladamente da rede a montante e da compressão a jusante**:\n\n"
            "- **Efeito a montante (Poços e Análise Nodal — [Aula 04](../04-nodal-analysis/index.html))**: elevar $p_1$ de $30\\text{ bar}$ "
            "para $80\\text{ bar}$ impõe $+50\\text{ bar}$ de contrapressão na saída das *flowlines*, o que encurta drasticamente a "
            "duração do *plateau* dos poços (ou exige bombas/elevação artificial mais potentes)!\n"
            "- **Efeito no próprio vaso (Dimensionamento — [Aula 07](../07-prod-syst-calc/index.html))**: baixar $p_1$ de $80\\text{ bar}$ "
            "para $30\\text{ bar}$ reduz $\\rho_g$ em $\\sim 2{,}7\\times$, aumentando a vazão volumétrica in-situ e a velocidade do gás — "
            "exigindo um separador HP de diâmetro muito maior pela equação de Souders–Brown;\n"
            "- **Efeito a jusante (Compressão de Exportação/*Gas-Lift*)**: se o gasoduto de exportação opera a $200\\text{ bar}$, baixar a "
            "sucção do compressor principal de $80\\text{ bar}$ ($r_p = 2{,}5$) para $30\\text{ bar}$ ($r_p = 6{,}7$) multiplica o número "
            "de estágios e o consumo de potência elétrica/turbina de compressão ($W_{\\text{comp}} \\propto \\ln(p_{desc}/p_{suc})$)!\n\n"
            "O ponto ótimo de projeto da UEP é aquele que maximiza o valor econômico global do sistema **Reservatório $\\to$ Poço $\\to$ "
            "Rede $\\to$ Separação $\\to$ Compressão** respeitando todas as restrições operacionais."
        ),
    ],
    synthesis=r"""
A tabela abaixo sintetiza as respostas qualitativas esperadas na análise paramétrica deste exercício integrador e do [Projeto Computacional 2](../../assignments/projeto-02.html), servindo como guia de verificação física dos seus resultados numéricos:

| Variável Manipulada | Efeito sobre Vazão de Óleo Estabilizado ($q_{\bar{o}}$) e °API | Efeito sobre RGO Total e $B_o$ | Impacto Integrado nos Demais Subsistemas da UEP |
|:---|:---|:---|:---|
| **Aumento de 1 $\to$ 2 $\to$ 3 estágios** | **Cresce significativamente** de $1 \to 2 \to 3$ (retém $\text{C}_3\text{--}\text{C}_6$); ganho marginal pequeno de $3 \to 4$ | **RGO diminui** e **$B_o$ diminui** até estabilizar em 3–4 estágios | Aumenta CAPEX/espaço de vasos e malhas de controle ([Aula 05](../05-flow-diagram-system/index.html)), mas reduz potência total de recompressão |
| **Otimização de $p_2, p_3$ intermediárias** | Apresenta **máximo interior** bem definido próximo (mas não idêntico) à razão geométrica $R_p$ | Apresenta **mínimo interior** de RGO correspondente ao máximo de líquido | Define as pressões de sucção dos estágios *booster* (VRU / compressor MP) |
| **Redução das temperaturas dos separadores ($T_k \downarrow$)** | Aumenta a retenção de leves/intermediários no líquido dos separadores, mas atenção ao *flash* final no tanque! | Reduz RGO nos estágios quentes, porém leves excessivos podem vaporizar no tanque se RVP estourar | Resfriamento exige trocadores/utilidades; temperaturas muito baixas sob alta pressão agravam risco de **hidratos** e **parafinas** e dificultam quebra de **emulsão água–óleo** |
| **Redução da pressão do 1º estágio ($p_1: 80 \to 30\text{ bar}$)** | Altera o ponto inicial da cascata no envelope de fases (avaliar curva específica do fluido) | Altera partição de gás entre 1º estágio (HP) e estágios seguintes | **Ganha vazão nos poços** (menor contrapressão nodal na [Aula 04](../04-nodal-analysis/index.html)), mas **encarece separador HP** (Souders–Brown) e **eleva fortemente a potência de compressão** |
""",
    review=[
        "Explique passo a passo como converter os resultados molares ($V_k, x_{i,k}, y_{i,k}$) de um trem de três *flashes* em cascata nas grandezas de engenharia de superfície: $q_{\\bar{o}}$ [$\\text{Sm}^3/\\text{d}$], $q_{\\bar{g}}$ [$\\text{Sm}^3/\\text{d}$], RGO [$\\text{Sm}^3/\\text{Sm}^3$] e $B_o$.",
        "Por que a otimização da pressão de um estágio intermediário ($p_2$ ou $p_3$) exibe um mínimo interior para a RGO total (e máximo para $q_{\\bar{o}}$), tanto para pressões muito próximas do estágio anterior quanto muito próximas do tanque?",
        "Compare fisicamente as previsões da equação empírica de Wilson com as da EOS de Peng–Robinson a $65\\text{ bar}$ no 1º separador, explicando qual componente da mistura ternária ($\\text{C}_1, \\text{C}_3, \\text{C}_{10}$) é mais sensível.",
        "Discuta o acoplamento integrado entre a escolha da pressão do 1º estágio ($p_1$), a curva de energia requerida na Análise Nodal dos poços (Aula 04), o diâmetro do separador HP (Aula 07) e a potência do sistema de compressão de gás.",
        "Por que reduzir excessivamente a temperatura de um separador trifásico pode prejudicar o tratamento de óleo e água mesmo quando favorece a condensação termodinâmica de hidrocarbonetos leves?",
        "Se a alimentação do *manifold* mudar de um óleo leve para um gás condensado rico, o que muda na proporção entre as cargas de gás e líquido dos separadores e qual critério (Souders–Brown ou tempo de retenção) passa a dominar o dimensionamento?",
    ],
    extra_refs=[
        "Guo, B.; Liu, X.; Tan, X. *Petroleum Production Engineering*. 2nd ed., Elsevier, 2017 (Cap. 10 — *Separation Systems*, pp. 262–293; Cap. 11 — *Transportation Systems: Pumps and Compressors*).",
        "Jansen, J.-D. *Nodal Analysis of Oil and Gas Production Systems*. SPE Textbook Series, Vol. 20, 2020 (Cap. 2 — Comportamento de fases; Cap. 8 — Desempenho integrado do sistema).",
        "Stanko, M. *Petroleum Production Systems — Compendium* (TPG4230 / TPG4245). NTNU, Trondheim, v. 1.7.3, 2022 (Cap. 4 — Propriedades de fluidos e variação com separação; Cap. 7 — Garantia de escoamento, espumas e emulsões; Apêndice G — Expressão da RGO de campo).",
    ],
)
