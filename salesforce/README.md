# Pedidos no Salesforce

Controle de pedidos com cliente, prazo, valor e status, ligado ao objeto padrão Conta.

## O que já está aqui

- Objeto **Pedido 3D**, com numeração automática
- Campos Cliente, Descrição, Valor, Data de entrega, Status e a fórmula **Atrasado**
- Regra de validação: não aceita **Entregue** sem valor
- Flow que cria uma tarefa para avisar o cliente quando o pedido fica **Pronto**
- Conjunto de permissões **Gestão de Pedidos**, sem permissão para excluir
- Dados fictícios para importação, em `dados`

O objeto, os campos, a regra e o Flow foram montados pela tela em um Trailhead Playground e testados com cinco pedidos fictícios: a regra bloqueou a entrega sem valor, o Flow criou a tarefa e o campo Atrasado foi marcado. Os arquivos desta pasta trazem a mesma configuração, mas ainda não foram publicados pelo Salesforce CLI. O conjunto de permissões existe só nos arquivos, e os relatórios existem só no Playground.

## Relatórios

Feitos com a amostra de cinco pedidos, por isso os totais são menores que os das outras pastas.

**Faturamento por cliente:** só pedidos entregues, agrupados por cliente.

![Relatório de faturamento por cliente, com total de R$ 1.890](telas/faturamento-por-cliente.png)

**Pedidos atrasados:** filtra pela fórmula Atrasado.

![Relatório com dois pedidos atrasados](telas/pedidos-atrasados.png)

## Como publicar

Use um Trailhead Playground ou uma Developer Edition, com o [Salesforce CLI](https://developer.salesforce.com/tools/salesforcecli) instalado:

```bash
sf org login web --alias pedidos
sf project deploy start --source-dir force-app --target-org pedidos
sf org assign permset --name Gestao_de_Pedidos --target-org pedidos
```

Para carregar os clientes e pedidos de uma vez, execute `scripts/carregar_dados.apex` como Apex anônimo (script ainda não testado). Se preferir, importe `contas.csv` e, em seguida, `pedidos_3d.csv`, usando o nome da conta para ligar o pedido ao cliente.

## Próximos passos

- [x] Montar no ambiente de testes e conferir a regra de validação e o Flow
- [x] Cadastrar uma amostra e criar os dois relatórios
- [ ] Criar a guia Pedidos 3D e carregar os 60 pedidos
- [ ] Reunir os relatórios em um painel
