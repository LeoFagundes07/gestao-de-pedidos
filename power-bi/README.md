# Painel no Power BI

Painel de pedidos que usa uma planilha do Excel como banco de dados. Ao incluir uma linha na planilha e atualizar, os números mudam.

**Situação:** modelo, medidas e página prontos. Falta a conferência final no Power BI Desktop e a imagem do painel.

## O que o painel mostra

- Faturamento, valor em aberto, total de pedidos e atrasados
- Percentual de pedidos entregues
- Pedidos por mês, categoria e cidade, separados em entregues, no prazo e atrasados
- Faturamento por cliente e lista dos pedidos em aberto
- Filtros de ano, mês, situação, categoria e cliente

## Como abrir

1. Baixe o repositório e copie a pasta `GestaoPedidos` para `C:\GestaoPedidos`.
2. Abra `PainelPedidos.pbip` no Power BI Desktop.
3. Clique em **Atualizar**.

Para usar outra pasta, vá em **Transformar dados > Editar parâmetros** e altere `ArquivoExcel`.

## Como está organizado

| Parte | Onde |
|---|---|
| Banco de dados | [`pedidos.xlsx`](GestaoPedidos/pedidos.xlsx), abas Pedidos, Clientes e Configuração |
| Consultas e medidas | [`tables`](GestaoPedidos/PainelPedidos.SemanticModel/definition/tables) |
| Relacionamentos | [`relationships.tmdl`](GestaoPedidos/PainelPedidos.SemanticModel/definition/relationships.tmdl) |
| Página do painel | [`resumo`](GestaoPedidos/PainelPedidos.Report/definition/pages/resumo) |

## Conferência

Sem filtros, **Faturamento** deve dar **R$ 18.825** e **Atrasados**, **2**, iguais ao resultado do [projeto em SQL](../python-sql).
