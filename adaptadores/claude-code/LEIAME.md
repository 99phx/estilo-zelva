# Instalar no Claude Code

O repositório é um marketplace do Claude Code com um plugin (`plugin/`).

```bash
# do terminal
claude plugin marketplace add 99phx/estilo-zelva      # ou o caminho de um clone local
claude plugin install animacao-cel-3d@animacao-cel-3d
```
Dentro de uma sessão: `/plugin marketplace add 99phx/estilo-zelva` e `/plugin install animacao-cel-3d@animacao-cel-3d`.

Sem o marketplace, copie só a skill: `cp -R plugin/skills/animacao-cel-3d ~/.claude/skills/`.

## O que fica disponível
- **A skill `animacao-cel-3d`**: o Claude abre sozinho quando o pedido combina, ou peça pelo nome.
- **Os subagentes** `revisor-animacao`, `leitor-cego` e `juiz-de-estilo`. Rode o revisor e o leitor cego em paralelo
  depois de cada render, e o juiz depois do revisor. Para comparar duas versões, o prompt de `agents/leitor-ab.md` vai
  num subagente novo.

## Começar
```
Use a skill animacao-cel-3d. Crie o projeto em ~/meu-curta com o exemplo do vidro e rode o exemplo.
```
ou
```
Use a skill animacao-cel-3d. Quero um curta de 30 s sobre <história>. Crie o projeto em ~/meu-curta e vamos começar
pela história.
```
O Claude roda `scripts/novo_projeto.py`, que copia o kit e confere o Blender, o Python e o ffmpeg.

## Dicas
- A leitura cega precisa de um agente SEM contexto: se o `CLAUDE.md` do seu projeto conta a história, rode o
  `leitor-cego` com as folhas copiadas para uma pasta fora do projeto.
- Atualizar: `claude plugin marketplace update animacao-cel-3d` e reinstale.
- Conferir a estrutura antes de publicar: `claude plugin validate plugin` e `python3 ferramentas_repo/validar.py`.
