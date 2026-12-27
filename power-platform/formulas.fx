// Lista do SharePoint: Pedidos

// galPedidos.Items: filtra por status e mostra primeiro o prazo mais próximo
SortByColumns(
    Filter(Pedidos, drpStatus.Selected.Value = "Todos" || Status.Value = drpStatus.Selected.Value),
    "DataEntrega",
    SortOrder.Ascending
)

// lblPrazo.Color: destaca o pedido atrasado
If(
    ThisItem.Status.Value <> "Entregue" && ThisItem.DataEntrega < Today(),
    Color.DarkRed,
    Color.Black
)

// btnSalvar.OnSelect: não deixa entregar um pedido sem valor
If(
    drpStatusEdicao.Selected.Value = "Entregue" && Value(txtValor.Text) <= 0,
    Notify("Informe o valor antes de marcar como Entregue.", NotificationType.Error),
    SubmitForm(frmPedido)
)

// frmPedido.OnSuccess
Notify("Pedido salvo.", NotificationType.Success);
Back()
