#!/usr/bin/env python3
"""Confere o pacote antes de publicar.

    python3 ferramentas_repo/validar.py

- cada skill: um SKILL.md com frontmatter `name` (igual ao nome da pasta, minúsculas e hífen) e `description` (até 1024
  caracteres); os arquivos citados em `references/...` existem;
- cada subagente: frontmatter com `name`, `description` e `tools`;
- o kit: todos os .py compilam;
- nada de caminho absoluto desta máquina, nem nomes que não podem sair (pessoas, criadores, o projeto de origem);
- os manifestos JSON abrem.
Sai com código 1 se achar problema.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PLUGIN = RAIZ / "plugin"
PROIBIDOS = [r"/Users/", r"/private/tmp", r"[Ww]ayofzorro", r"\bzorro\b", r"phdv", r"@gmail", r"estilo-disney",
             r"saldo em", r"VIDEO \d+"]
problemas = []


def frontmatter(p):
    t = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m:
        return None, t
    campos = {}
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            campos[k.strip()] = v.strip()
    return campos, t


for sk in sorted((PLUGIN / "skills").iterdir()):
    if not sk.is_dir():
        continue
    md = sk / "SKILL.md"
    if not md.exists():
        problemas.append(f"skill sem SKILL.md: {sk.name}")
        continue
    fm, texto = frontmatter(md)
    if not fm:
        problemas.append(f"{sk.name}: SKILL.md sem frontmatter")
        continue
    if fm.get("name") != sk.name or not re.fullmatch(r"[a-z0-9-]+", fm.get("name", "")):
        problemas.append(f"{sk.name}: name '{fm.get('name')}' diferente da pasta ou com caractere inválido")
    if not fm.get("description") or len(fm["description"]) > 1024:
        problemas.append(f"{sk.name}: description vazia ou com mais de 1024 caracteres")
    for ref in set(re.findall(r"`?((?:references|agents)/[A-Za-z0-9_.-]+\.md)`?", texto)):
        if not (sk / ref).exists():
            problemas.append(f"{sk.name}: cita {ref}, que não existe")
    for alvo in set(re.findall(r"(kit/(?:blender|ferramentas)/[A-Za-z0-9_]+\.(?:py|sh))", texto)):
        if not (sk / alvo).exists():
            problemas.append(f"{sk.name}: cita {alvo}, que não existe")
    for ex in set(re.findall(r"(opus_[a-z_]+\.(?:py|sh))", texto)):
        if not (sk / "exemplos" / "vidro" / ex).exists():
            problemas.append(f"{sk.name}: cita {ex}, que não está em exemplos/vidro/")

for md in sorted((PLUGIN / "skills").glob("*/references/*.md")) + sorted((PLUGIN / "skills").glob("*/agents/*.md")):
    t = md.read_text(encoding="utf-8")
    for ref in set(re.findall(r"`((?:references|agents)/[A-Za-z0-9_.-]+\.md)`", t)):
        if not (md.parents[1] / ref).exists():
            problemas.append(f"{md.relative_to(RAIZ)}: cita {ref}, que não existe")

for ag in sorted((PLUGIN / "agents").glob("*.md")):
    fm, _ = frontmatter(ag)
    if not fm or not all(k in fm for k in ("name", "description", "tools")):
        problemas.append(f"agente {ag.name}: frontmatter sem name/description/tools")

for py in sorted(PLUGIN.rglob("*.py")):
    try:
        compile(py.read_text(encoding="utf-8"), str(py), "exec")      # só a sintaxe, sem gravar .pyc
    except SyntaxError as e:
        problemas.append(f"não compila: {py.relative_to(RAIZ)}: linha {e.lineno}: {e.msg}")

for f in sorted(RAIZ.rglob("*")):
    if f.is_dir() or f.suffix not in (".md", ".py", ".sh", ".ps1", ".json") or "ferramentas_repo" in f.parts:
        continue
    t = f.read_text(encoding="utf-8", errors="ignore")
    for pad in PROIBIDOS:
        if re.search(pad, t):
            problemas.append(f"{f.relative_to(RAIZ)}: contém '{pad}'")

for j in (RAIZ / ".claude-plugin" / "marketplace.json", PLUGIN / ".claude-plugin" / "plugin.json",
          RAIZ / ".agents/plugins/marketplace.json", PLUGIN / ".codex-plugin/plugin.json"):
    try:
        json.loads(j.read_text())
    except Exception as e:
        problemas.append(f"{j.relative_to(RAIZ)}: JSON inválido ({e})")

n_sk = len([p for p in (PLUGIN / "skills").iterdir() if (p / "SKILL.md").exists()])
n_ag = len(list((PLUGIN / "agents").glob("*.md")))
n_py = len(list(PLUGIN.rglob("*.py")))
print(f"{n_sk} skills, {n_ag} subagentes, {n_py} arquivos .py")
if problemas:
    print(f"\n{len(problemas)} problema(s):")
    for p in problemas:
        print("  -", p)
    sys.exit(1)
print("Tudo certo.")
