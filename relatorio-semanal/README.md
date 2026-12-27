# Relatório semanal de checklists

Transforma a exportação do sistema de checklists em um relatório de Excel e no texto do e-mail. A contagem, a comparação com a semana anterior e a lista de pendências saem prontas.

![Resumo com tabela por rota, evolução por semana, comparativo e gráfico](exemplo/resumo.png)

## O que ele entrega

- **Resumo:** total, concluídos, em andamento, não iniciados e percentual por rota
- **Comparativo:** pendências novas, regularizadas e as que sumiram da exportação
- **Pendências:** lista por equipamento, com as novas em vermelho
- **E-mail:** texto com os números de cada unidade e o consolidado

Um arquivo da unidade errada é recusado, e uma pendência que sumiu fica marcada para conferência, em vez de contar como concluída.

## Como usar

```bash
pip install openpyxl pytest
python gerar_report.py --unidade "Unidade 1" --atual dados/unidade1.xlsx --anterior dados/unidade1_anterior.xlsx --saida saida
pytest
```

Veja o [resultado pronto](exemplo). Os dados são fictícios, criados por `gerar_dados.py` com checklists de impressoras 3D.
