#!/usr/bin/env python3
"""Empacota a skill do pacote num zip pronto para o upload de Skills do ChatGPT (um SKILL.md por zip, até 50 MB).

    python3 empacotar.py [pasta_de_saida]      (padrão: dist/chatgpt na raiz do repositório)

Também monta `conhecimento/` com as regras de todas as skills num só lugar, para quem usa um GPT personalizado em vez de
Skills (veja instrucoes_gpt.md).
"""
import shutil
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SKILLS = RAIZ / "plugin" / "skills"
LIMITE = 50 * 1024 * 1024
IGNORAR = {"__pycache__", ".DS_Store"}


def zipar(pasta, destino):
    n = 0
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(pasta.rglob("*")):
            if f.is_dir() or any(p in IGNORAR for p in f.parts):
                continue
            # a pasta da skill na raiz do zip (o ChatGPT procura o SKILL.md dentro dela)
            z.write(f, Path(pasta.name) / f.relative_to(pasta))
            n += 1
    return n


def main():
    saida = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ / "dist" / "chatgpt"
    saida.mkdir(parents=True, exist_ok=True)
    for sk in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").exists()):
        if len(list(sk.rglob("SKILL.md"))) != 1:
            print(f"[!] {sk.name}: mais de um SKILL.md; o ChatGPT aceita só um por pacote")
        z = saida / f"{sk.name}.zip"
        n = zipar(sk, z)
        tam = z.stat().st_size
        aviso = "  [!] acima de 50 MB" if tam > LIMITE else ""
        print(f"{z.name:28s} {n:4d} arquivos {tam / 1024:9.0f} KB{aviso}")
    con = saida / "conhecimento"
    if con.exists():
        shutil.rmtree(con)
    con.mkdir()
    for f in sorted(SKILLS.glob("*/references/*.md")) + sorted(SKILLS.glob("*/agents/*.md")):
        shutil.copy2(f, con / f"{f.parent.parent.name}__{f.name}")
    for f in sorted(SKILLS.glob("*/SKILL.md")):
        shutil.copy2(f, con / f"{f.parent.name}__SKILL.md")
    print(f"\nconhecimento para GPT personalizado: {con} ({len(list(con.iterdir()))} arquivos)")


if __name__ == "__main__":
    main()
