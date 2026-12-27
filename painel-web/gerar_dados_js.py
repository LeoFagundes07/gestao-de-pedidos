"""Converte os CSVs em um arquivo JavaScript, para o painel abrir sem servidor."""
import csv
import json
from pathlib import Path

PASTA = Path(__file__).parent
DADOS = PASTA.parent / "dados"


def ler(nome):
    with open(DADOS / nome, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))


nomes = {c["cliente_id"]: c["cliente"] for c in ler("clientes.csv")}
pedidos = [
    {"pedido": p["pedido"], "cliente": nomes[p["cliente_id"]], "descricao": p["descricao"],
     "valor": float(p["valor"]), "entrega": p["data_entrega"], "status": p["status"]}
    for p in ler("pedidos.csv")
]
conteudo = json.dumps(pedidos, ensure_ascii=False, indent=1)
(PASTA / "dados.js").write_text(f'const POSICAO = "2026-12-27";\nconst PEDIDOS = {conteudo};\n', encoding="utf-8")
print(f"{len(pedidos)} pedidos gravados em dados.js")
