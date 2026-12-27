# Gestão de pedidos

O mesmo problema de gestão resolvido com ferramentas diferentes. O cenário é uma pequena empresa de impressão 3D que precisa responder a três perguntas:

1. Quanto foi faturado, e por quem?
2. Quais pedidos passaram do prazo?
3. Quanto ainda está em aberto?

Todos os dados são fictícios e ficam em [`dados`](dados).

## Projetos

| Pasta | O que faz | Situação |
|---|---|---|
| [`painel-web`](painel-web) | Painel com filtros, gráficos e lista de atrasados. [Ver funcionando](https://portifolio-three-gray.vercel.app/painel/) | Pronto |
| [`python-sql`](python-sql) | Banco SQLite, consultas SQL e testes automáticos | Pronto |
| [`power-bi`](power-bi) | Painel que lê uma planilha do Excel, com modelo, medidas DAX e filtros | Montado, falta conferir no Power BI Desktop |
| [`power-platform`](power-platform) | Aplicativo de celular com cinco telas no Power Apps | Telas e fórmulas prontas, falta montar no Studio |
| [`relatorio-semanal`](relatorio-semanal) | Gera o Excel e o e-mail do relatório de checklists, com comparação semanal | Pronto |
| [`salesforce`](salesforce) | Objeto, campos, regra de validação, Flow, permissões e relatórios | Funcionando em um Playground com cinco pedidos e [dois relatórios](salesforce#relatórios), falta carregar todos os dados |
| [`engenharia-de-prompt`](engenharia-de-prompt) | Prompt com critérios de aceite, casos de teste e avaliador | Base pronta, faltam os resultados dos testes |

## Regras de negócio

- Só conta como faturamento o pedido **Entregue**.
- O mês do faturamento é o da **data de entrega**.
- Está **atrasado** o pedido não entregue com data de entrega anterior à data de referência.
- A data de referência dos dados é **27/12/2026**.

Estas regras valem para os projetos de pedidos. O relatório semanal e o aplicativo usam dados próprios. Nas demais ferramentas, com os 60 pedidos carregados, o resultado esperado é o mesmo: **R$ 18.825 faturados** e **2 pedidos atrasados**.

Para entender como cada parte funciona, leia o [guia de estudo](GUIA.md).

## Sobre o desenvolvimento

Projeto de estudo de [Leonardo Fagundes](https://github.com/LeoFagundes07), desenvolvido com apoio de ferramentas de inteligência artificial.
