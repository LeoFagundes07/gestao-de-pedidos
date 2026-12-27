# Relatório no Power BI

Base para montar o relatório: consultas, modelo e medidas. O arquivo `.pbix` ainda não está aqui.

## Como montar

1. No Power BI Desktop, abra **Transformar dados** e crie o parâmetro de texto `PastaDados` com o caminho da pasta `dados`.
2. Crie duas consultas nulas, **Pedidos** e **Clientes**, e cole `pedidos.pq` e `clientes.pq` no Editor Avançado.
3. Crie a tabela `Calendario` e as medidas de `medidas.dax`.
4. Marque `Calendario` como tabela de datas e faça os relacionamentos:

| De | Para | Tipo |
|---|---|---|
| Clientes[cliente_id] | Pedidos[cliente_id] | 1 para muitos |
| Calendario[Date] | Pedidos[data_entrega] | 1 para muitos |

## Conferência

Sem filtros, **Faturamento** deve dar **R$ 18.825** e **Pedidos atrasados**, **2**, iguais ao resultado do [projeto em SQL](../python-sql).

## Próximos passos

- [ ] Página de resumo: faturamento, valor em aberto, atrasados e evolução mensal
- [ ] Página de clientes: participação e ticket médio
- [ ] Publicar o `.pbix` e as telas nesta pasta
