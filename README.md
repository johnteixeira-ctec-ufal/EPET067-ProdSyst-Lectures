# EPET067-ProdSystem-lectures

Portal Quarto da disciplina **EPET-067 — Instalações de Produção Petrolíferas** (Engenharia de Petróleo · CTEC · UFAL).

## Estrutura e Scripts de Geração (`tools/`)

- `tools/course_catalog.py`: catálogo centralizado de módulos, slides, páginas de aula, manuscritos, listas/projetos e conexões temáticas;
- `tools/manuscript_data.py`: conteúdo editorial e notas técnicas expandidas dos 11 *Manuscripts*;
- `tools/make_manuscripts.py`: gera os projetos `manuscript` em `lectures/<id>/index.qmd` a partir dos slides e de `manuscript_data.py`;
- `tools/build_pages.py`: gera as páginas de aula (`lectures/*.qmd`), listas/projetos (`assignments/*.qmd`) e índices com associações cruzadas completas;
- `tools/update_slides_links.py`: atualiza rodapés e slides finais de navegação cruzada nas apresentações RevealJS (`slides/*.qmd`);
- `tools/render-manuscripts.ts`: *post-render hook* do Quarto que compila cada *Manuscript* e publica a saída em `_site/lectures/<id>/`.

## Compilação

```bash
quarto render
```
