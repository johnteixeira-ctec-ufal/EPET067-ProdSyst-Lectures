#!/usr/bin/env python3
"""Converte slides Marp (.md) de resources/lectures em slides Quarto RevealJS (.qmd),
copia as imagens locais e gera as páginas de aula (lectures/*.qmd).
Uso:  python tools/marp2qmd.py <pasta-fonte-lectures>
Os originais NUNCA são alterados."""
import re, sys, shutil, urllib.parse
from pathlib import Path

SRC = Path(sys.argv[1]).resolve()
ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "images"; IMG.mkdir(exist_ok=True)

# (arquivo-fonte, id, título, resumo)
LECTURES = [
 ("0-review-comp-tools.md","00a-review-comp-tools","Revisão de Ferramentas Computacionais","Python, Julia, planilhas e notebooks (Deepnote/Colab) para a disciplina"),
 ("0-value-chain-productoin.md","00b-value-chain","Cadeia de Valor da Indústria de Petróleo e Gás","Upstream, midstream e downstream; onde se insere a produção"),
 ("1-prod-syst-layout.md","01-prod-syst-layout","Layout e Componentes do Sistema de Produção","Funções, elementos e arranjos onshore/offshore do sistema de produção"),
 ("2-prod-profile.md","02-prod-profile","Perfil de Produção","Platô, declínio e o sistema de produção de um poço"),
 ("3-prod-profile-calcs.md","03-prod-profile-calcs","Perfil de Produção: Cálculos","Cálculo do perfil de produção acoplando reservatório, poço e instalações"),
 ("4-nodal-analysis.md","04-nodal-analysis","Análise Nodal do Sistema de Produção","IPR, TPR/VLP e ponto de operação"),
 ("5-flow-diagram-system.md","05-flow-diagram-system","Fluxogramas de Processo","BFD, PFD e P&ID do processamento primário"),
 ("6-phase-diagram-flash-calcs.md","06-phase-diagram-flash-calcs","Comportamento de Fases e Cálculo Flash","Diagramas de fases, constantes de equilíbrio K e flash"),
 ("7-prod-syst-calc.md","07-prod-syst-calc","Projeto de Facilidades de Produção","Dimensionamento e cálculo das facilidades de produção"),
 ("9-dwsim.md","08-dwsim","DWSIM: Comportamento de Fases e ELV","Simulação de processos com DWSIM"),
 ("09-exercise-phase-diagram-flash.md","09-exercise-phase-diagram-flash","Exercício: Diagrama de Fases e Flash","Exercício de aplicação de flash e separação"),
]

copied = {}
def copy_img(ref, base):
    ref = urllib.parse.unquote(ref)
    p = (base / ref).resolve()
    if not p.exists():
        print("  [!] imagem ausente:", ref); return None
    name = p.name
    if name in copied and copied[name] != p:
        name = p.parent.name + "-" + name
    copied[name] = p
    shutil.copy2(p, IMG / name)
    return "../images/" + urllib.parse.quote(name)

IMG_RE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
def conv_img(m, base):
    alt, url = m.group(1), m.group(2)
    attrs = []; rest = []
    for tok in alt.split():
        if re.fullmatch(r'h:\d+(px)?', tok): attrs.append('height="%spx"' % re.findall(r"\d+", tok)[0])
        elif re.fullmatch(r'w:\d+(px)?', tok): attrs.append('width="%spx"' % re.findall(r"\d+", tok)[0])
        elif tok in ("center","bg","fit","contain","cover","left","right","vertical") or re.fullmatch(r'(left|right):?\d*%?|\d+%|w:\d+%|h:\d+%', tok): 
            if tok == "center": attrs.append('fig-align="center"')
        else: rest.append(tok)
    is_bg = "bg" in alt.split()
    if is_bg and not any(a.startswith(("height","width")) for a in attrs): attrs.append('height="420px"')
    if is_bg and 'fig-align="center"' not in attrs: attrs.append('fig-align="center"')
    if not url.startswith(("http://","https://","data:")):
        new = copy_img(url, base)
        if new is None: return ""
        url = new
    return f'![{" ".join(rest) if not alt.split() or rest else ""}]({url})' + ("{" + " ".join(attrs) + "}" if attrs else "")

def split_slides(text):
    slides, cur, fence = [], [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"): fence = not fence
        if not fence and re.fullmatch(r'---\s*', line):
            slides.append("\n".join(cur)); cur = []
        else: cur.append(line)
    slides.append("\n".join(cur))
    return slides

def clean(text):
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.S)
    text = re.sub(r'</?center>', '', text)
    return text

def convert(md_path):
    base = md_path.parent
    text = md_path.read_text(encoding="utf-8")
    text = re.sub(r'\A---\n.*?\n---\n', '', text, count=1, flags=re.S)  # front matter Marp
    text = clean(text)
    out, headings, first_title, subtitle = [], [], None, None
    for sl in split_slides(text):
        if not sl.strip(): continue
        sl = IMG_RE.sub(lambda m: conv_img(m, base), sl)
        lines = sl.strip("\n").split("\n")
        # <small> em linha própria -> bloco .small
        if sum(l.strip()=="<small>" for l in lines) == sum(l.strip()=="</small>" for l in lines):
            lines = [("::: {.small}" if l.strip()=="<small>" else ":::" if l.strip()=="</small>" else l) for l in lines]
        else:
            lines = [l for l in lines if l.strip() not in ("<small>","</small>")]
        seen, body, fence = False, [], False
        for l in lines:
            if l.lstrip().startswith("```"): fence = not fence
            m = re.match(r'^(#{1,6})\s+(.*)$', l) if not fence else None
            if m:
                t = re.sub(r'\s+', ' ', m.group(2)).strip()
                if not seen:
                    seen = True; body.append(f"## {t}"); headings.append(t)
                    if first_title is None: first_title = t
                    elif subtitle is None and len(out) == 0: pass
                else: body.append(f"### {t}")
            else: body.append(l)
        txt = "\n".join(body).strip("\n")
        if not seen:   # slide sem título: separador horizontal
            txt = "---\n\n" + txt
        out.append(txt)
    return "\n\n".join(out) + "\n", headings

for fname, sid, title, resumo in LECTURES:
    md = SRC / fname
    print(sid)
    body, heads = convert(md)
    front = f'''---
title: "{title}"
subtitle: "EPET-067 · Instalações de Produção Petrolíferas — {resumo}"
author: "Prof. Jonathan da Cunha Teixeira"
institute: "Engenharia de Petróleo · CTEC · UFAL"
lang: pt-BR
format:
  revealjs:
    theme: [simple, ../assets/css/slides.scss]
    slide-level: 2
    navigation-mode: linear
    slide-number: c/t
    scrollable: true
    smaller: true
    toc: false
    html-math-method: katex
    code-copy: true
    chalkboard: true
    footer: "EPET-067 · {title}"
    width: 1280
    height: 720
---

'''
    (ROOT/"slides").mkdir(exist_ok=True)
    (ROOT/"slides"/f"{sid}.qmd").write_text(front + body, encoding="utf-8")
    # PDF original (export Marp) para download
    pdf = md.with_suffix(".pdf")
    if pdf.exists():
        (ROOT/"slides"/"pdf").mkdir(exist_ok=True); shutil.copy2(pdf, ROOT/"slides"/"pdf"/f"{sid}.pdf")
    open(ROOT/"tools"/"_outline.tsv","a",encoding="utf-8").write(sid+"\t"+" | ".join(dict.fromkeys(heads))+"\n")
print("imagens copiadas:", len(copied))
