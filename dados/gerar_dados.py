"""Gera os dados fictícios usados em todos os projetos. A semente fixa repete sempre o mesmo resultado."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

PASTA = Path(__file__).parent
POSICAO = date(2026, 12, 27)  # data em que a situação dos pedidos foi "fotografada"

CLIENTES = [
    ("Ateliê Girassol", "Sorocaba"), ("Pet Shop Focinho", "Votorantim"),
    ("Escola Pequeno Passo", "Sorocaba"), ("Maquetes Horizonte", "Itu"),
    ("Doceria Canela", "Votorantim"), ("Bike Center Trilha", "Salto"),
    ("Papelaria Ponto Final", "Sorocaba"), ("Estúdio Nuvem", "Itu"),
]
PRODUTOS = [
    ("Chaveiro personalizado", "Brindes", 120, 420), ("Troféu", "Brindes", 90, 380),
    ("Suporte de parede", "Peças", 60, 260), ("Peça de reposição", "Peças", 45, 220),
    ("Maquete", "Modelos", 350, 1400), ("Miniatura", "Modelos", 80, 450),
    ("Topo de bolo", "Festas", 50, 160), ("Kit de lembrancinhas", "Festas", 180, 700),
]


def gerar():
    sorteio = random.Random(2026)
    clientes = [(i, nome, cidade) for i, (nome, cidade) in enumerate(CLIENTES, 1)]
    pedidos = []
    for numero in range(1, 61):
        cliente = sorteio.choices(range(1, 9), weights=[9, 5, 4, 7, 6, 3, 3, 4])[0]
        descricao, categoria, minimo, maximo = sorteio.choice(PRODUTOS)
        pedido = date(2026, 8, 3) + timedelta(days=int((numero - 1) * 143 / 59))
        entrega = pedido + timedelta(days=sorteio.randint(5, 18))
        valor = sorteio.randrange(minimo, maximo + 1, 5)
        if entrega < POSICAO - timedelta(days=12):
            status = "Entregue"
        else:
            status = sorteio.choice(["Orçamento", "Em produção", "Pronto", "Entregue"])
            if status == "Entregue" and entrega > POSICAO:
                status = "Em produção"
        pedidos.append((f"PED-{numero:04d}", cliente, descricao, categoria, valor,
                        pedido.isoformat(), entrega.isoformat(), status))
    return clientes, pedidos


def salvar(nome, cabecalho, linhas):
    with open(PASTA / nome, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(cabecalho)
        escritor.writerows(linhas)


if __name__ == "__main__":
    clientes, pedidos = gerar()
    salvar("clientes.csv", ["cliente_id", "cliente", "cidade"], clientes)
    salvar("pedidos.csv", ["pedido", "cliente_id", "descricao", "categoria", "valor",
                           "data_pedido", "data_entrega", "status"], pedidos)
    print(f"{len(clientes)} clientes e {len(pedidos)} pedidos gravados")
