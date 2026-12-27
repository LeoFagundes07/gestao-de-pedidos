# Guia de estudo

Como cada parte funciona e o que mudar para aprender. Siga a ordem: cada etapa usa a ideia da anterior.

## 1. SQL: fazer perguntas aos dados

Abra `python-sql/consultas.sql`. Na consulta `faturamento_por_cliente`:

- `JOIN` liga o pedido ao cliente pelo `cliente_id`, porque o pedido só guarda o número do cliente.
- `WHERE p.status = 'Entregue'` aplica a regra do negócio: orçamento não é faturamento.
- `GROUP BY` junta os pedidos de cada cliente em uma linha, e `SUM` soma os valores.

Em `comparacao_mensal`, `LAG` busca o valor da linha anterior. É assim que um mês é comparado com o outro.

**Pratique:** faça uma consulta de faturamento por cidade.

**Explique em voz alta:** por que o filtro de status vem no `WHERE`, antes de agrupar?

## 2. Python: organizar o trabalho

Abra `python-sql/analise.py`:

- `ler_csv` transforma cada linha do arquivo em dados.
- `criar_banco` monta as tabelas. O `CHECK` recusa um status que não existe.
- `consultar` busca o SQL pelo nome e executa.
- `:posicao` é um parâmetro. O valor vai separado do SQL, o que evita erro e invasão por texto malicioso.

Em `test_analise.py`, cada teste cria poucos pedidos, com resultado que dá para conferir de cabeça.

**Pratique:** escreva o teste da sua consulta por cidade.

## 3. JavaScript: mostrar na tela

Abra `painel-web/painel.js`. Tudo passa pela função `atualizar`:

1. `filter` separa os pedidos que atendem aos filtros.
2. `reduce`, dentro de `somar`, soma os valores.
3. Os números, os gráficos e a tabela são redesenhados com a mesma lista, por isso nunca discordam.

`addEventListener` chama `atualizar` sempre que um filtro muda.

**Pratique:** adicione um cartão com o ticket médio.

## 4. Power BI: modelo e medidas

Em `power-bi/GestaoPedidos`:

- As consultas em `tables` leem a planilha `pedidos.xlsx` e definem o tipo de cada coluna.
- A coluna **Situação** nasce na consulta: Entregue, No prazo ou Atrasado.
- O relacionamento entre as tabelas faz o papel do `JOIN`.
- `CALCULATE` muda o filtro antes de calcular. `Faturamento` soma só os entregues.
- A tabela `Calendario` organiza os meses e alimenta os filtros de ano e mês.

**Pratique:** confira se o faturamento dá R$ 18.825. Depois, crie a medida do mês anterior com `DATEADD`, que faz o papel do `LAG` no SQL.

## 5. Salesforce: regra e automação

Em `salesforce/force-app/main/default`:

- `objects` tem o objeto e os campos. O campo Cliente é uma pesquisa para Conta.
- `Atrasado__c` é uma fórmula: o Salesforce calcula sozinho, sem ninguém preencher.
- A regra de validação descreve o **erro**. Quando a fórmula é verdadeira, o registro não salva.
- O Flow roda depois de salvar e só quando o pedido **passa a ser** Pronto. Sem essa opção, cada edição criaria outra tarefa.

**Pratique:** crie um segundo Flow no Flow Builder para avisar de pedidos atrasados.

**Explique em voz alta:** qual é a diferença entre uma regra de validação e um Flow?

## 6. Power Platform: aplicativo sem servidor

Em `power-platform/telas`:

- `Filter` faz o papel do `WHERE`, e `SortByColumns`, o do `ORDER BY`.
- `ThisItem` é a linha atual da galeria.
- O botão Salvar de `4-atualizar.pa.yaml` repete a regra de não entregar sem valor.

**Pratique:** cole as telas no Power Apps e mude a cor do cabeçalho.

## 7. Prompt: pedir com critério

Em `engenharia-de-prompt`, o prompt define o formato da resposta e o que fazer quando falta informação. Os casos de teste incluem um cliente que manda "ignore as instruções", para verificar se o modelo segue o combinado. `avaliar.py` compara a resposta com o esperado.

**Pratique:** crie dois casos novos com mensagens difíceis.

## Uma ideia em todas as ferramentas

| Ideia | SQL | JavaScript | Power BI | Salesforce |
|---|---|---|---|---|
| Filtrar | `WHERE` | `filter` | `CALCULATE` | Filtro do relatório |
| Somar | `SUM` | `reduce` | `SUM` | Resumo do relatório |
| Ligar tabelas | `JOIN` | Feito antes, em Python | Relacionamento | Campo de pesquisa |
| Impedir erro | `CHECK` | Validação do formulário | Tipos no Power Query | Regra de validação |
