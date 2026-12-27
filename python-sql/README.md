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

- `consultas.sql`: seis consultas, com `JOIN`, agrupamento, dias de atraso e comparação entre meses
- `analise.py`: cria as tabelas, carrega os dados e mostra o resultado
- `test_analise.py`: confere as regras de negócio, como não contar orçamento no faturamento

## Próximos passos

- [ ] Permitir escolher a data de referência ao rodar
- [ ] Exportar o resultado para Excel
