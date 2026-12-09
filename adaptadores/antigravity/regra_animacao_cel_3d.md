---
trigger: model_decision
description: Desenho animado de cel em 3D feito só por código no Blender (personagem 3D chapado com rosto 2D). Use ao criar personagem, cena, câmera, revisar, comparar ou montar um curta nessa linha.
---

# Animação cel 3D em código

Comece pela skill `animacao-cel-3d` (em `.agents/skills/animacao-cel-3d/SKILL.md`). Ela traz o fluxo em fases, o portão
de cada fase e as quatro revisões. Antes de mexer no código, leia as regras do tema em `references/`.

- Uma ação por tomada, no máximo dois personagens, história em ordem, piloto de 10–15 s primeiro.
- Medir antes de olhar: `[medir]` da preparação, `ferramentas/conferir_camera.py`, `ferramentas/rosto_ang.py`.
- O objeto na mão segue a mão medida. O inserto fica do mesmo lado do eixo do plano anterior.
- Depois de cada render, rode os prompts de `agents/` (revisor de animação e leitor cego) numa CONVERSA NOVA, sem
  contexto, e depois o juiz de estilo. A leitura cega decide se a ação se entende sem som.
- Nunca renderize uma pasta que um revisor está lendo. Todo achado vira regra numerada em `regras/catalogo.md`.
- Elenco inventado, sem marca real; nada pago sem quem encomendou saber o custo; nada de voz sintética.
