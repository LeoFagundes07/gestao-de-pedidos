# Pedidos no Salesforce

Controle de pedidos com cliente, prazo, valor e status, ligado ao objeto padrão Conta.

## O que já está aqui

- Objeto **Pedido 3D**, com numeração automática
- Campos Cliente, Descrição, Valor, Data de entrega, Status e a fórmula **Atrasado**
- Regra de validação: não aceita **Entregue** sem valor
- Flow que cria uma tarefa para avisar o cliente quando o pedido fica **Pronto**
- Conjunto de permissões **Gestão de Pedidos**, sem permissão para excluir
- Guia **Pedidos 3D**
- Dados fictícios para importação, em `dados`

O objeto, os campos, a regra, o Flow e a guia foram montados pela tela em um Trailhead Playground, com os 60 pedidos fictícios carregados. Nos testes, a regra bloqueou a entrega sem valor, o Flow criou a tarefa e o campo Atrasado foi marcado.

Os arquivos desta pasta trazem a mesma configuração, mas ainda não foram publicados pelo Salesforce CLI. O conjunto de permissões existe só nos arquivos, e os relatórios e o painel existem só no Playground.

## Painel e relatórios

Os totais são os mesmos da planilha usada no Power BI: 60 pedidos, 54 entregues, R$ 18.825 faturados e 2 atrasados em 27/12/2026.

![Painel Gestão de pedidos, com faturamento por cliente, pedidos atrasados e total faturado de R$ 18.825](telas/painel-gestao-de-pedidos.png)

**Faturamento por cliente:** só pedidos entregues, agrupados por cliente.

![Relatório de faturamento por cliente, com 54 pedidos e total de R$ 18.825](telas/faturamento-por-cliente.png)

**Pedidos atrasados:** filtra pela fórmula Atrasado.

![Relatório com dois pedidos atrasados](telas/pedidos-atrasados.png)

## Como publicar

Use um Trailhead Playground ou uma Developer Edition, com o [Salesforce CLI](https://developer.salesforce.com/tools/salesforcecli) instalado:

```bash
sf org login web --alias pedidos
sf project deploy start --source-dir force-app --target-org pedidos
sf org assign permset --name Gestao_de_Pedidos --target-org pedidos
```

Para carregar os clientes e pedidos de uma vez, execute `scripts/carregar_dados.apex` como Apex anônimo. Ele reaproveita contas que já existem e pula pedidos já cadastrados, então pode ser executado mais de uma vez. Se preferir, importe `contas.csv` e, em seguida, `pedidos_3d.csv`, usando o nome da conta para ligar o pedido ao cliente.

## Próximos passos

- [x] Montar no ambiente de testes e conferir a regra de validação e o Flow
- [x] Criar a guia Pedidos 3D e carregar os 60 pedidos
- [x] Criar os dois relatórios e reunir em um painel
- [ ] Publicar os arquivos em outro ambiente pelo Salesforce CLI
