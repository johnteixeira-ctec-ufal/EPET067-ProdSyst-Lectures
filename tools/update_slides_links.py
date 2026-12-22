#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Atualiza de forma idempotente os rodapés (footer) e o slide final de associações cruzadas
('## Material complementar {.unnumbered}') em todas as 11 apresentações RevealJS (slides/*.qmd)."""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from course_catalog import LECTURES, LECTURE_BY_ID, ASSIGNMENTS

ROOT = Path(__file__).resolve().parent.parent

for idx, lec in enumerate(LECTURES):
    sid = lec["id"]
    num = lec["num"]
    title = lec["title"]
    p = ROOT / "slides" / f"{sid}.qmd"
    txt = p.read_text(encoding="utf-8")

    # 1. Atualiza footer no YAML frontmatter com links cruzados clicáveis
    footer_val = (
        f'    footer: "EPET-067 · Aula {num} — {title} &nbsp;|&nbsp; '
        f"[📋 Página da Aula](../lectures/{sid}.html) · "
        f"[📖 Manuscrito](../lectures/{sid}/index.html) · "
        f'[🎞️ Slides](index.html) · [🏠 Curso](../index.html)"'
    )
    txt = re.sub(r"^    footer:.*$", footer_val, txt, count=1, flags=re.M)

    # 2. Remove bloco '## Material complementar...' existente (se houver) para recriá-lo padronizado
    txt = re.sub(
        r"\n## Material complementar[^\n]*\n.*?(?=\n## |\Z)",
        "",
        txt,
        flags=re.S,
    ).rstrip()

    # 3. Constrói slide padronizado de Material complementar e associações cruzadas
    lines = [
        "",
        "",
        "## Material complementar {.unnumbered}",
        "",
        "::: {.small}",
        "",
        f"- 📖 [**Notas de Aula Expandidas (Manuscript)**](../lectures/{sid}/index.html)",
        f"- 📋 [**Página da Aula {num} no Portal do Curso**](../lectures/{sid}.qmd)",
        f"- ⬇️ [**Baixar Apresentação em PDF**](pdf/{sid}.pdf){{target=\"_blank\"}}",
    ]
    for aid in lec["lists"]:
        a = ASSIGNMENTS[aid]
        lines.append(f"- 📝 [**{a['title']}** — {a['subtitle']}](../assignments/{aid}.qmd)")
    for aid in lec["review_lists"]:
        a = ASSIGNMENTS[aid]
        lines.append(f"- 📄 [**{a['title']}** — {a['subtitle']}](../assignments/{aid}.qmd)")

    nav = []
    if idx > 0:
        prev_l = LECTURES[idx - 1]
        nav.append(f"⬅️ **Anterior**: [{prev_l['num']} · {prev_l['title']}]({prev_l['id']}.qmd) ([📖 Manuscrito](../lectures/{prev_l['id']}/index.html))")
    if idx + 1 < len(LECTURES):
        next_l = LECTURES[idx + 1]
        nav.append(f"➡️ **Próxima**: [{next_l['num']} · {next_l['title']}]({next_l['id']}.qmd) ([📖 Manuscrito](../lectures/{next_l['id']}/index.html))")
    if nav:
        lines.append("")
        lines.append(" · ".join(nav))

    lines.extend(["", ":::", ""])

    p.write_text(txt + "\n".join(lines), encoding="utf-8")
    print(f"Atualizado: slides/{sid}.qmd")
