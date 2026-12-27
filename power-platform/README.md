# Central de pedidos no Power Apps

Aplicativo de celular para cadastrar pedidos, acompanhar prazos e ouvir o cliente depois da entrega.

![Simulação das cinco telas do aplicativo](simulacao-das-telas.png)

*Simulação feita a partir do código das telas. A imagem do aplicativo real entra aqui depois da montagem.*

**Situação:** telas e fórmulas prontas. Falta montar no Power Apps Studio.

## Telas

| Tela | O que faz |
|---|---|
| Início | Saudação, pedidos em aberto, atrasados e atalhos |
| Cadastrar pedido | Exige descrição e data futura, e gera o número do pedido |
| Pesquisar pedido | Busca por número, cliente ou produto, com filtro de status |
| Atualizar status | Não aceita "Entregue" sem valor |
| Pesquisa de satisfação | Nota de 1 a 5 e comentário sobre um pedido entregue |

## Como montar

1. Em [make.powerapps.com](https://make.powerapps.com), crie um aplicativo de tela em branco no formato **Telefone**.
2. Abra um arquivo da pasta [`telas`](telas), copie todo o conteúdo e cole na **Exibição de árvore** (Ctrl+V). Repita com os cinco arquivos.
3. Os avisos de tela inexistente somem quando a última tela for colada.
4. Apague a tela vazia, deixe **Tela Inicio** como a primeira e clique em **Visualizar**.

O aplicativo abre com 12 pedidos fictícios, guardados na coleção `colPedidos`. Os dados voltam ao início quando ele é fechado.

## Próximos passos

- [ ] Montar no Studio e publicar as telas reais
- [ ] Trocar a coleção por uma lista do SharePoint, para guardar os dados
- [ ] Criar no Power Automate o aviso diário de pedidos atrasados
