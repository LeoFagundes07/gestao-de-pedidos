import sqlite3

import pytest

from analise import consultar, criar_banco, ler_csv, reais

CLIENTES = [(1, "Ana", "Itu"), (2, "Beto", "Salto")]


def pedido(numero, cliente, valor, entrega, status):
    return (numero, cliente, "Peça", "Peças", valor, "2026-11-01", entrega, status)


def test_faturamento_conta_somente_entregues():
    banco = criar_banco(CLIENTES, [
        pedido("A", 1, 100, "2026-12-01", "Entregue"),
        pedido("B", 1, 999, "2026-12-01", "Orçamento"),
        pedido("C", 2, 50, "2026-12-02", "Entregue"),
    ])
    linhas = consultar(banco, "faturamento_por_cliente")
    assert [(l["cliente"], l["total"]) for l in linhas] == [("Ana", 100), ("Beto", 50)]


def test_atraso_ignora_entregues_e_prazo_no_dia():
    banco = criar_banco(CLIENTES, [
        pedido("ATRASADO", 1, 10, "2026-12-20", "Em produção"),
        pedido("HOJE", 1, 10, "2026-12-27", "Pronto"),
        pedido("ENTREGUE", 1, 10, "2026-12-01", "Entregue"),
    ])
    linhas = consultar(banco, "pedidos_atrasados", "2026-12-27")
    assert [(l["pedido"], l["dias_atraso"]) for l in linhas] == [("ATRASADO", 7)]


def test_banco_recusa_status_desconhecido():
    with pytest.raises(sqlite3.IntegrityError):
        criar_banco(CLIENTES, [pedido("A", 1, 10, "2026-12-01", "Cancelado")])


def test_total_por_mes_bate_com_total_por_cliente():
    banco = criar_banco(ler_csv("clientes.csv"), ler_csv("pedidos.csv"))
    por_mes = sum(l["total"] for l in consultar(banco, "faturamento_por_mes"))
    por_cliente = sum(l["total"] for l in consultar(banco, "faturamento_por_cliente"))
    assert por_mes == por_cliente > 0


def test_formato_em_reais():
    assert reais(1234.5) == "R$ 1.234,50"


def test_variacao_compara_com_o_mes_anterior():
    banco = criar_banco(CLIENTES, [
        pedido("A", 1, 100, "2026-10-05", "Entregue"),
        pedido("B", 1, 150, "2026-11-05", "Entregue"),
    ])
    assert [l["variacao"] for l in consultar(banco, "comparacao_mensal")] == [None, 50.0]
