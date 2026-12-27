// Tabela Pedidos. Antes, crie o parâmetro PastaDados com o caminho da pasta "dados", terminando em barra.
let
    Fonte = Csv.Document(File.Contents(PastaDados & "pedidos.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabecalho = Table.PromoteHeaders(Fonte, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(Cabecalho, {
        {"pedido", type text}, {"cliente_id", Int64.Type}, {"descricao", type text}, {"categoria", type text},
        {"valor", Currency.Type}, {"data_pedido", type date}, {"data_entrega", type date}, {"status", type text}
    }, "en-US")
in
    Tipos
