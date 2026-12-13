#!/usr/bin/env python3
"""Cria um projeto de animação cel 3D pronto para a primeira cena.

    python3 novo_projeto.py <pasta_do_projeto> [--exemplo vidro[,objetos_sculta]] [--forcar]

--exemplo vidro  copia também o curta "O vidro que não estilhaça" (código, os dois personagens prontos e as camadas
                 do rosto), para rodar o exemplo do começo ao fim antes de escrever o seu.
--exemplo objetos_sculta   três objetos de cena modelados no Sculta (.sculta e .glb) e o comparar.py, que os põe
                 no estilo do kit ao lado dos mesmos objetos feitos no Blender. Vários: --exemplo vidro,objetos_sculta

O que faz:
  1. copia o kit (blender/, ferramentas/, prompts/ e o som sintetizado) para a pasta;
  2. cria as pastas de dados (personagens, camadas do rosto, renders, referência de estilo, prévias);
  3. cria o catálogo de regras do projeto (regras/catalogo.md), o registro de personagens (blender/elenco.json) e o
     roteiro de etapas (PROJETO.md);
  4. confere o Blender, o Python (numpy, pillow, opencv, scipy) e o ffmpeg, e diz o que falta.
Não sobrescreve nada que já exista (use --forcar para recopiar o código do kit).
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
KIT = AQUI.parent / "kit"
EXEMPLOS = AQUI.parent / "exemplos"

PASTAS = [
    "blender/base_anim/desenho",     # personagens (.blend) e texturas chapadas
    "blender/rosto",                 # camadas 2D do rosto de cada personagem
    "blender/render_tripo",          # quadros, medidas e revisões de cada grupo (cena)
    "blender/revisao",
    "referencia/quadros",            # a SUA referência de estilo (quadros PNG), para o juiz de estilo
    "elenco",                        # folhas de personagem, recortes, poses A, GLB do serviço de 3D
    "previas",                       # prévias em mp4 para mostrar ao autor
    "video",                         # o filme montado
    "regras",
]

PROJETO_MD = """# {nome}

Roteiro de etapas (marque ao passar no portão). O método está na skill `animacao-cel-3d` (SKILL.md e references/).

- [ ] 1. História, batidas e plano de tomadas (references/historia-e-plano.md) — cada frase tem um plano; fatos checados
- [ ] 2. Personagens: folha, pose A, 3D, rig, mãos, textura chapada (references/personagem.md) — registrados em blender/elenco.json
- [ ] 3. Rosto 2D de cada personagem (references/rosto.md) — camadas conferidas a 4x e no tamanho da tela
- [ ] 4. Cenário e a cena no script (references/molde-do-filme.md) — prévia com os personagens nas marcas
- [ ] 5. Mãos e objetos medidos (references/maos-e-objetos.md) — linhas [medir] sem aviso
- [ ] 6. Atuação e olhar (references/atuacao-e-olhar.md) — rosto_ang.py sem "encarando a lente"
- [ ] 7. Câmera e luz (references/camera-e-luz.md) — conferir_camera.py sem FALHA
- [ ] 8. Piloto (10-15 s): preparar, render, revisor, leitura cega, juiz de estilo (references/revisao.md)
- [ ] 9. O "pode" do autor no piloto
- [ ] 10. O resto do filme, cena a cena, com o mesmo ciclo
- [ ] 11. Montagem e som (references/montagem-e-som.md) — prévia vista; render final a 100%

Regras do projeto: regras/catalogo.md (numere a partir de 1; cada achado de revisão vira uma regra na hora).
"""

CATALOGO_MD = """# Catálogo de regras do projeto

Cada achado de revisão (conferência automática, revisor, leitura cega, juiz de estilo, autor) vira uma regra numerada
aqui, NA HORA, no formato:

N. **A regra, no imperativo.** Caso: o plano e o quadro, o que se viu e como a leitura cega ou o revisor leu. Medida: o
   número. Correção: a função e o valor. (Corrige a regra M, se for o caso.)

As regras gerais do método estão em references/ da skill animacao-cel-3d; aqui ficam as do SEU filme.

## Achados
"""


def _rodar(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return (r.stdout or r.stderr).strip().splitlines()[0] if (r.stdout or r.stderr) else ""
    except Exception:
        return ""


def achar_blender():
    for c in [os.environ.get("BLENDER"), shutil.which("blender"),
              "/Applications/Blender.app/Contents/MacOS/Blender",
              r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe",
              r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"]:
        if c and Path(c).exists():
            return c
    return None


def conferir_ambiente():
    faltas = []
    b = achar_blender()
    if b:
        print(f"[ok] Blender: {b} ({_rodar([b, '--version']) or 'versão não lida'})")
    else:
        faltas.append("Blender 4.2+ (instale e/ou defina BLENDER=/caminho/do/blender)")
    for mod, pip in (("numpy", "numpy"), ("PIL", "pillow"), ("cv2", "opencv-python"), ("scipy", "scipy")):
        try:
            __import__(mod)
            print(f"[ok] python: {mod}")
        except ImportError:
            faltas.append(f"python: pip install {pip}")
    if shutil.which("ffmpeg"):
        print("[ok] ffmpeg")
    else:
        faltas.append("ffmpeg (para montar as prévias e o vídeo)")
    if faltas:
        print("\nFalta instalar:")
        for f in faltas:
            print("  -", f)
    else:
        print("\nAmbiente pronto.")
    return faltas


def copiar(origem, destino, forcar):
    if destino.exists() and not forcar:
        print(f"[=] já existe, não mexi: {destino}")
        return
    if destino.exists():
        shutil.rmtree(destino)
    shutil.copytree(origem, destino)
    print(f"[+] {destino}")


def copiar_exemplo(nome, bl):
    """Copia o código e os dados de um exemplo para a pasta blender/ do projeto (sem sobrescrever dados)."""
    ex = EXEMPLOS / nome
    if not ex.exists():
        sys.exit(f"Exemplo não encontrado: {ex} (há: {', '.join(p.name for p in EXEMPLOS.iterdir() if p.is_dir())})")
    for f in list(ex.glob("*.py")) + list(ex.glob("*.sh")):
        shutil.copy2(f, bl / f.name)
    dados = ex / "dados"
    if dados.exists():
        shutil.copytree(dados, bl, dirs_exist_ok=True)
    for f in ex.glob("*.md"):
        shutil.copy2(f, bl.parent / f"exemplo_{nome}_{f.name}")
    print(f"[+] exemplo '{nome}': código e dados em {bl}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    forcar = "--forcar" in sys.argv
    exemplo = None
    if "--exemplo" in sys.argv:
        i = sys.argv.index("--exemplo")
        exemplo = sys.argv[i + 1] if i + 1 < len(sys.argv) else "vidro"
        args = [a for a in args if a != exemplo]
    if not args:
        print(__doc__)
        sys.exit(1)
    if exemplo:
        for item in exemplo.split(","):
            nome = item.strip()
            if nome in {"resgate", "suez"}:
                modo = "caramelo" if nome == "resgate" else "suez"
                sys.exit(f"Use scripts/laboratorio.py {modo} NOVA_PASTA para esse exemplo.")
            if not nome or Path(nome).name != nome or nome in (".", "..") or not (EXEMPLOS / nome).is_dir():
                sys.exit(f"Exemplo inválido: {nome}")
    proj = Path(args[0]).expanduser().resolve()
    proj.mkdir(parents=True, exist_ok=True)
    if not KIT.exists():
        sys.exit(f"Kit não encontrado em {KIT}")
    # o código: as camadas de dados ficam fora das pastas copiadas para não serem apagadas com --forcar
    bl = proj / "blender"
    if bl.exists() and not forcar:
        print(f"[=] já existe, não mexi: {bl} (use --forcar para recopiar só os .py do kit)")
    else:
        bl.mkdir(parents=True, exist_ok=True)
        for f in (KIT / "blender").glob("*.py"):
            shutil.copy2(f, bl / f.name)
        if (KIT / "blender" / "texturas").exists():
            shutil.copytree(KIT / "blender" / "texturas", bl / "texturas", dirs_exist_ok=True)
        print(f"[+] {bl} ({len(list((KIT / 'blender').glob('*.py')))} módulos)")
    copiar(KIT / "ferramentas", proj / "ferramentas", forcar)
    copiar(KIT / "prompts", proj / "prompts", forcar)
    (proj / "kit").mkdir(exist_ok=True)
    shutil.copy2(KIT / "som" / "som.py", proj / "kit" / "som.py")   # a montagem importa ../kit/som.py
    for p in PASTAS:
        (proj / p).mkdir(parents=True, exist_ok=True)
    el = bl / "elenco.json"
    if not el.exists():
        el.write_text(json.dumps({}, indent=1) + "\n")
        print(f"[+] {el}  (registre cada personagem: {{\"nome\": [\"base_anim/nome.blend\", altura_m]}})")
    cat = proj / "regras" / "catalogo.md"
    if not cat.exists():
        cat.write_text(CATALOGO_MD)
        print(f"[+] {cat}")
    pm = proj / "PROJETO.md"
    if not pm.exists():
        pm.write_text(PROJETO_MD.format(nome=proj.name))
        print(f"[+] {pm}")
    shutil.copy2(KIT / "LEIAME.md", proj / "LEIAME_KIT.md")
    if exemplo:
        for nome in exemplo.split(","):
            copiar_exemplo(nome.strip(), bl)
    print()
    conferir_ambiente()
    if exemplo:
        print(f"\nPróximo passo: rode o exemplo (SKILL.md, \"Rodar o exemplo do vidro\") a partir de {bl}.")
    else:
        print(f"\nPróximo passo: escreva a história em {proj}/PROJETO.md (references/historia-e-plano.md).")


if __name__ == "__main__":
    main()
