#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera os Manuscripts (lectures/<id>/index.qmd) a partir dos slides RevealJS
(slides/<id>.qmd), do catálogo central (tools/course_catalog.py) e do conteúdo técnico
expandido (tools/manuscript_data.py)."""
import re, shutil, sys, urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from course_catalog import LECTURES, LECTURE_BY_ID, ASSIGNMENTS
from manuscript_data import D

ROOT = Path(__file__).resolve().parent.parent

MODEL_YML = """project:
  type: manuscript
  resources:
    - "img/**"

manuscript:
  article: index.qmd

format:
  html:
    theme: cosmo
    toc: true
    toc-depth: 3
    number-sections: true
    html-math-method: katex
    code-copy: true
    comments: false

lang: pt-BR

execute:
  enabled: false
"""

TAG = re.compile(r"<[^>]+>")


def clean_title(t: str) -> str:
    t = re.sub(r"\{\.unnumbered\}", "", t)
    return re.sub(r"\s+", " ", TAG.sub("", t)).strip()


def parse_slides(path: Path):
    txt = path.read_text(encoding="utf-8")
    txt = re.sub(r"\A---\n.*?\n---\n", "", txt, count=1, flags=re.S)
    slides, cur, fence = [], None, False
    for line in txt.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            cur = [clean_title(line[3:]), []]
            slides.append(cur)
        elif cur is not None:
            if not fence and line.strip() == "---":
                continue
            cur[1].append(line)
    return [(t, "\n".join(b).strip("\n")) for t, b in slides]


def merge_same(slides):
    out = []
    for t, b in slides:
        if out and out[-1][0] == t:
            out[-1] = (t, out[-1][1] + "\n\n" + b)
        else:
            out.append((t, b))
    return out


def callout(style: str, kind: str, title: str, text: str) -> str:
    return f'::: {{.{style} title="{kind}: {title}"}}\n{text}\n:::\n'


def process_body(body: str, title: str, sid: str) -> str:
    out, fence = [], False
    for l in body.split("\n"):
        if l.lstrip().startswith("```"):
            fence = not fence
        if not fence and (l.strip().startswith("::: {.small") or l.strip() == ":::"):
            continue
        if not fence and l.startswith("### "):
            l = "### " + clean_title(l[4:])
        out.append(l)
    body = "\n".join(out)

    def img(m):
        url = m.group(2)
        if url.startswith(("http://", "https://")):
            return f'![{clean_title(title)}]({url}){{fig-align="center" width="70%"}}'
        name = urllib.parse.unquote(Path(url).name)
        src = ROOT / "images" / name
        dst = ROOT / "lectures" / sid / "img"
        dst.mkdir(parents=True, exist_ok=True)
        if src.exists():
            shutil.copy2(src, dst / name)
        else:
            print("  [!] imagem não encontrada:", name)
        return f'![{clean_title(title)}](img/{urllib.parse.quote(name)}){{fig-align="center" width="70%"}}'

    body = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)(\{[^}]*\})?", img, body)
    return body.strip("\n")


def extract_subheadings(body: str) -> str:
    subs = []
    fence = False
    for l in body.split("\n"):
        if l.lstrip().startswith("```"):
            fence = not fence
        if not fence and l.startswith("### "):
            subs.append(clean_title(l[4:]))
    return "\n".join(subs)


def build_other_links_yaml(lec: dict) -> str:
    sid = lec["id"]
    num = lec["num"]
    items = [
        (f"Página da Aula {num}", f"../{sid}.html", "journal-text"),
        (f"Slides RevealJS ({num})", f"../../slides/{sid}.html", "easel"),
        (f"Slides em PDF ({num})", f"../../slides/pdf/{sid}.pdf", "file-earmark-pdf"),
    ]
    for aid in lec["lists"]:
        a = ASSIGNMENTS[aid]
        items.append((f"{a['title']} ({a['unit']})", f"../../assignments/{aid}.html", "pencil-square"))
    for aid in lec["review_lists"]:
        a = ASSIGNMENTS[aid]
        items.append((f"{a['title']}", f"../../assignments/{aid}.html", "check2-square"))
    items.append(("Índice de Aulas (Lectures)", "../index.html", "collection"))
    items.append(("Início do Curso", "../../index.html", "house"))

    lines = ["other-links:"]
    for text, href, icon in items:
        lines.append(f'  - text: "{text}"')
        lines.append(f'    href: "{href}"')
        lines.append(f'    icon: "{icon}"')
    return "\n".join(lines)


def build_assoc_section(idx: int, lec: dict) -> str:
    sid = lec["id"]
    num = lec["num"]
    title = lec["title"]
    lines = [
        "# Material complementar e associações na disciplina {#sec-associacoes .unnumbered}",
        "",
        "Este manuscrito integra o ecossistema da disciplina **EPET-067 — Instalações de Produção Petrolíferas**. "
        "Utilize as associações cruzadas abaixo para transitar entre a apresentação de slides, a página-roteiro da aula, "
        "as listas de exercícios/projetos computacionais e as demais aulas conectadas:",
        "",
        f"- **Apresentação da Aula {num}**: [🎞️ Abrir Slides Interativos (RevealJS)](../../slides/{sid}.html) · [⬇️ Baixar Slides em PDF](../../slides/pdf/{sid}.pdf)",
        f"- **Página da Aula {num} no Site**: [📋 Roteiro, Pré-visualização dos Slides e Resumo](../{sid}.html)",
        "- **Índices Gerais**: [🏠 Página Inicial do Curso](../../index.html) · [📖 Índice de Lectures](../index.html) · [🎞️ Índice de Slides](../../slides/index.html) · [📝 Índice de Listas e Projetos](../../assignments/index.html)",
    ]

    if lec["lists"] or lec["review_lists"]:
        lines.append("")
        lines.append("## Listas de exercícios e projetos associados {.unnumbered}")
        lines.append("")
        for aid in lec["lists"]:
            a = ASSIGNMENTS[aid]
            lines.append(
                f"- [📝 **{a['title']}** — {a['subtitle']}](../../assignments/{aid}.html) "
                f"([📄 Enunciado PDF](../../assignments/{a['pdf']}))"
            )
        for aid in lec["review_lists"]:
            a = ASSIGNMENTS[aid]
            lines.append(
                f"- [📄 **{a['title']}** — {a['subtitle']}](../../assignments/{aid}.html) "
                f"([📄 PDF com soluções](../../assignments/{a['pdf']}))"
            )

    if lec["related"]:
        lines.append("")
        lines.append("## Conexões temáticas com outras aulas {.unnumbered}")
        lines.append("")
        for rsid in lec["related"]:
            rlec = LECTURE_BY_ID[rsid]
            lines.append(
                f"- **Aula {rlec['num']} — {rlec['title']}**: "
                f"[📖 Manuscrito](../{rsid}/index.html) · "
                f"[📋 Página da Aula](../{rsid}.html) · "
                f"[🎞️ Slides](../../slides/{rsid}.html)"
            )

    prev_lec = LECTURES[idx - 1] if idx > 0 else None
    next_lec = LECTURES[idx + 1] if idx + 1 < len(LECTURES) else None
    nav_parts = []
    if prev_lec:
        nav_parts.append(
            f"⬅️ **Aula Anterior ({prev_lec['num']})**: "
            f"[📖 {prev_lec['title']}](../{prev_lec['id']}/index.html) "
            f"([📋 Aula](../{prev_lec['id']}.html) · [🎞️ Slides](../../slides/{prev_lec['id']}.html))"
        )
    if next_lec:
        nav_parts.append(
            f"➡️ **Próxima Aula ({next_lec['num']})**: "
            f"[📖 {next_lec['title']}](../{next_lec['id']}/index.html) "
            f"([📋 Aula](../{next_lec['id']}.html) · [🎞️ Slides](../../slides/{next_lec['id']}.html))"
        )
    if nav_parts:
        lines.append("")
        lines.append("::: {.callout-note appearance=\"simple\"}")
        lines.append("  \n".join(nav_parts))
        lines.append(":::")

    return "\n".join(lines) + "\n"


for idx_lec, lec in enumerate(LECTURES):
    sid = lec["id"]
    num = lec["num"]
    name = lec["title"]
    d = D[sid]
    print(f"[{num}] {sid}")

    slides = parse_slides(ROOT / "slides" / f"{sid}.qmd")
    slides = slides[1:]  # remove capa
    while slides and (
        slides[-1][0].startswith("Obrigado")
        or slides[-1][0] == "Introdução às Instalações Petrolíferas"
        or slides[-1][0].lower().startswith("material complementar")
        or len(slides[-1][1]) < 5
    ):
        slides.pop()
    slides = merge_same(slides)
    refs = [s for s in slides if s[0].startswith("Referências")]
    slides = [s for s in slides if not s[0].startswith("Referências") and not s[0].lower().startswith("material complementar")]

    starts, pos = [], 0
    for sec in d["sections"]:
        found = next((i for i in range(pos, len(slides)) if sec[1].lower() in slides[i][0].lower()), None)
        if found is None:
            print("  [!] seção não encontrada:", sec[1])
            found = pos
        starts.append(found)
        pos = found
    starts[0] = 0

    notes = list(d["notes"])
    used = set()
    out = []
    for si, sec in enumerate(d["sections"]):
        a = starts[si]
        b = starts[si + 1] if si + 1 < len(starts) else len(slides)
        out.append(f"# {sec[0]} {{#sec-{si+1}}}\n\n{sec[2]}\n")
        for t, body in slides[a:b]:
            searchable = (t + "\n" + extract_subheadings(body)).lower()
            out.append(f"## {t}\n\n{process_body(body, t, sid)}\n")
            for ni, note_tuple in enumerate(notes):
                if ni in used:
                    continue
                key, style, kind, ntitle, ntext = note_tuple
                if key.lower() in searchable:
                    out.append(callout(style, kind, ntitle, ntext))
                    used.add(ni)

    for ni, n in enumerate(notes):
        if ni not in used:
            print("  [!] nota sem local:", n[0])

    hw_links = [f"[📝 {ASSIGNMENTS[a]['title']}](../../assignments/{a}.html)" for a in lec["lists"]]
    rev_links = [f"[📄 {ASSIGNMENTS[a]['title']}](../../assignments/{a}.html)" for a in lec["review_lists"]]
    all_hw = " · ".join(hw_links + rev_links)

    other_links_yaml = build_other_links_yaml(lec)

    front = f'''---
title: "{name}"
subtitle: "EPET-067 Instalações de Produção Petrolíferas — Notas de Aula {num}"
author:
  - name: Jonathan da Cunha Teixeira
    affiliation: Universidade Federal de Alagoas (UFAL), Centro de Tecnologia (CTEC), Curso de Engenharia de Petróleo
    email: jonathan.teixeira@ctec.ufal.br
abstract: |
  {d["abstract"]}
keywords: [{", ".join(d["keywords"])}]
lang: pt-BR
{other_links_yaml}
---

::: {{.callout-note appearance="simple"}}
**Navegação na disciplina:** [🏠 Início do Curso](../../index.html) · [📖 Índice de Aulas](../index.html) · [📋 Página da Aula {num}](../{sid}.html) · [🎞️ Slides (RevealJS)](../../slides/{sid}.html) · [⬇️ Slides (PDF)](../../slides/pdf/{sid}.pdf){(" · " + all_hw) if all_hw else ""}
:::

::: {{.callout-tip title="Como estudar com estas notas expandidas"}}
Este manuscrito reorganiza integralmente os slides da **Aula {num}** em texto corrido e os aprofunda com blocos adicionais de engenharia (**Fundamentação teórica**, **Nota de engenharia**, **Observação** e **Atenção / Armadilha**), além de uma **Síntese de Engenharia e Integração Sistêmica** baseada nos livros-texto de **Guo, Liu & Tan (2017)**, **Stanko (2022)** e **Jansen (2020)**. Utilize os links acima (ou na barra lateral direita) para alternar entre o manuscrito, os slides interativos RevealJS, a página da aula e as listas/projetos associados.
:::

'''

    synthesis_txt = ""
    if d.get("synthesis"):
        synthesis_txt = "\n# Síntese de Engenharia e Integração Sistêmica {#sec-sintese}\n" + d["synthesis"].strip("\n") + "\n\n"

    review_txt = "# Perguntas de revisão {#sec-revisao}\n\n" + "\n".join(
        f"{i}. {q}" for i, q in enumerate(d["review"], 1)
    ) + "\n"

    # Monta seção de referências unificando slides + extra_refs (sem duplicar)
    base_refs_body = process_body(refs[0][1], "Referências", sid) if refs else ""
    # Separa eventual imagem final (brasão UFAL) para manter após todas as referências
    crest_lines = []
    ref_lines = []
    for l in base_refs_body.splitlines():
        if "brasao-ufal" in l:
            crest_lines.append(l)
        else:
            ref_lines.append(l)
    clean_ref_text = "\n".join(ref_lines).strip()
    extra_lines = []
    for er in d.get("extra_refs", []):
        # Evita duplicar se já houver menção ao mesmo livro+autor+capítulo exato
        if "Stanko, M." in er and "Stanko" in clean_ref_text:
            continue
        if "Jansen, J.-D." in er and "Jansen" in clean_ref_text:
            continue
        if "API RP 14C" in er and "14C" in clean_ref_text:
            continue
        if "API Spec 12J" in er and "12J" in clean_ref_text:
            continue
        if "Medeiros, D. W." in er and "DWSIM" in clean_ref_text:
            continue
        # Se Guo 2017 já consta nos slides, adiciona com indicação específica dos capítulos consultados
        extra_lines.append(f"1. {er}")

    combined_refs = "\n".join(x for x in [clean_ref_text, "\n".join(extra_lines)] if x.strip())
    refs_section = "\n# Referências {#sec-referencias}\n\n" + combined_refs + "\n\n"
    if crest_lines:
        refs_section += "\n".join(crest_lines) + "\n\n"

    assoc_section = build_assoc_section(idx_lec, lec)

    (ROOT / "lectures" / sid).mkdir(parents=True, exist_ok=True)
    full_qmd = front + "\n".join(out) + synthesis_txt + review_txt + refs_section + assoc_section
    (ROOT / "lectures" / sid / "index.qmd").write_text(full_qmd, encoding="utf-8")
    (ROOT / "lectures" / sid / "_quarto.yml").write_text(MODEL_YML, encoding="utf-8")
    (ROOT / "lectures" / sid / ".gitignore").write_text("/.quarto/\n**/*.quarto_ipynb\n", encoding="utf-8")

print("Manuscritos gerados com sucesso!")
