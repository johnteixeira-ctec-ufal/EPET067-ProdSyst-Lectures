#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera lectures/*.qmd, assignments/*.qmd e páginas de índice (index.qmd, lectures/index.qmd,
slides/index.qmd, assignments/index.qmd) com associações cruzadas completas."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from course_catalog import LECTURES, LECTURE_BY_ID, ASSIGNMENTS
from manuscript_data import D

ROOT = Path(__file__).resolve().parent.parent

outl = {}
for line in (ROOT / "tools" / "_outline.tsv").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    k, v = line.split("\t")
    items = [h for h in dict.fromkeys(v.split(" | ")) if not h.lower().startswith("material complementar")]
    outl[k] = items[1:]  # remove o título da capa

(ROOT / "lectures").mkdir(exist_ok=True)
(ROOT / "assignments").mkdir(exist_ok=True)


def fmt_hw_inline(lec: dict, prefix: str) -> str:
    parts = [f"[📝 {ASSIGNMENTS[a]['title']}]({prefix}assignments/{a}.qmd)" for a in lec["lists"]]
    parts += [f"[📄 {ASSIGNMENTS[a]['title']}]({prefix}assignments/{a}.qmd)" for a in lec["review_lists"]]
    return " · ".join(parts) if parts else "—"


def rebase_ms_links(text: str, sid: str) -> str:
    """Converte links relativos escritos para `lectures/<sid>/index.qmd`
    para o nível de `lectures/<sid>.qmd` (um nível acima)."""
    import re
    def repl(m):
        label, url = m.group(1), m.group(2)
        if url.startswith("../../"):
            return f"[{label}](../{url[6:]})"
        if url.startswith("../"):
            return f"[{label}]({url[3:]})"
        if url.startswith("index.html"):
            return f"[{label}]({sid}/{url})"
        return m.group(0)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, text)


# ------------------------------------------------------------------------------
# 1. Páginas individuais das aulas: lectures/<sid>.qmd
# ------------------------------------------------------------------------------
for idx, lec in enumerate(LECTURES):
    sid = lec["id"]
    num = lec["num"]
    title = lec["title"]
    sub = lec["subtitle"]
    d = D[sid]

    # Seções do Manuscrito com deep-links diretos
    sec_lines = []
    for si, (sec_title, _, sec_intro) in enumerate(d["sections"], 1):
        first_sentence = rebase_ms_links(sec_intro.split(". ")[0].rstrip(".") + ".", sid)
        sec_lines.append(f"{si}. [**{sec_title}**]({sid}/index.html#sec-{si}) — {first_sentence}")
    sec_lines.append(
        f"{len(d['sections']) + 1}. [**Síntese de Engenharia e Integração Sistêmica**]({sid}/index.html#sec-sintese) — "
        "Quadros comparativos, critérios de validade e visão integrada do sistema."
    )
    sec_lines.append(
        f"{len(d['sections']) + 2}. [**Perguntas de Revisão & Referências**]({sid}/index.html#sec-revisao) — "
        f"{len(d['review'])} questões conceituais/aplicadas e bibliografia comentada."
    )
    manuscript_toc = "\n".join(sec_lines)

    # Roteiro dos slides
    slide_items = "\n".join(f"{i}. {h}" for i, h in enumerate(outl.get(sid, [])[:65], 1))

    # Homework / listas
    hw_blocks = []
    for a in lec["lists"]:
        info = ASSIGNMENTS[a]
        hw_blocks.append(
            f"- [📝 **{info['title']}** — {info['subtitle']}](../assignments/{a}.qmd) "
            f"([📄 PDF](../assignments/{info['pdf']}){{target=\"_blank\"}})"
        )
    for a in lec["review_lists"]:
        info = ASSIGNMENTS[a]
        hw_blocks.append(
            f"- [📄 **{info['title']}** — {info['subtitle']}](../assignments/{a}.qmd) "
            f"([📄 PDF com soluções](../assignments/{info['pdf']}){{target=\"_blank\"}})"
        )
    hw_md = "\n".join(hw_blocks) if hw_blocks else "*Sem lista obrigatória específica associada diretamente a esta aula introdutória.*"

    # Conexões temáticas com outras aulas
    rel_lines = []
    for rsid in lec["related"]:
        rlec = LECTURE_BY_ID[rsid]
        rel_lines.append(
            f"- **Aula {rlec['num']} — {rlec['title']}**: "
            f"[📋 Página da Aula]({rsid}.qmd) · "
            f"[📖 Manuscrito]({rsid}/index.html) · "
            f"[🎞️ Slides](../slides/{rsid}.qmd)"
        )
    rel_md = "\n".join(rel_lines)

    prev_lec = LECTURES[idx - 1] if idx > 0 else None
    next_lec = LECTURES[idx + 1] if idx + 1 < len(LECTURES) else None
    seq_lines = []
    if prev_lec:
        seq_lines.append(
            f"⬅️ **Aula Anterior ({prev_lec['num']})**: [{prev_lec['title']}]({prev_lec['id']}.qmd) "
            f"([📖 Manuscrito]({prev_lec['id']}/index.html) · [🎞️ Slides](../slides/{prev_lec['id']}.qmd))"
        )
    if next_lec:
        seq_lines.append(
            f"➡️ **Próxima Aula ({next_lec['num']})**: [{next_lec['title']}]({next_lec['id']}.qmd) "
            f"([📖 Manuscrito]({next_lec['id']}/index.html) · [🎞️ Slides](../slides/{next_lec['id']}.qmd))"
        )
    seq_md = "  \n".join(seq_lines)

    quick_hw = fmt_hw_inline(lec, "../")
    quick_hw_part = f" · {quick_hw}" if quick_hw != "—" else ""

    (ROOT / "lectures" / f"{sid}.qmd").write_text(
        f'''---
title: "{num} · {title}"
subtitle: "{sub}"
lang: pt-BR
---

::: {{.callout-note appearance="simple"}}
**Acesso rápido do módulo {num}:** [📖 **Notas de Aula (Manuscript)**]({sid}/index.html) · [🎞️ **Slides (RevealJS)**](../slides/{sid}.qmd) · [⬇️ **Slides (PDF)**](../slides/pdf/{sid}.pdf){{target="_blank"}}{quick_hw_part}
:::

## Resumo da aula

{d["abstract"]}

## Material didático integrado

- 📖 [**Ler Notas de Aula Expandidas (Manuscript)**]({sid}/index.html) — texto completo com observações de engenharia, formulações detalhadas, tabelas de síntese e perguntas de revisão.
- 🎞️ [**Abrir Apresentação Interativa em Tela Cheia (Slides RevealJS)**](../slides/{sid}.qmd)
- ⬇️ [**Baixar Apresentação Original em PDF**](../slides/pdf/{sid}.pdf){{target="_blank"}}

### Pré-visualização dos slides (RevealJS)

```{{=html}}
<div class="slide-deck-container">
  <iframe src="../slides/{sid}.html" title="Slides {num} — {title}" loading="lazy" allowfullscreen></iframe>
</div>
```

## Estrutura das Notas de Aula (*Manuscript*)

Acesse diretamente cada seção do [manuscrito expandido da Aula {num}]({sid}/index.html):

{manuscript_toc}

## Roteiro dos slides

{slide_items}

## Listas de exercícios e projetos associados (*Homework*)

::: {{.callout-important}}
## Atividades práticas relacionadas à Aula {num}
{hw_md}
:::

## Conexões na disciplina

{rel_md}

::: {{.callout-tip appearance="simple"}}
{seq_md}
:::
''',
        encoding="utf-8",
    )

# ------------------------------------------------------------------------------
# 2. Página inicial do curso: index.qmd
# ------------------------------------------------------------------------------
home_rows = "\n".join(
    f"| **{lec['num']}** | {lec['title']} | "
    f"[🎞️ Slides](slides/{lec['id']}.qmd) · [⬇️ PDF](slides/pdf/{lec['id']}.pdf){{target=\"_blank\"}} | "
    f"[📋 Página](lectures/{lec['id']}.qmd) · [📖 Manuscrito](lectures/{lec['id']}/index.html) | "
    f"{fmt_hw_inline(lec, '')} |"
    for lec in LECTURES
)

(ROOT / "index.qmd").write_text(
    f'''---
title: "EPET-067 — Instalações de Produção Petrolíferas"
subtitle: "Engenharia de Petróleo · CTEC · UFAL"
lang: pt-BR
---

Portal integrado da disciplina **EPET-067 — Instalações de Produção Petrolíferas (Sistemas de Produção)** do curso de Engenharia de Petróleo da UFAL: ementa, apresentações interativas em **Slides (RevealJS)**, **Páginas de Aula** com roteiro, **Notas de Aula Expandidas (*Manuscript*)** fundamentadas na literatura clássica de engenharia de produção e **Listas de Exercícios / Projetos Computacionais** (*Homework*).

```{{=html}}
<div class="course-meta-grid">
  <div class="course-meta-card">
    <strong>📋 Programa</strong>
    <a href="syllabus/index.html">Ementa, critérios de avaliação e bibliografia</a>
  </div>
  <div class="course-meta-card">
    <strong>🎞️ Apresentações</strong>
    <a href="slides/index.html">11 conjuntos de Slides RevealJS + PDF</a>
  </div>
  <div class="course-meta-card">
    <strong>📖 Notas de Aula</strong>
    <a href="lectures/index.html">11 Páginas de Aula + Manuscripts</a>
  </div>
  <div class="course-meta-card">
    <strong>📝 Atividades</strong>
    <a href="assignments/index.html">Listas AB1/AB2, Projetos e Listas de Revisão</a>
  </div>
</div>
```

## Matriz Integrada: Aulas, Slides, Manuscritos e Listas

Cada tópico abaixo possui associação cruzada direta entre sua apresentação **RevealJS**, a **Página da Aula**, o **Manuscrito expandido** (*Manuscript*) e as respectivas **Listas e Projetos**:

| Aula | Tópico | Slides (RevealJS & PDF) | Lectures (Página & Manuscrito) | Listas & Projetos (*Homework*) |
|:----:|:-------|:-----------------------:|:------------------------------:|:------------------------------:|
{home_rows}

Consulte também a [Ementa & Políticas da Disciplina](syllabus/index.qmd), o índice completo de [Slides](slides/index.qmd), o índice de [Lectures (Aulas e Manuscritos)](lectures/index.qmd), as [Listas de Exercícios & Projetos](assignments/index.qmd) e as [Ferramentas Computacionais & Recursos](resources/index.qmd).
''',
    encoding="utf-8",
)

# ------------------------------------------------------------------------------
# 3. Índice de Lectures: lectures/index.qmd
# ------------------------------------------------------------------------------
rows_lectures = "\n".join(
    f"| **{lec['num']}** | {lec['title']} | "
    f"[📋 Aula {lec['num']}]({lec['id']}.qmd) | "
    f"[📖 Manuscrito {lec['num']}]({lec['id']}/index.html) | "
    f"[🎞️ Slides {lec['num']}](../slides/{lec['id']}.qmd) · [⬇️ PDF](../slides/pdf/{lec['id']}.pdf){{target=\"_blank\"}} | "
    f"{fmt_hw_inline(lec, '../')} |"
    for lec in LECTURES
)

(ROOT / "lectures" / "index.qmd").write_text(
    f'''---
title: "Lectures — Páginas de Aula e Notas Expandidas"
lang: pt-BR
listing:
  contents:
    - "*.qmd"
    - "!index.qmd"
  type: table
  sort: "filename"
  fields: [title, subtitle]
---

Cada módulo da disciplina articula quatro recursos interligados:

1. **Página da Aula (`📋 Aula`)** — visão geral do módulo, pré-visualização embutida dos slides, índice clicável por seção do manuscrito, roteiro e conexões temáticas;
2. **Manuscrito da Aula (`📖 Manuscrito` — *Manuscript*)** — notas de aula completas em texto corrido com fundamentação teórica, notas de engenharia, alertas de campo, tabelas de síntese sistêmica e perguntas de revisão;
3. **Apresentação (`🎞️ Slides` — *RevealJS* e PDF)** — slides interativos utilizados em sala;
4. **Atividades (`📝 Listas / Projetos`)** — listas avaliativas (AB1/AB2), projetos computacionais e listas de revisão associadas.

## Matriz de Acesso Direto e Associações Cruzadas

| Aula | Tópico | Página da Aula | Notas de Aula (*Manuscript*) | Slides (RevealJS & PDF) | Listas & Projetos |
|:----:|:-------|:--------------:|:----------------------------:|:-----------------------:|:-----------------:|
{rows_lectures}

## Catálogo das Páginas dos Módulos
''',
    encoding="utf-8",
)

# ------------------------------------------------------------------------------
# 4. Índice de Slides: slides/index.qmd
# ------------------------------------------------------------------------------
rows_slides = "\n".join(
    f"| **{lec['num']}** | [{lec['num']} · {lec['title']}]({lec['id']}.qmd) ([⬇️ PDF](pdf/{lec['id']}.pdf){{target=\"_blank\"}}) | "
    f"[📖 Manuscrito {lec['num']}](../lectures/{lec['id']}/index.html) | "
    f"[📋 Aula {lec['num']}](../lectures/{lec['id']}.qmd) | "
    f"{fmt_hw_inline(lec, '../')} |"
    for lec in LECTURES
)

(ROOT / "slides" / "index.qmd").write_text(
    f'''---
title: "Slides (RevealJS)"
lang: pt-BR
listing:
  contents:
    - "0*.qmd"
    - "1*.qmd"
  type: table
  sort: "filename"
  fields: [title, subtitle]
---

Apresentações interativas em **RevealJS**, convertidas e aprimoradas a partir dos slides da disciplina, com links diretos no rodapé e no slide final de cada apresentação para a respectiva **Página da Aula**, **Notas de Aula (*Manuscript*)** e **Listas de Exercícios**.

::: {{.callout-tip}}
## Atalhos úteis durante a apresentação RevealJS
- `F`: tela cheia · `O` ou `Esc`: visão panorâmica dos slides · `C`: quadro-negro (*chalkboard*) · `B`: caneta de anotações · `S`: modo apresentador
- Adicione `?print-pdf` ao final da URL da apresentação e use `Ctrl+P` no navegador para impressão, ou baixe diretamente os PDFs na coluna abaixo.
:::

## Associação Cruzada: Slides, Manuscritos, Páginas de Aula e Listas

| Aula | Apresentação (RevealJS & PDF) | Notas de Aula (*Manuscript*) | Página da Aula | Listas & Projetos (*Homework*) |
|:----:|:------------------------------|:----------------------------:|:--------------:|:------------------------------:|
{rows_slides}

## Catálogo de Apresentações
''',
    encoding="utf-8",
)

# ------------------------------------------------------------------------------
# 5. Índice e páginas individuais de Assignments: assignments/*.qmd
# ------------------------------------------------------------------------------
def lectures_for_assignment(aid: str):
    return [lec for lec in LECTURES if aid in lec["lists"] or aid in lec["review_lists"]]


assign_order = [
    "lista-01", "projeto-01",
    "lista-02", "lista-03", "lista-04", "projeto-02",
    "revisao-a", "revisao-b",
]

rows_assign = []
for aid in assign_order:
    info = ASSIGNMENTS[aid]
    rel_lecs = lectures_for_assignment(aid)
    aula_links = " · ".join(f"[📋 {l['num']}](../lectures/{l['id']}.qmd)" for l in rel_lecs)
    ms_links = " · ".join(f"[📖 {l['num']}](../lectures/{l['id']}/index.html)" for l in rel_lecs)
    sl_links = " · ".join(f"[🎞️ {l['num']}](../slides/{l['id']}.qmd)" for l in rel_lecs)
    rows_assign.append(
        f"| **{info['unit']}** | [{info['title']}]({aid}.qmd) ([📄 PDF]({info['pdf']}){{target=\"_blank\"}}) | "
        f"{aula_links} | {ms_links} | {sl_links} |"
    )
rows_assign_md = "\n".join(rows_assign)

(ROOT / "assignments" / "index.qmd").write_text(
    f'''---
title: "Listas de Exercícios, Projetos & Revisão"
lang: pt-BR
listing:
  contents:
    - "*.qmd"
    - "!index.qmd"
  type: table
  sort: "filename"
  fields: [title, subtitle]
---

Atividades práticas da disciplina organizadas por bloco avaliativo (**AB1**: Lista 01 e Projeto Computacional 1; **AB2**: Listas 02–04 e Projeto Computacional 2) e **Listas de Revisão Niveladora** (com soluções comentadas). Entregue memoriais de cálculo e códigos-fonte reprodutíveis conforme as diretrizes da [Ementa](../syllabus/index.qmd), via Moodle.

## Matriz de Associação com Aulas, Manuscritos e Slides

| Etapa | Atividade & Enunciado | Páginas das Aulas | Notas de Aula (*Manuscripts*) | Slides (RevealJS) |
|:-----:|:----------------------|:-----------------:|:-----------------------------:|:-----------------:|
{rows_assign_md}

## Catálogo de Listas e Projetos
''',
    encoding="utf-8",
)

for aid, info in ASSIGNMENTS.items():
    rel_lecs = lectures_for_assignment(aid)
    table_rows = "\n".join(
        f"| **{l['num']}** | {l['title']} | "
        f"[📋 Página da Aula {l['num']}](../lectures/{l['id']}.qmd) | "
        f"[📖 Manuscrito {l['num']}](../lectures/{l['id']}/index.html) | "
        f"[🎞️ Slides {l['num']}](../slides/{l['id']}.qmd) · [⬇️ PDF](../slides/pdf/{l['id']}.pdf){{target=\"_blank\"}} |"
        for l in rel_lecs
    )
    btn_label = "📄 Baixar lista com soluções (PDF)" if info["unit"] == "Revisão" else "📄 Baixar enunciado (PDF)"

    (ROOT / "assignments" / f"{aid}.qmd").write_text(
        f'''---
title: "{info['title']}"
subtitle: "{info['subtitle']}"
lang: pt-BR
---

**Bloco / Etapa:** `{info['unit']}`

{info['summary']}

[{btn_label}]({info['pdf']}){{.btn .btn-primary target="_blank"}}

## Aulas, Manuscritos e Slides Relacionados

Utilize os recursos abaixo para consultar a teoria, as notas de engenharia expandidas e os exemplos resolvidos necessários para esta atividade:

| Aula | Tópico | Página da Aula | Notas de Aula (*Manuscript*) | Slides (RevealJS & PDF) |
|:----:|:-------|:--------------:|:----------------------------:|:-----------------------:|
{table_rows}

::: {{.callout-note appearance="simple"}}
**Navegação rápida:** [📝 Todas as Listas e Projetos](index.qmd) · [📖 Índice de Aulas](../lectures/index.qmd) · [🎞️ Índice de Slides](../slides/index.qmd) · [🏠 Início do Curso](../index.qmd)
:::
''',
        encoding="utf-8",
    )

print("Páginas e índices gerados com sucesso!")
