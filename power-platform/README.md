# Aplicativo de pedidos na Power Platform

Desenho de um aplicativo para registrar pedidos e receber aviso de atraso. Usa SharePoint, Power Apps e Power Automate.

## Lista do SharePoint: Pedidos

| Coluna | Tipo | Regra |
|---|---|---|
| Title | Texto | Descrição do pedido, obrigatória |
| Cliente | Texto | Obrigatório |
| Valor | Moeda | |
| DataEntrega | Data | Obrigatória |
| Status | Escolha | Orçamento, Em produção, Pronto, Entregue |
| Responsavel | Pessoa | Recebe o aviso de atraso |

## Telas do Power Apps

1. **Lista:** pedidos com filtro de status e atrasados em destaque.
2. **Edição:** formulário que não aceita "Entregue" sem valor.

As fórmulas principais estão em `formulas.fx`. O filtro `drpStatus` precisa ter a opção "Todos" além dos quatro status.

## Fluxo do Power Automate: aviso de atraso

1. **Recorrência:** dias úteis, às 8h.
2. **Obter itens** da lista Pedidos, com o filtro:
   `DataEntrega lt '@{formatDateTime(convertFromUtc(utcNow(),'E. South America Standard Time'),'yyyy-MM-dd')}' and Status ne 'Entregue'`
3. **Aplicar a cada** item: enviar e-mail ao responsável com pedido, cliente e prazo.

## Próximos passos

- [ ] Criar a lista e o aplicativo em um ambiente de desenvolvedor
- [ ] Testar o fluxo com três pedidos: atrasado, no prazo e entregue
- [ ] Publicar as telas nesta pasta
