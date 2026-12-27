"""Carrega os pedidos em um banco SQLite e responde às perguntas de gestão com SQL."""
import csv
import sqlite3
from pathlib import Path

PASTA = Path(__file__).parent
DADOS = PASTA.parent / "dados"
POSICAO = "2026-12-27"

TABELAS = """
CREATE TABLE clientes (
    cliente_id INTEGER PRIMARY KEY,
    cliente TEXT NOT NULL,
    cidade TEXT NOT NULL
);
CREATE TABLE pedidos (
    pedido TEXT PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes (cliente_id),
    descricao TEXT NOT NULL,
    categoria TEXT NOT NULL,
    valor REAL NOT NULL CHECK (valor > 0),
    data_pedido TEXT NOT NULL,
    data_entrega TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('Orçamento', 'Em produção', 'Pronto', 'Entregue'))
);
"""


def ler_csv(nome):
    with open(DADOS / nome, encoding="utf-8") as arquivo:
        return [tuple(linha.values()) for linha in csv.DictReader(arquivo)]


def criar_banco(clientes, pedidos):
    banco = sqlite3.connect(":memory:")
    banco.row_factory = sqlite3.Row
    banco.execute("PRAGMA foreign_keys = ON")
    banco.executescript(TABELAS)
    banco.executemany("INSERT INTO clientes VALUES (?, ?, ?)", clientes)
    banco.executemany("INSERT INTO pedidos VALUES (?, ?, ?, ?, ?, ?, ?, ?)", pedidos)
    return banco


def carregar_consultas():
    texto = (PASTA / "consultas.sql").read_text(encoding="utf-8")
    consultas = {}
    for bloco in texto.split("-- nome: ")[1:]:
        nome, sql = bloco.split("\n", 1)
        consultas[nome.strip()] = sql.strip()
    return consultas


def consultar(banco, nome, posicao=POSICAO):
    return banco.execute(carregar_consultas()[nome], {"posicao": posicao}).fetchall()


def reais(valor):
    return f"R$ {valor:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def main():
    banco = criar_banco(ler_csv("clientes.csv"), ler_csv("pedidos.csv"))
    print("Faturamento por cliente")
    for linha in consultar(banco, "faturamento_por_cliente"):
        print(f"  {linha['cliente']:<24}{linha['pedidos']:>3} pedidos  {reais(linha['total']):>14}")
    print("\nFaturamento por mês e variação sobre o mês anterior")
    for linha in consultar(banco, "comparacao_mensal"):
        variacao = "" if linha["variacao"] is None else f"{linha['variacao']:+.1f}%".replace(".", ",")
        print(f"  {linha['mes']}  {reais(linha['total']):>14}  {variacao:>8}")
    print("\nTicket médio por categoria")
    for linha in consultar(banco, "ticket_medio_por_categoria"):
        print(f"  {linha['categoria']:<10}{reais(linha['ticket_medio']):>14}")
    print(f"\nPedidos atrasados em {POSICAO}")
    for linha in consultar(banco, "pedidos_atrasados"):
        print(f"  {linha['pedido']}  {linha['cliente']:<24}{linha['status']:<13}{linha['dias_atraso']:>3} dias")


if __name__ == "__main__":
    main()
