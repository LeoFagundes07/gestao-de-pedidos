# Engenharia de prompt

Um prompt tratado como parte de um sistema: com formato de saída definido, critérios de aceite e casos de teste, inclusive uma mensagem que tenta mudar as instruções.

- [`classificar-mensagem.md`](classificar-mensagem.md): o prompt e os critérios
- [`avaliar.py`](avaliar.py): compara as respostas do modelo com o esperado
- [`casos-de-teste.json`](casos-de-teste.json): mensagens fictícias e respostas esperadas

## Como avaliar

1. Envie o prompt a um modelo com cada mensagem de `casos-de-teste.json`.
2. Salve as respostas, na mesma ordem, em `respostas.json`, como uma lista de textos.
3. Rode `python avaliar.py respostas.json`.

## Próximos passos

- [ ] Rodar os casos em um modelo e registrar os acertos
- [ ] Recriar o prompt no Prompt Builder do Salesforce
