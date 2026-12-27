// Tabela Clientes
let
    Fonte = Csv.Document(File.Contents(PastaDados & "clientes.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabecalho = Table.PromoteHeaders(Fonte, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(Cabecalho, {{"cliente_id", Int64.Type}, {"cliente", type text}, {"cidade", type text}}, "en-US")
in
    Tipos
