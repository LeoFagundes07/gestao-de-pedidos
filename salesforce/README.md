# Pedidos no Salesforce

Controle de pedidos com cliente, prazo, valor e status, ligado ao objeto padrão Conta.

## O que já está aqui

- Objeto **Pedido 3D**, com numeração automática
- Campos Cliente, Descrição, Valor, Data de entrega, Status e a fórmula **Atrasado**
- Regra de validação: não aceita **Entregue** sem valor
- Flow que cria uma tarefa para avisar o cliente quando o pedido fica **Pronto**
- Conjunto de permissões **Gestão de Pedidos**, sem permissão para excluir
- Dados fictícios para importação, em `dados`

Os metadados ainda não foram publicados em um ambiente Salesforce.

## Como publicar

Use um Trailhead Playground ou uma Developer Edition, com o [Salesforce CLI](https://developer.salesforce.com/tools/salesforcecli) instalado:

```bash
sf org login web --alias pedidos
sf project deploy start --source-dir force-app --target-org pedidos
sf org assign permset --name Gestao_de_Pedidos --target-org pedidos
```

Depois importe `contas.csv` e, em seguida, `pedidos_3d.csv`, usando o nome da conta para ligar o pedido ao cliente.

## Próximos passos

- [ ] Publicar no ambiente de testes e conferir a regra de validação e o Flow
- [ ] Relatórios: faturamento por cliente e pedidos atrasados
- [ ] Painel com os relatórios e telas nesta pasta
