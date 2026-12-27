# Análise com Python e SQL

Carrega os CSVs em um banco SQLite na memória e responde às perguntas de gestão com SQL.

```bash
python analise.py
```

Para rodar os testes:

```bash
pip install pytest
pytest
```

- `consultas.sql`: as quatro consultas, com `JOIN`, agrupamento e cálculo de dias de atraso
- `analise.py`: cria as tabelas, carrega os dados e mostra o resultado
- `test_analise.py`: confere as regras de negócio, como não contar orçamento no faturamento

## Próximos passos

- [ ] Comparar o faturamento de cada mês com o anterior
- [ ] Calcular o ticket médio por categoria
- [ ] Exportar o resultado para Excel
