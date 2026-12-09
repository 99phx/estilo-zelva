# Usar no ChatGPT

O ChatGPT não roda o Blender. Lá a skill planeja a história e o plano, escreve os prompts de personagem e o código das
cenas, e revisa os quadros e as folhas de contato que você envia. O render roda na sua máquina, com o kit.

## Com Skills (ChatGPT Business, Enterprise, Edu)
```bash
python3 adaptadores/chatgpt/empacotar.py          # gera dist/chatgpt/animacao-cel-3d.zip
```
No ChatGPT: **Skills → Create → Upload from your computer** e suba o zip. O ChatGPT examina a skill antes de liberar, e
o administrador do workspace pode precisar permitir o upload. O zip leva os dois personagens do exemplo (~31 MB),
dentro do limite de 50 MB.

## Sem Skills (qualquer conta)
Crie um GPT personalizado com `instrucoes_gpt.md` e envie como conhecimento os arquivos de `dist/chatgpt/conhecimento/`.

## Revisores
Rode cada revisor numa conversa nova. A leitura cega só funciona sem contexto: use um chat temporário e envie apenas as
folhas de contato, com o prompt de `agents/leitor-cego.md`.
