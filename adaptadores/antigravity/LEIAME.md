# Instalar no Google Antigravity

O Antigravity usa o mesmo padrão de skill do pacote (uma pasta com `SKILL.md`). As skills de workspace ficam em
`<workspace>/.agents/skills/` (o antigo `.agent/skills` ainda vale) e as globais em `~/.gemini/config/skills/`. As regras
de workspace ficam em `.agents/rules/*.md`, com `trigger` no cabeçalho.

```bash
bash adaptadores/antigravity/instalar.sh /caminho/do/workspace     # macOS/Linux
bash adaptadores/antigravity/instalar.sh --global                  # para todos os workspaces
```
```powershell
powershell -ExecutionPolicy Bypass -File adaptadores\antigravity\instalar.ps1 -Workspace C:\caminho\do\workspace
```
O instalador copia a skill `animacao-cel-3d` e a regra `animacao-cel-3d.md` (gatilho `model_decision`: o agente a abre
quando o pedido é sobre essa animação).

## Como trabalhar
- O agente roda o Blender, as medidas e o render pelo terminal do editor, como no Claude Code.
- **Os revisores** não são subagentes aqui: abra uma conversa nova (de preferência um workspace só com as folhas) e cole
  o prompt de `agents/leitor-cego.md` com as folhas; o mesmo com `agents/revisor-animacao.md` (com o briefing),
  `agents/juiz-de-estilo.md` e, para comparar duas versões, `agents/leitor-ab.md`.
- O kit vai junto com a skill de entrada: `.agents/skills/animacao-cel-3d/kit/`. Para criar o projeto:
  `python3 .agents/skills/animacao-cel-3d/scripts/novo_projeto.py <pasta> --exemplo vidro`.
